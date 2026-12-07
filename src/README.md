# W3 source foundations

| Path | Runtime responsibility |
| --- | --- |
| [main.py](main.py) | Legacy bootstrap and heartbeat through `python -m src.main`. Its agent boot statuses are simulated. |
| [core/](core/README.md) | Condien, revision storage, and declarative Blueprint for MPCP. |
| [w3db/](w3db/) | In-process W3DB relation flow and append interface. |
| [modules/](modules/) | Historical registry snapshots. The runtime router reads the root [modules/registry.json](../modules/registry.json). |
| [logs/](logs/) and [utils/](utils/) | Reserved directories. The bootstrap currently writes to root `logs/engine/`. |

## W3DB discovery and smoke check

From the repository root, run:

```sh
python -m src.w3db
```

This checks the canonical W3DB service entry, appends a diagnostic event in a
fresh in-memory store, and replays the same event to verify deduplication. A
healthy run returns `ok: true` and one record each for XIZ, TUF, FBD, WHB, and
PRX. It leaves the shared runtime store untouched.

Python needs the checkout root on its import path. For Uvicorn started from
outside the checkout, pass the repository directory explicitly:

```sh
python -m uvicorn w3_api.main:app --app-dir /path/to/W3_HB_team_BXCGICOG --host 127.0.0.1 --port 8000
```

The registry separates W3DB service discovery from agent task routing.
Python callers use `src.w3db` and can supply a store explicitly. Its memory
backend is process-local. The existing W3-API cross response exposes a W3DB
append plan. Use the Python append interface when a caller is authorized to
record an event.
