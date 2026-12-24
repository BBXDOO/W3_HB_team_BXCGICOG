"""Technical Cast-to-Copilot handoff for the Platform/W3 inspection."""

from copy import deepcopy
import hashlib
import json
from pathlib import Path

from core.runtime.agents import get_agent
from core.runtime.agents.origin_operations import OriginFiles
from w3_tool_store.agent_workbench.tools.artifact_handoff.runner import RULES, verify_artifacts

PROFILE = "cast_platform_dataflow"
SOURCE_PATHS = [
    "docs/architecture/mytec_info/W3UNIVE.md",
    "w3_api/router.py",
    "cross_x/core.py",
    "config/ecosystem.json",
    "config/cross_system.json",
]


def inspect(root, job, plan, context):
    context = deepcopy(context)
    context["authority_context"]["repo_root"] = str(root)
    context["payload"] = {"source_paths": SOURCE_PATHS}
    baseline = {name: hashlib.sha256((root / name).read_bytes()).hexdigest() for name in SOURCE_PATHS}
    result = get_agent("Cast").execute(job, plan, context)
    if result["status"] == "COMPLETED":
        result.update(capability=PROFILE, baseline=baseline, review=False)
    return result


def inspection_checks(root, request_id, agent):
    if set(agent.get("baseline", {})) != set(SOURCE_PATHS):
        return [{"name": "cast_baseline_scope", "passed": False}]
    return verify_artifacts(
        root, agent, {"request_id": request_id, "source_paths": SOURCE_PATHS},
        RULES, baseline=agent["baseline"],
    )


def report_access(root, request_id, previous):
    checks = inspection_checks(root, request_id, previous)
    if not all(check["passed"] for check in checks):
        raise ValueError("Cast report and pattern failed host verification")
    report = previous["artifacts"][0]
    path = root / report["path"]
    if path.resolve().parent != root / "modules/Cast/reports" or path.suffix != ".json":
        raise ValueError("Cast report outside permitted report folder")
    return report, {
        "repo_root": str(root),
        "origin_scopes": {"Copilot-Gm": [{"path": report["path"], "operations": ["read"]}]},
    }


def review(root, job, plan, context):
    report, authority = report_access(root, context["request"]["source_id"], context["payload"])
    # Pass the verified report path only. The private pattern stays with Cast.
    return get_agent("Copilot-Gm").execute(job, plan, {
        "payload": {"request_type": "origin_review", "review_paths": [report["path"]]},
        "authority_context": authority,
        "request": {"request_id": context["request"]["source_id"]},
    }) | {"capability": "cast_platform_dataflow_review"}


def review_checks(root, stage, agent):
    request = stage["request"]
    report, authority = report_access(
        root, Path(request["_request_file"]).stem, request["payload"],
    )
    actual = OriginFiles("Copilot-Gm", authority).review([report["path"]])
    log = (root / agent["log_path"]).resolve()
    receipt_ok = False
    if log.parent == root / "repo_events/origin_agents/Copilot-Gm/logs":
        data = log.read_bytes()
        receipt = json.loads(data)
        receipt_ok = (
            hashlib.sha256(data).hexdigest() == agent.get("receipt_sha256")
            and all(receipt.get(key) == value for key, value in agent.items()
                    if key not in {"receipt_sha256", "capability"})
            and receipt.get("capability") == "origin_review"
        )
    return [
        {"name": "copilot_read_only_report_review", "passed": (
            agent.get("module") == "Copilot-Gm" and agent.get("status") == "COMPLETED"
            and agent.get("target_mutated") is False and bool(actual["evidence"])
            and not actual["findings"] and agent.get("evidence") == actual["evidence"]
        )},
        {"name": "copilot_review_receipt", "passed": receipt_ok},
    ]
