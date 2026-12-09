"""Coordinate the fixed IGPO report through the W3 lifecycle."""
import hashlib
import json
import re

from workflows import orchestration as orc
from hospitication.igpo_intake import GUIDE_INTENT, GUIDE_PATH


def run_folder_report(root, request, *, execute=None, read_state=None):
    if execute is None:
        from tools.origin_cycle import directed_work, load_state

        execute, read_state = directed_work, load_state

    source_id = request["request_id"]
    number = re.fullmatch(r"IGPO-ISSUE-([1-9][0-9]*)", source_id)
    target = request.get("target")
    expected = {
        "ChatGPT": {"action": "list", "path": "ChatGPT"},
        "Copilot-Gm": {"action": "read", "path": GUIDE_PATH},
    }.get(target)
    if not number or expected is None or request.get("payload") != {"operations": [expected]}:
        raise ValueError("Unsupported IGPO report")
    if target == "Copilot-Gm" and request.get("intent") != GUIDE_INTENT:
        raise ValueError("Unsupported guide intent")
    task_id = f"W3-ORC-1-{int.from_bytes(hashlib.sha256(source_id.encode()).digest(), 'big')}"
    issue_ref = f"https://github.com/BBXDOO/W3_HB_team_BXCGICOG/issues/{number[1]}"
    directory = root / "repo_events" / "igpo" / "tasks"
    snapshot = directory / f"{task_id}.json"
    if snapshot.exists():
        task = json.loads(snapshot.read_text(encoding="utf-8"))
        orc.validate(task)
        if task["source_id"] != source_id or task["payload"] != request:
            raise ValueError("IGPO snapshot does not match the request")
        if task["status"] in {"COMPLETED", "FAILED", "BLOCKED"}:
            return {"task_id": task_id, "status": task["status"], "source_id": source_id}
        if task["status"] != "IN_PROGRESS":
            raise ValueError("Unexpected IGPO snapshot state")
    else:
        task = orc.new_task(task_id, "REQUEST", "NORMAL",
                            {"module": "Hospitication", "tier": 1}, request, source_id=source_id)
        orc.advance(task, "INSPECTING", actor="Orchestration", detail="Inspect admitted report", evidence=issue_ref)
        orc.advance(task, "QUEUED", actor="Orchestration", detail="Queue fixed folder report")
        orc.route(task, {"module": target}, actor="Orchestration",
                  notify=lambda handoff: {"delivered": handoff["destination"]["module"] == target,
                                          "evidence": issue_ref})
        task_ref = str(snapshot.relative_to(root))
        orc.advance(task, "ACKNOWLEDGED", actor="Orchestration", detail="Local route accepted", evidence=task_ref)
        orc.advance(task, "IN_PROGRESS", actor="Orchestration", detail=f"Invoke {target} Origin")
        orc.save(task, directory)

    result = execute(root, target, request)
    if result["status"] == "SKIPPED":
        revision = hashlib.sha256(json.dumps(request, sort_keys=True, ensure_ascii=False).encode()).hexdigest()
        entry = read_state(root, target)["receipts"].get(f"{source_id}:{revision}", {})
        log_path = entry.get("log")
    else:
        log_path = result.get("log_path")
    receipt_ref = log_path if isinstance(log_path, str) and re.fullmatch(
        rf"repo_events/origin_agents/{re.escape(target)}/logs/[0-9a-f]{{32}}\.json", log_path
    ) else None
    receipt = json.loads((root / receipt_ref).read_text(encoding="utf-8")) if receipt_ref else {}
    start = receipt.get("work_start") or {}
    intake_path = start.get("path", "")
    intake_bytes = (root / intake_path).read_bytes() if re.fullmatch(
        rf"repo_events/origin_agents/{re.escape(target)}/intake/[0-9a-f]{{32}}\.json", intake_path
    ) else b""
    linked = bool(intake_bytes) and hashlib.sha256(intake_bytes).hexdigest() == start.get("sha256") and (
        json.loads(intake_bytes).get("source_id") == source_id
    )
    operations = receipt.get("operations", [])
    if (
        linked
        and receipt.get("status") == "COMPLETED"
        and receipt.get("module") == target
        and receipt.get("task") == request["intent"]
        and len(operations) == 1
        and operations[0].get("action") == expected["action"]
        and operations[0].get("path") == expected["path"]
        and _verify_output(root, operations[0])
    ):
        orc.advance(task, "VERIFYING", actor="Orchestration", detail="Checked Origin receipt", evidence=receipt_ref)
        orc.advance(task, "COMPLETED", actor="Orchestration", detail="Origin result recorded")
    else:
        orc.advance(task, "FAILED", actor="Orchestration", detail="Origin receipt did not verify", evidence=receipt_ref)
    orc.save(task, directory)
    result = {"task_id": task_id, "source_id": source_id, "status": task["status"], "origin_receipt": receipt_ref}
    if task["status"] == "COMPLETED" and target == "Copilot-Gm":
        result["summary"] = _summarize(root / GUIDE_PATH)
    return result


def _verify_output(root, operation):
    if operation["action"] == "list":
        return isinstance(operation.get("entries"), list)
    return hashlib.sha256((root / GUIDE_PATH).read_bytes()).hexdigest() == operation.get("sha256")


def _summarize(path):
    sections = []
    for line in path.read_text(encoding="utf-8").splitlines():
        if line.startswith("## "):
            sections.append({"section": line[3:], "points": []})
        elif sections and re.match(r"^(?:- |[0-9]+\. )", line) and len(sections[-1]["points"]) < 2:
            sections[-1]["points"].append(re.sub(r"^(?:- |[0-9]+\. )", "", line))
    return [section for section in sections if section["points"]]

