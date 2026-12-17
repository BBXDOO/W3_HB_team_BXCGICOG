"""Exercise Cross-X planning and Paper-authorized EP_SIGNAL in a local sandbox."""
import hashlib
import json
from pathlib import Path
import re
import sys
from tempfile import TemporaryDirectory
from time import perf_counter_ns

sys.path.insert(0, str(Path(__file__).resolve().parents[4]))

from cross_x.core import build_cross_x_plan
from protocol.EP_SIGNAL.reference_implementation import decode, encode
from protocol.files_void.core import create_void
from protocol.mpcp.lib.registry import LibraryRegistry
from protocol.mpcp.modew.base_modew import BaseModew
from protocol.mpcp.runtime.paper import PaperPackRuntime, PaperPermit
from src.core.condien import Condien


class SignalModew(BaseModew):
    def __init__(self, patterns):
        super().__init__()
        self.patterns = patterns

    def stage_D_process(self, data):
        layers = data["CONDIEN"]["layers"]
        assert set(layers) == {"A"}
        context = layers["A"]["interpretation"]
        bits = data["CONTENT"]["bits"]
        fingerprint = hashlib.sha256(bits.encode("ascii")).hexdigest()
        key = (context, fingerprint)
        cached = self.patterns.get(key)
        reused = cached is not None
        if reused:
            descriptor, ep_packet = cached
        else:
            ep_packet = encode(bits)
            pair = re.search(r"(?:01){2,}", bits) if context == "alternating" else None
            if pair:
                descriptor = {"head": bits[:pair.start()], "pair": "01",
                              "count": len(pair[0]) // 2, "tail": bits[pair.end():]}
            else:
                descriptor = {"ep_signal": ep_packet}

        def expand(record):
            value = json.loads(record.source_body)
            if "ep_signal" in value:
                return decode(value["ep_signal"])
            return value["head"] + value["pair"] * value["count"] + value["tail"]

        source = create_void(source_ref=fingerprint, source_body=json.dumps(descriptor))
        active = source.resolve().manifest("BIN", resolver=expand)
        if active.manifestation.content != bits:
            raise ValueError("Signal pattern round trip failed")
        final = active.release()
        if not reused:
            self.patterns[key] = (descriptor, ep_packet)
        return {"ep_signal": ep_packet,
                "reused": reused, "context": context, "descriptor": descriptor,
                "void_state": final.state, "source_hash_unchanged": source.source_hash == final.source_hash}


def run(root):
    bits = "000" + "01" * 100 + "11"
    patterns = {}
    library = LibraryRegistry()
    library.register_equipment("workbench-ep-signal", lambda: SignalModew(patterns),
                               group="bridge", capabilities=["ep_signal_roundtrip"])
    library.activate_equipment(["workbench-ep-signal"])
    runtime = PaperPackRuntime(root / "papers")
    results = []

    for index, context in enumerate(("alternating", "alternating", "raw"), 1):
        start = perf_counter_ns()
        plan = build_cross_x_plan(source="Agent Workbench", intent="test EP_SIGNAL",
                                  target="MPCP", payload={"bits": bits})
        assert not plan.mutated and not plan.governance["execute_allowed"]
        condien = Condien("signal-context", layers=["A", "B"])
        condien.get_layer("A").data["interpretation"] = context
        condien.get_layer("B").data["ignored"] = "outside read scope"
        pack = {"PAPER_PACK_ID": f"EP-PACK-{index}", "CHAIN_ID": plan.cross_id,
                "EVENT_ID": f"EP-EVENT-{index}", "RESPONSIBLE_MODULE": "MPCP",
                "RETURN_TO": "MPCP", "SCOPE": "workbench",
                "BOUNDARY": "sandbox", "PAPERS": [
                    {"PAPER_ID": "SIGNAL", "TASK": "encode signal",
                     "INTENT": "verify exact round trip", "READ": ["LAYER_A"], "DENY": ["LAYER_B"],
                     "CONTENT": {"bits": bits}}]}
        routes = {"SIGNAL": "workbench-ep-signal"}

        def verify(paper, envelope):
            result = envelope["result"]
            return {"passed": decode(result["ep_signal"]) == paper["CONTENT"]["bits"]
                    and result["void_state"] == "RELEASED"
                    and result["source_hash_unchanged"], "check": "exact_ep_roundtrip"}

        before = dict(patterns)
        preview = runtime.run(pack, routes=routes, verify=verify, condien=condien)
        assert preview["state"] == "WAIT" and patterns == before
        permit = PaperPermit(preview["pack_hash"], "SIGNAL", routes["SIGNAL"], "workbench:test")
        report = runtime.run(pack, routes=routes, permits=[permit], verify=verify, condien=condien)
        entry = report["papers"]["SIGNAL"]
        if report["state"] != "SUCCESS":
            raise RuntimeError(report)
        result = entry["result"]["result"]
        assert result["reused"] == (index == 2)
        assert result["context"] == context
        if context == "alternating":
            assert result["descriptor"] == {"head": "000", "pair": "01", "count": 100, "tail": "11"}
        results.append({"round": index, "context": context, "before_permit": preview["state"],
                        "status": entry["status"], "verified": entry["verification"]["passed"],
                        "reused": result["reused"], "bit_count": len(bits),
                        "cross_id": plan.cross_id, "void_state": result["void_state"],
                        "elapsed_ms": round((perf_counter_ns() - start) / 1e6, 3)})
    return results


if __name__ == "__main__":
    with TemporaryDirectory(prefix="w3-ep-signal-") as directory:
        print(json.dumps(run(Path(directory)), indent=2))
