"""Simulate abrupt process exit and inspect a mock relocation on restart."""

import hashlib
import json
import os
from pathlib import Path
import sqlite3
import subprocess
import sys
from tempfile import TemporaryDirectory

from probe import ITEMS, ROOT


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def read_intent(root):
    return json.loads((root / "intent.json").read_text(encoding="utf-8"))


def stop_mid_move(root, stop_after):
    intent = read_intent(root)
    with sqlite3.connect(root / "registry.sqlite") as registry:
        for index, item in enumerate(intent, 1):
            (root / item["old"]).rename(root / item["new"])
            if index == stop_after == 1:
                os._exit(71)
        registry.execute("UPDATE files SET path = ? WHERE id = ?", (intent[0]["new"], intent[0]["id"]))
        os._exit(72)


def inspect(root):
    with sqlite3.connect((root / "registry.sqlite").as_uri() + "?mode=ro", uri=True) as registry:
        registry_paths = dict(registry.execute("SELECT id, path FROM files"))
    with sqlite3.connect((root / "w3db.sqlite").as_uri() + "?mode=ro", uri=True) as w3db:
        links = w3db.execute("SELECT source, target FROM links ORDER BY source").fetchall()
    rows = []
    for item in read_intent(root):
        observed = {}
        for key in ("old", "new"):
            path = root / item[key]
            observed[key] = digest(path) if path.is_file() else None
        rows.append({"id": item["id"], "observed": observed, "registry_path": registry_paths[item["id"]]})
    return {"rows": rows, "links": links}


def run_case(root, stop_after):
    (root / "archive").mkdir()
    intent = []
    for file_id, (old, new) in ITEMS.items():
        path = root / old
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes((ROOT / old).read_bytes())
        intent.append({"id": file_id, "old": old, "new": new, "sha256": digest(path)})
    with (root / "intent.json").open("x", encoding="utf-8") as file:
        json.dump(intent, file)
        file.flush()
        os.fsync(file.fileno())
    with sqlite3.connect(root / "registry.sqlite") as registry:
        registry.execute("CREATE TABLE files (id TEXT PRIMARY KEY, path TEXT NOT NULL)")
        registry.executemany("INSERT INTO files VALUES (?, ?)", [(i["id"], i["old"]) for i in intent])
    with sqlite3.connect(root / "w3db.sqlite") as w3db:
        w3db.execute("CREATE TABLE links (source TEXT, target TEXT)")
        w3db.execute("INSERT INTO links VALUES ('TEST-V4', 'TEST-V2')")

    command = [sys.executable, str(Path(__file__).resolve())]
    stopped = subprocess.run([*command, "stop", str(root), str(stop_after)], check=False)
    restarted = subprocess.check_output([*command, "inspect", str(root)], text=True)
    report = json.loads(restarted)
    expected_locations = [
        {"old": None, "new": i["sha256"]} if index <= stop_after else {"old": i["sha256"], "new": None}
        for index, i in enumerate(intent, 1)
    ]
    checks = {
        "child_exited_at_injected_stop": stopped.returncode == (71 if stop_after == 1 else 72),
        "intent_survived_with_original_ids_paths_and_hashes": read_intent(root) == intent,
        "restart_identified_correct_file_locations_and_hashes": (
            [row["observed"] for row in report["rows"]] == expected_locations
        ),
        "registry_paths_remain_at_last_commit": (
            [(row["id"], row["registry_path"]) for row in report["rows"]]
            == [(i["id"], i["old"]) for i in intent]
        ),
        "w3db_relationship_unchanged": report["links"] == [["TEST-V4", "TEST-V2"]],
        "inspection_did_not_move_files": [
            {"old": digest(root / i["old"]) if (root / i["old"]).is_file() else None,
             "new": digest(root / i["new"]) if (root / i["new"]).is_file() else None}
            for i in intent
        ] == expected_locations,
    }
    return checks


def main():
    if len(sys.argv) > 1:
        action, directory, *args = sys.argv[1:]
        root = Path(directory)
        if action == "stop":
            stop_mid_move(root, int(args[0]))
        elif action == "inspect":
            print(json.dumps(inspect(root)))
        else:
            raise ValueError("unknown action")
        return 0
    cases = {}
    for name, stop_after in (("after_first_move", 1), ("after_both_moves_and_uncommitted_update", 2)):
        with TemporaryDirectory(prefix="w3-crash-probe-") as temporary:
            cases[name] = run_case(Path(temporary), stop_after)
    checks = [value for case in cases.values() for value in case.values()]
    print(json.dumps({"passed": sum(checks), "total": len(checks), "cases": cases}, indent=2))
    return 0 if all(checks) else 1


if __name__ == "__main__":
    raise SystemExit(main())
