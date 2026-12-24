"""Group A: verify one event through Cross-X and Cross-L in the Workbench."""

from dataclasses import replace

from config.loader import load_w3_config
from croll.cross_l_dispatcher import dispatch_cross_code
from cross_x.core import build_cross_x_plan
from cross_x.event_chain import bind_event_return
from protocol.EP_SIGNAL.reference_implementation import decode, encode
from protocol.mpcp.env.boundary import CrossLEnvironmentBoundary


def test_cross_x_and_cross_l_return_same_205_bit_signal():
    bits = "000" + "01" * 100 + "11"
    cfg = load_w3_config()
    cfg = replace(cfg, cross_system={
        **cfg.cross_system, "chain": ("W3Lgu", "PX", "EP_SIGNAL", "Cross-L")
    })
    plan = build_cross_x_plan(source="Agent Workbench", target="EP_SIGNAL",
                              intent="Verify 205-bit signal", mode="plan", config=cfg)
    chain = plan.event_chain
    assert plan.program.memory.get("CHAIN_ID") == plan.cross_id
    assert [e.system for e in chain.events] == ["W3Lgu", "PX", "EP_SIGNAL", "Cross-L"]
    assert not plan.governance["execute_allowed"]

    # The Workbench host invokes approved test operations after observing the plan.
    encoded = encode(bits)
    cross_x_answer = decode(encoded)
    assert plan.px.px_id
    cross_l_event = chain.events[-1]
    handoff = dispatch_cross_code("2,1", chain_id=chain.chain_id,
                                  event_id=cross_l_event.event_id,
                                  paper_context={"source_px": plan.px.px_id})
    assert handoff["state"] == "planned"
    assert handoff["cross_l_plan"]["workset"]["boundary"] == "observe"
    assert handoff["cross_l_plan"]["modew"] == "Adapter"
    assert not handoff["execution_allowed"] and not handoff["mutated"]

    unit = CrossLEnvironmentBoundary().ingress(
        handoff, payload={"head": "000", "pair": "01", "count": 100, "tail": "11"},
        paper={"TASK": "verify signal", "INTENT": "Recover the original bits"},
    )
    assert unit.chain_id == chain.chain_id and unit.event_id == cross_l_event.event_id
    pattern = unit.payload
    cross_l_answer = pattern["head"] + pattern["pair"] * pattern["count"] + pattern["tail"]
    assert cross_l_answer == cross_x_answer == bits

    answer = {"length": len(bits), "ones": bits.count("1"), "zeros": bits.count("0")}
    assert answer == {"length": 205, "ones": 102, "zeros": 103}
    for event, value in zip(chain.events, (
        {"intent": plan.program.event.get("INTENT")}, {"px": plan.px.px_id},
        {**answer, "bits": cross_x_answer}, {**answer, "bits": cross_l_answer},
    )):
        chain = bind_event_return(chain, event_id=event.event_id, return_value=value,
                                  status="completed", execute_allowed=False)
    assert chain.state == "completed" and not chain.mutated


def test_unknown_px_returns_review_on_same_event():
    cfg = load_w3_config()
    cfg = replace(cfg, cross_system={**cfg.cross_system, "chain": ("W3Lgu", "PX", "Cross-L")})
    plan = build_cross_x_plan(source="Agent Workbench", intent="Check unknown PX", config=cfg)
    event = plan.event_chain.events[-1]
    result = dispatch_cross_code("99,99", chain_id=plan.cross_id, event_id=event.event_id)
    assert result["state"] == "review" and not result["execution_allowed"]
    assert result["chain_id"] == plan.cross_id and result["event_id"] == event.event_id
