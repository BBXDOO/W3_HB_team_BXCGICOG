"""Exercise compensating moves after failures in a mock relocation batch."""

import json
from pathlib import Path
import sqlite3
from tempfile import TemporaryDirectory

from probe import ROOT, ITEMS


def run_case(failure):
    with TemporaryDirectory(prefix="w3-relocation-recovery-") as directory:
        root = Path(directory)
        with sqlite3.connect(root / "registry.sqlite") as registry:
            with sqlite3.connect(root / "w3db.sqlite") as w3db:
                registry.execute("CREATE TABLE files (id TEXT PRIMARY KEY, path TEXT UNIQUE, origin TEXT)")
                w3db.execute("CREATE TABLE links (source TEXT, target TEXT, PRIMARY KEY (source, target))")
                expected = {}
                for file_id, (old, _) in ITEMS.items():
                    original = root / old
                    original.parent.mkdir(parents=True, exist_ok=True)
                    expected[old] = (ROOT / old).read_bytes()
                    original.write_bytes(expected[old])
                    registry.execute("INSERT INTO files VALUES (?, ?, ?)", (file_id, old, old))
                w3db.execute("INSERT INTO links VALUES ('TEST-V4', 'TEST-V2')")
                registry.commit()
                w3db.commit()
                before = registry.execute("SELECT * FROM files ORDER BY id").fetchall()
                steps = []
                updates = 0
                caught = None
                try:
                    with registry:
                        for old, new in ITEMS.values():
                            if steps and failure == "second_move":
                                raise OSError("injected failure before second move")
                            (root / new).parent.mkdir(parents=True, exist_ok=True)
                            (root / old).rename(root / new)
                            steps.append((old, new))
                        for file_id, (_, new) in ITEMS.items():
                            if updates and failure == "second_registry_update":
                                raise sqlite3.OperationalError("injected failure before second registry update")
                            registry.execute("UPDATE files SET path = ? WHERE id = ?", (new, file_id))
                            updates += 1
                except (OSError, sqlite3.Error) as error:
                    caught = str(error)
                    for old, new in reversed(steps):
                        (root / new).rename(root / old)
                checks = {
                    "fault_at_expected_stage": (
                        (len(steps), updates) == ((1, 0) if failure == "second_move" else (2, 1))
                        and caught is not None and caught.startswith("injected failure")
                    ),
                    "registry_restored": registry.execute("SELECT * FROM files ORDER BY id").fetchall() == before,
                    "original_paths_and_bytes_restored": all(
                        (root / old).is_file() and (root / old).read_bytes() == data
                        for old, data in expected.items()
                    ),
                    "no_files_left_at_new_paths": all(not (root / new).exists() for _, new in ITEMS.values()),
                    "w3db_relationship_unchanged": w3db.execute("SELECT * FROM links").fetchall()
                    == [("TEST-V4", "TEST-V2")],
                }
                return {"moves_before_failure": len(steps), "updates_before_failure": updates, "checks": checks}


def main():
    results = {name: run_case(name) for name in ("second_move", "second_registry_update")}
    checks = [passed for case in results.values() for passed in case["checks"].values()]
    print(json.dumps({"passed": sum(checks), "total": len(checks), "cases": results}, indent=2))
    return 0 if all(checks) else 1


if __name__ == "__main__":
    raise SystemExit(main())
