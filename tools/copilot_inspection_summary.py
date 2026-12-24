"""Host-bound Copilot-Gm report writer for a reviewed W3 inspection."""
import hashlib
import json
import re
from xml.etree import ElementTree

from core.runtime.agents.origin_operations import atomic_write
from w3_tool_store.agent_workbench.tools.system_inspection.runner import junit_counts


CAPABILITY = "inspection_case_summary"


def _read(root, relative):
    path = root / relative
    if path.resolve() != path or not path.is_relative_to(root):
        raise ValueError("Inspection path must stay inside the repository")
    return path.read_bytes()


def _digest(data):
    return hashlib.sha256(data).hexdigest()


def _render(root, payload):
    run_id = payload["run_id"]
    source_id = payload["source_request"]
    if not re.fullmatch(r"[0-9a-f]{32}", run_id) or not re.fullmatch(r"RQ-[A-Z0-9-]+", source_id):
        raise ValueError("Invalid inspection run or source request identity")
    work = f"repo_events/system_inspections/runs/{run_id}"
    report_path = f"{work}/report.json"
    source_path = f"requests/results/{source_id}_RESULT.json"
    source = json.loads(_read(root, source_path))
    review = source["runtime_result"]
    gemini = review["agent_result"]
    verified = gemini["checked_agent_result"]["artifacts"]
    raw = _read(root, report_path)
    artifact = {"path": report_path, "sha256": _digest(raw), "kind": "w3.system_inspection.json"}
    if (source["request_id"] != source_id or not source["closed"]
            or review["status"] != "COMPLETED" or gemini["module"] != "Gemini"
            or gemini["decision"] != "VERIFIED" or artifact not in verified):
        raise ValueError("Inspection requires the matching closed request and Gemini evidence")
    report = json.loads(raw)
    if report["run_id"] != run_id or report["inspection_state"] != "FINISHED":
        raise ValueError("Inspection identity or state does not match")
    manifest = report["source_manifest"]
    if (manifest["path"] != f"{work}/source-manifest.json"
            or _digest(_read(root, manifest["path"])) != manifest["sha256"]):
        raise ValueError("Inspection source manifest digest does not match")

    lines = [
        "Name : รายงานผลตรวจ W3 รายเคส",
        "AM Ⅲ - OBSERVE : ผลตรวจจาก JUnit ของ System Inspection",
        f"Log time : {report['finished_at']} · ID : {run_id}",
        "Reserved : ผลที่ตรวจย้อนได้ตามรันที่ระบุ",
        "", "## Body — ขอบเขตและผล",
        "", f"ผลรวม **{report['overall']}** จากชุดที่ลงทะเบียนใน System Inspection",
        "ใช้ผลของรันที่ระบุในการสรุป รายการอื่นตามประกาศต้องมีหลักฐานจากการตรวจของรายการนั้น",
        "", f"[ผลรัน](../{report_path}) · [ใบงานและผลตรวจ Gemini](../{source_path})",
        "", "## Movement — ผลรายเคส",
    ]
    for row in report["systems"]:
        name = row["system"]
        if not re.fullmatch(r"[A-Za-z0-9-]+", name):
            raise ValueError("Invalid inspection system name")
        xml_path = f"{work}/{name}/junit.xml"
        hashes = {item["path"]: item["sha256"] for item in row["evidence"]}
        for path, digest in hashes.items():
            if path not in {xml_path, f"{work}/{name}/pytest.log"} or _digest(_read(root, path)) != digest:
                raise ValueError(f"Evidence digest does not match for {name}")
        lines.extend(["", f"### {name} · {row['status']}", ""])
        if xml_path not in hashes:
            lines.append("ไม่มี JUnit สำหรับแจกแจงรายเคส ให้ดูสาเหตุในผลรัน")
            continue
        if junit_counts(root / xml_path) != row["counts"]:
            raise ValueError(f"JUnit counts do not match for {name}")
        lines.extend([f"[JUnit](../{xml_path})", "", "| เคส | ผล |", "|---|---|"])
        for case in ElementTree.fromstring(_read(root, xml_path)).iter("testcase"):
            label = (case.get("classname", "") + "." + case.attrib["name"]).replace("|", "&#124;")
            status = next((value for tag, value in (
                ("error", "ERROR"), ("failure", "FAIL"), ("skipped", "SKIP")
            ) if case.find(tag) is not None), "PASS")
            lines.append(f"| {label} | {status} |")
    lines.extend(["", "**ผู้จัดทำ** — Copilot-GM ผ่าน W3 runtime", "**ผู้ดูแล** — BBX19", ""])
    return f"system_observations/W3_SYSTEM_INSPECTION_{run_id}_CASES_TH.md", "\n".join(lines).encode()


def execute(root, task, payload):
    relative, data = _render(root, payload)
    path = root / relative
    if path.resolve() != path:
        raise ValueError("Summary destination must stay inside the repository")
    exists = path.exists()
    if exists and path.read_bytes() != data:
        raise ValueError("Existing inspection summary differs from verified output")
    if not exists:
        atomic_write(path, data)
    return {
        "contract_version": "1.0", "module": "Copilot-Gm", "task": task,
        "status": "COMPLETED", "capability": CAPABILITY, "traceable": True,
        "summary": "สร้างรายงานรายเคสภาษาไทยจากหลักฐานที่ Gemini ตรวจแล้ว",
        "review": False, "mutated": not exists,
        "artifacts": [{"path": relative, "sha256": _digest(data), "kind": "w3.inspection.cases.markdown"}],
    }


def verify(root, payload, result):
    relative, expected = _render(root, payload)
    artifacts = result.get("artifacts", [])
    return {"passed": artifacts == [{
        "path": relative, "sha256": _digest(expected), "kind": "w3.inspection.cases.markdown"
    }] and _read(root, relative) == expected}
