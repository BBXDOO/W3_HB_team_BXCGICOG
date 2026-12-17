"""Regression checks for the Workbench EP_SIGNAL and MPCP circuit."""

from probe import run
from protocol.mpcp.runtime.executor import PILLAR_REGISTRY


def test_context_controls_signal_reuse_through_mpcp(tmp_path, monkeypatch):
    # Restore the host registry after this test so it can run with other suites.
    equipment = "workbench-ep-signal"
    monkeypatch.setitem(PILLAR_REGISTRY, equipment, None)
    del PILLAR_REGISTRY[equipment]

    rounds = run(tmp_path)

    assert [round_result["reused"] for round_result in rounds] == [False, True, False]
    assert {round_result["before_permit"] for round_result in rounds} == {"WAIT"}
    assert {round_result["status"] for round_result in rounds} == {"COMPLETED"}
    assert {round_result["bit_count"] for round_result in rounds} == {205}
    assert {round_result["void_state"] for round_result in rounds} == {"RELEASED"}
    assert all(round_result["verified"] for round_result in rounds)
    assert len({round_result["cross_id"] for round_result in rounds}) == 3
