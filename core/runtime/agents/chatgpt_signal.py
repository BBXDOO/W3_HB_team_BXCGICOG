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
            return {**result, "status": "COMPLETED", "summary": "Two routes reproduced the input exactly."}
    return {**result, "summary": "Fewer than two usable routes were available."}
