"""Check W3DB discovery and its append flow in isolated process memory."""

import json

from core.modules_loader.router import RouterError, load_service
from src.w3db import W3DBStore, append_envelope_to_w3db, build_append_envelope


def main() -> int:
    try:
        service = load_service("W3DB")
    except RouterError as exc:
        print(json.dumps({"ok": False, "service": "W3DB", "error": str(exc)}))
        return 1

    if service["python_module"] != __package__:
        print(json.dumps({"ok": False, "service": "W3DB", "error": "Registry import path mismatch"}))
        return 1

    store = W3DBStore()
    envelope = build_append_envelope(
        kind="diagnostic",
        source="src.w3db",
        subject="append-smoke-check",
        payload={"diagnostic": True},
    )
    first = append_envelope_to_w3db(envelope, store=store)
    first_records = store.stats()
    replay = append_envelope_to_w3db(envelope, store=store)
    records = store.stats()
    domains = ("xiz", "tuf", "fbd", "whb", "prx")
    expected_records = dict.fromkeys(domains, 1)
    checks = {
        "append": first.appended and first.status == "appended",
        "append_counts": first_records == expected_records,
        "replay": not replay.appended and replay.status == "already_appended",
        "replay_counts": records == expected_records,
        "replay_ids": all(
            getattr(first, f"{domain}_id") == getattr(replay, f"{domain}_id")
            for domain in domains
        ),
    }
    ok = all(checks.values())
    result = {
        "ok": ok,
        "service": "W3DB",
        "python_module": __package__,
        "backend": "memory",
        "append": first.status,
        "replay": replay.status,
        "records": records,
        "checks": checks,
    }
    print(json.dumps(result, indent=2))
    return 0 if ok else 1


if __name__ == "__main__":
    raise SystemExit(main())

