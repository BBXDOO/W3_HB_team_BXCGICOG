"""Coordinate the fixed IGPO report through the W3 lifecycle."""
import hashlib
import json
import re

from workflows import orchestration as orc


def run_folder_report(root, request, *, execute=None, read_state=None):
    if execute is None:
        from tools.origin_cycle import directed_work, load_state

        execute, read_state = directed_work, load_state

    source_id = request["request_id"]
    number = re.fullmatch(r"IGPO-ISSUE-([1-9][0-9]*)", source_id)
    if not number or request.get("target") != "ChatGPT" or request.get("payload") != {
        "operations": [{"action": "list", "path": "ChatGPT"}],
    }:
        raise ValueError("Unsupported IGPO report")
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
        orc.route(task, {"module": "ChatGPT"}, actor="Orchestration",
                  notify=lambda handoff: {"delivered": handoff["destination"]["module"] == "ChatGPT",
                                          "evidence": issue_ref})
        task_ref = str(snapshot.relative_to(root))
        orc.advance(task, "ACKNOWLEDGED", actor="Orchestration", detail="Local route accepted", evidence=task_ref)
        orc.advance(task, "IN_PROGRESS", actor="Orchestration", detail="Invoke ChatGPT Origin")
        orc.save(task, directory)

    result = execute(root, "ChatGPT", request)
    if result["status"] == "SKIPPED":
        revision = hashlib.sha256(json.dumps(request, sort_keys=True, ensure_ascii=False).encode()).hexdigest()
        entry = read_state(root, "ChatGPT")["receipts"].get(f"{source_id}:{revision}", {})
        log_path = entry.get("log")
    else:
        log_path = result.get("log_path")
    receipt_ref = log_path if isinstance(log_path, str) and re.fullmatch(
        r"repo_events/origin_agents/ChatGPT/logs/[0-9a-f]{32}\.json", log_path
    ) else None
    receipt = json.loads((root / receipt_ref).read_text(encoding="utf-8")) if receipt_ref else {}
    start = receipt.get("work_start") or {}
    intake_path = start.get("path", "")
    intake_bytes = (root / intake_path).read_bytes() if re.fullmatch(
        r"repo_events/origin_agents/ChatGPT/intake/[0-9a-f]{32}\.json", intake_path
    ) else b""
    linked = bool(intake_bytes) and hashlib.sha256(intake_bytes).hexdigest() == start.get("sha256") and (
        json.loads(intake_bytes).get("source_id") == source_id
    )
    operations = receipt.get("operations", [])
    if (
        linked
        and receipt.get("status") == "COMPLETED"
        and receipt.get("module") == "ChatGPT"
        and receipt.get("task") == request["intent"]
        and len(operations) == 1
        and operations[0].get("action") == "list"
        and operations[0].get("path") == "ChatGPT"
        and isinstance(operations[0].get("entries"), list)
    ):
        orc.advance(task, "VERIFYING", actor="Orchestration", detail="Checked Origin receipt", evidence=receipt_ref)
        orc.advance(task, "COMPLETED", actor="Orchestration", detail="Folder report recorded")
    else:
        orc.advance(task, "FAILED", actor="Orchestration", detail="Origin receipt did not verify", evidence=receipt_ref)
    orc.save(task, directory)
    return {"task_id": task_id, "source_id": source_id, "status": task["status"], "origin_receipt": receipt_ref}

