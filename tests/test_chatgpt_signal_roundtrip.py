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
