from pathlib import Path

import pytest

from core.runtime import engine_v2
from tools.runtime_circuit_intake import make_runtime


@pytest.mark.parametrize(
    ("excluded", "routes", "status"),
    [
        ([], ["ep_signal", "rytm"], "COMPLETED"),
        (["ep_signal"], ["rytm", "file_void"], "COMPLETED"),
        (["ep_signal", "rytm"], ["file_void"], "REVIEW_REQUIRED"),
    ],
)
def test_chatgpt_selects_and_runs_signal_workers(monkeypatch, excluded, routes, status):
    monkeypatch.setattr(engine_v2, "search_memory", lambda task: [])
    monkeypatch.setattr(engine_v2, "add_memory", lambda **record: None)

    runtime = make_runtime(Path(__file__).resolve().parents[1])
    result = runtime.runner("design", {"payload": {
        "operation": "signal_roundtrip", "bits": "000" + "01" * 100 + "11",
        "excluded_routes": excluded,
    }})

    assert result["module"] == "ChatGPT"
    assert result["status"] == status
    agent = result["agent_result"]
    assert agent["idp"]["path"].endswith("/ChatGPT.idp.json")
    assert [receipt["route"] for receipt in agent["receipts"]] == routes
    for receipt in agent["receipts"]:
        assert receipt["status"] == "PASS"
        assert receipt["output_sha256"] == agent["input_sha256"]
    if "file_void" in routes:
        assert agent["receipts"][-1]["state"] == "RELEASED"


@pytest.mark.parametrize("tamper", [False, True])
def test_signal_request_reaches_human_gate_and_reuses_result(monkeypatch, tmp_path, tamper):
    import json

    from tests.test_runtime_circuit_intake import configure
    from tools import request_cycle

    configure(monkeypatch, tmp_path)
    request = tmp_path / "requests/RQ-SIGNAL-ROUNDTRIP.md"
    request.parent.mkdir()
    stage = {"task": "design", "module": "ChatGPT", "request": {"payload": {
        "operation": "signal_roundtrip", "bits": "000010111", "excluded_routes": ["ep_signal"],
    }}}
    request.write_text(
        "---\nrequest_id: RQ-SIGNAL-ROUNDTRIP\nrequest_type: runtime_circuit\n"
        "task_keyword: design\ntarget_module: ChatGPT\nrequester: BBX19\n"
        "final_signoff_required: true\n---\n\n```w3-circuit\n"
        + json.dumps({"stages": [stage]}) + "\n```\n",
        encoding="utf-8",
    )

    outcome = request_cycle.process(request)["runtime_result"]
    assert outcome["status"] == "WAITING_HUMAN"
    assert outcome["callback_path"]
    task = json.loads((tmp_path / outcome["orchestration_evidence"]).read_text())
    state = task["runtime_circuit"]
    assert state["verified"]
    assert [r["route"] for r in outcome["agent_result"]["receipts"]] == ["rytm", "file_void"]
    circuit = make_runtime(tmp_path)
    if tamper:
        result_path = tmp_path / state["result_ref"]
        result = json.loads(result_path.read_text())
        result["agent_result"]["receipts"][0]["output_sha256"] = "incorrect"
        result_path.write_text(json.dumps(result))
        with pytest.raises(ValueError, match="postcondition not verified"):
            circuit.review_stage(task, state["stages"][0], human="BBX19", evidence="sandbox fixture")
        assert task["status"] == "WAITING_HUMAN"
    else:
        circuit.review_stage(task, state["stages"][0], human="BBX19", evidence="sandbox fixture")
        closed = request_cycle.process(request)
        assert closed["closed"] and closed["runtime_result"]["status"] == "COMPLETED"
        assert len(closed["runtime_result"]["stage_results"]) == 1
