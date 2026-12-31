"""Exercise file lookup and relationship continuity in two mock SQLite stores."""

import json
from pathlib import Path
import shutil
import sqlite3
from tempfile import TemporaryDirectory


ROOT = Path(__file__).resolve().parents[4]
ITEMS = {
    "TEST-V2": ("docs/governance/manifesto-2.md", "archive/renamed-discourse-2.md"),
    "TEST-V4": ("docs/governance/DECLARATION_IV.md", "archive/renamed-discourse-4.md"),
}


def run(workspace, registry, w3db):
    registry.execute(
        "CREATE TABLE files (id TEXT PRIMARY KEY, path TEXT UNIQUE, origin TEXT, status TEXT)"
    )
    w3db.execute(
        "CREATE TABLE relationships (source TEXT, target TEXT, kind TEXT, "
        "PRIMARY KEY (source, target, kind))"
    )
    originals = {}
    for file_id, (old, _) in ITEMS.items():
        originals[file_id] = (ROOT / old).read_bytes()
        copy = workspace / old
        copy.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(ROOT / old, copy)
        registry.execute("INSERT INTO files VALUES (?, ?, ?, 'active')", (file_id, old, old))
    w3db.execute("INSERT INTO relationships VALUES ('TEST-V4', 'TEST-V2', 'references')")

    def records():
        return registry.execute("SELECT id, path, origin, status FROM files ORDER BY id").fetchall()

    def relationships():
        return w3db.execute("SELECT source, target, kind FROM relationships").fetchall()

    def lookup(file_id):
        return next(row for row in records() if row[0] == file_id)

    before_relations = relationships()
    before_origins = {row[0]: row[2] for row in records()}

    # Move both copies in one batch and update their current locations only.
    (workspace / "archive").mkdir()
    with registry:
        for file_id, (old, new) in ITEMS.items():
            (workspace / old).rename(workspace / new)
            registry.execute("UPDATE files SET path = ? WHERE id = ?", (new, file_id))

    checks = {
        "both_ids_resolve_to_their_new_names": all(lookup(i)[1] == pair[1] for i, pair in ITEMS.items()),
        "both_original_paths_are_absent": all(not (workspace / old).exists() for old, _ in ITEMS.values()),
        "both_files_keep_their_exact_bytes": all(
            (workspace / lookup(i)[1]).read_bytes() == originals[i] for i in ITEMS
        ),
        "registry_still_has_exactly_two_original_ids": {row[0] for row in records()} == set(ITEMS),
        "origins_survive_moves": {row[0]: row[2] for row in records()} == before_origins,
        "relationship_survives_moves_without_duplicate": relationships() == before_relations,
    }

    # Absence is an observation. Retirement is a separate, explicit operation.
    file_id = "TEST-V2"
    moved_file = workspace / lookup(file_id)[1]
    moved_file.unlink()
    checks["missing_file_does_not_retire_or_remove_entry"] = (
        not moved_file.exists() and lookup(file_id)[3] == "active"
    )
    checks["missing_file_retains_origin_and_relationship"] = (
        lookup(file_id)[2] == before_origins[file_id] and relationships() == before_relations
    )
    with registry:
        registry.execute("UPDATE files SET status = 'retired' WHERE id = ?", (file_id,))
    checks["explicit_retirement_keeps_id_last_path_and_origin"] = (
        lookup(file_id) == (file_id, ITEMS[file_id][1], before_origins[file_id], "retired")
    )
    checks["retirement_preserves_relationship_without_duplicate"] = (
        relationships() == before_relations and {row[0] for row in records()} == set(ITEMS)
    )
    checks["other_file_remains_active_and_intact"] = (
        lookup("TEST-V4")[3] == "active"
        and (workspace / lookup("TEST-V4")[1]).read_bytes() == originals["TEST-V4"]
    )
    return checks


def main():
    with TemporaryDirectory(prefix="w3-file-lifecycle-") as temporary:
        workspace = Path(temporary)
        with sqlite3.connect(workspace / "grtc.sqlite") as registry:
            with sqlite3.connect(workspace / "w3db.sqlite") as w3db:
                checks = run(workspace, registry, w3db)
    print(json.dumps({"passed": sum(checks.values()), "total": len(checks), "checks": checks}, indent=2))
    return 0 if all(checks.values()) else 1


if __name__ == "__main__":
    raise SystemExit(main())
