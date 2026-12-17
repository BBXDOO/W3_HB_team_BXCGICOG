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


def test_partner_returns_verified_signal_to_original_stage(tmp_path):
    from protocol.EP_SIGNAL.reference_implementation import decode, encode
    from workflows import orchestration
    from workflows.runtime_circuit import WorkflowRuntime
    from workflows.support_catalog import Adapter, SupportCatalog

    bits = "000" + "01" * 100 + "11"
    task = orchestration.new_task(
        "W3-ORC-20261217-205", "REQUEST", "NORMAL",
        {"module": "BBX19", "tier": 0}, {"bits": bits, "context": "alternating"},
        human_review_required=False,
    )
    stages = [{"task": "design", "module": "ChatGPT",
               "request": {"intent": "resolve pattern or accept partner signal"}}]
    retry_signal = None
    calls = []

    def owner(job, request, **kwargs):
        calls.append((job, request["task_id"]))
        if retry_signal is None:
            return {"status": "BLOCKED", "reason": "pattern reference unavailable"}
        return {"status": "COMPLETED", "result_validation": {"status": "valid"},
                "agent_result": {"status": "COMPLETED", "module": "ChatGPT",
                                 "signal": retry_signal, "mutated": False}}

    def verify_owner(stage, result):
        return {"passed": decode(result["agent_result"]["signal"]) == stage["request"]["payload"]["bits"]}

    def partner(context):
        assert context["task_id"] == task["task_id"]
        assert context["stage"]["request"]["payload"]["context"] == "alternating"
        assert context["destination"] == {"module": "ChatGPT", "task": "design"}
        return {"resolved": True, "mutated": False,
                "signal": encode(context["payload"]["bits"])}

    def verify_partner(context, result):
        return {"passed": decode(result["signal"]) == context["payload"]["bits"]}

    catalog = SupportCatalog()
    catalog.register(Adapter("preferred-reader", "SPECIALIST", frozenset({"ep_encode"}),
                             partner, verify_partner, module="Gemini", available=lambda: False))
    catalog.register(Adapter("ep-signal-partner", "SPECIALIST", frozenset({"ep_encode"}),
                             partner, verify_partner, module="EP_SIGNAL"))
    runtime = WorkflowRuntime(tmp_path, runner=owner, verifier=verify_owner)
    work = runtime.run(task, stages)
    assert work["status"] == "BLOCKED" and len(calls) == 1

    runtime.support_for(work, "ep_encode", catalog=catalog, preferred="preferred-reader",
                        owner="ChatGPT", kind="SPECIALIST")
    assert work["status"] == "RETURNED" and len(calls) == 1
    assert work["destination"] == {"module": "ChatGPT", "task": "design"}
    support = work["support"][-1]
    assert support["name"] == "ep-signal-partner"
    assert support["result"]["verification"]["passed"]
    assert support["result"]["selection"]["preferred"] == "preferred-reader"
    retry_signal = support["result"]["signal"]

    runtime.continue_work(work)
    assert work["status"] == "COMPLETED"
    assert calls == [("design", task["task_id"])] * 2
    assert decode(retry_signal) == bits
