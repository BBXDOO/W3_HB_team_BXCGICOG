from pathlib import Path
from shutil import copyfile

from tests.test_runtime_circuit_intake import configure
from tools.cast_pair_review import SOURCE_PATHS
from tools.request_cycle import process


def test_cast_report_only_reaches_copilot_in_real_request_cycle(monkeypatch, tmp_path):
    configure(monkeypatch, tmp_path)
    root = Path(__file__).resolve().parents[1]
    request = "requests/RQ-CAST-PLATFORM-W3-DATAFLOW-20261224-002.md"
    for name in [request, *SOURCE_PATHS, "modules/Cast/module.json",
                 "core/identity/profiles/Cast.idp.json", "core/identity/profiles/Copilot-Gm.idp.json"]:
        target = tmp_path / name
        target.parent.mkdir(parents=True, exist_ok=True)
        copyfile(root / name, target)

    result = process(tmp_path / request)["runtime_result"]
    assert result["status"] == "WAITING_HUMAN"
    cast, copilot = result["stage_results"]
    assert cast["module"] == "Cast" and copilot["module"] == "Copilot-Gm"
    assert cast["status"] == copilot["status"] == "COMPLETED"
    report, pattern = cast["artifacts"]
    assert pattern["kind"] == "w3.cast.private_pattern.json"
    assert [row["path"] for row in copilot["agent_result"]["evidence"]] == [report["path"]]
    assert result["callback_path"]
