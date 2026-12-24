"""ChatGPT's local workers for comparing W3 binary round trips."""

from hashlib import sha256

from .origin_operations import OriginFiles


def ep_signal(bits):
    from protocol.EP_SIGNAL.ep_signal_adapter import from_ep_signal, to_ep_signal

    packet = to_ep_signal(bits)
    return from_ep_signal(packet), {"packet_chars": len(packet)}


def rytm(bits):
    from protocol.EP_SIGNAL.ep_signal_adapter import from_rytm_signal, to_rytm_signal

    packet = to_rytm_signal(bits)
    return from_rytm_signal(packet), {"packet_chars": len(packet)}


def file_void(bits):
    from protocol.files_void.core import create_void

    source = create_void(source_ref="chatgpt:signal_roundtrip", source_body=bits)
    active = source.resolve().manifest("BIN")
    released = active.release()
    return active.manifestation.content, {"state": released.state}


# Order reflects the job: compare two signal encodings first, then use
# File.void as a raw-bit reference when a signal route is unavailable.
ROUTES = {
    "ep_signal": ("protocol/EP_SIGNAL/ep_signal_adapter.py", ep_signal),
    "rytm": ("protocol/EP_SIGNAL/rytm.py", rytm),
    "file_void": ("protocol/files_void/core.py", file_void),
}


def compare_signal_routes(task, context, payload):
    result = {
        "contract_version": "1.0",
        "module": "ChatGPT",
        "task": task,
        "trace_id": context.get("trace_id"),
        "capability": "signal_roundtrip",
        "status": "REVIEW_REQUIRED",
        "artifacts": [],
        "mutated": False,
        "traceable": True,
        "review": True,
    }
    bits = payload.get("bits")
    excluded = payload.get("excluded_routes", [])
    if not isinstance(bits, str) or not 1 <= len(bits) <= 65536 or set(bits) - {"0", "1"}:
        return {**result, "summary": "Expected 1 to 65536 binary digits."}
    if not isinstance(excluded, list) or any(
        not isinstance(route, str) or route not in ROUTES for route in excluded
    ):
        return {**result, "summary": "excluded_routes must list registered route IDs."}

    try:
        identity = OriginFiles("ChatGPT", context.get("authority_context"))
    except (OSError, ValueError, TypeError):
        return {**result, "summary": "ChatGPT runtime IDP could not be loaded."}

    profile = identity.profile
    result["idp"] = {
        "path": str(identity.profile_path.relative_to(identity.root)),
        "version": profile.get("version"),
    }
    result["input_bits"] = len(bits)
    result["input_sha256"] = sha256(bits.encode("ascii")).hexdigest()
    planned = [name for name in ROUTES if name not in excluded]
    result["plan"] = {"goal": "exact_binary_roundtrip", "candidates": planned, "excluded": excluded}
    receipts = result["receipts"] = []
    for route in planned:
        source, worker = ROUTES[route]
        try:
            restored, evidence = worker(bits)
        except ImportError:
            receipts.append({"route": route, "source": source, "status": "UNAVAILABLE"})
            continue
        passed = restored == bits
        receipts.append({
            "route": route,
            "source": source,
            "status": "PASS" if passed else "FAIL",
            "output_sha256": sha256(restored.encode("ascii")).hexdigest(),
            **evidence,
        })
        if not passed:
            return {**result, "status": "FAILED", "summary": "A route returned different bits."}
        if sum(receipt["status"] == "PASS" for receipt in receipts) == 2:
            return {**result, "status": "COMPLETED", "review": False,
                    "summary": "Two routes reproduced the input exactly."}
    return {**result, "summary": "Fewer than two usable routes were available."}


def signal_roundtrip_checks(stage, result):
    """Check the saved result against the planned input without rerunning it."""
    payload = stage["request"].get("payload", {})
    agent = result["agent_result"]
    bits = payload.get("bits")
    excluded = payload.get("excluded_routes", [])
    if (
        stage["task"] != "design"
        or stage["module"] != "ChatGPT"
        or payload.get("operation") != "signal_roundtrip"
        or not isinstance(bits, str)
        or not 1 <= len(bits) <= 65536
        or set(bits) - {"0", "1"}
        or not isinstance(excluded, list)
        or any(not isinstance(route, str) or route not in ROUTES for route in excluded)
    ):
        return [{"name": "signal_request", "passed": False}]

    expected = sha256(bits.encode("ascii")).hexdigest()
    candidates = [route for route in ROUTES if route not in excluded]
    receipts = agent.get("receipts")
    if not isinstance(receipts, list) or any(not isinstance(item, dict) for item in receipts):
        return [{"name": "signal_receipts", "passed": False}]
    visited = [item.get("route") for item in receipts]
    passed = [item for item in receipts if item.get("status") == "PASS"]
    return [
        {"name": "signal_result_identity", "passed": (
            result.get("module") == agent.get("module") == "ChatGPT"
            and result.get("task") == agent.get("task") == "design"
            and result.get("status") == agent.get("status") == "COMPLETED"
            and bool(result.get("trace_id"))
            and result.get("trace_id") == agent.get("trace_id")
        )},
        {"name": "signal_input_matches_request", "passed": (
            agent.get("input_sha256") == expected and agent.get("input_bits") == len(bits)
        )},
        {"name": "signal_routes_match_plan", "passed": (
            agent.get("plan") == {
                "goal": "exact_binary_roundtrip", "candidates": candidates, "excluded": excluded,
            }
            and visited == candidates[:len(visited)]
            and all(item.get("source") == ROUTES[item["route"]][0] for item in receipts)
            and all(item.get("status") in ("PASS", "UNAVAILABLE") for item in receipts)
        )},
        {"name": "two_exact_signal_roundtrips", "passed": (
            len(passed) == 2
            and receipts[-1]["status"] == "PASS"
            and all(item.get("output_sha256") == expected for item in passed)
            and all(item.get("state") == "RELEASED" for item in passed if item.get("route") == "file_void")
        )},
    ]
