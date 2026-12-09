"""Build a searchable, local catalog from saved IGPO tasks."""
import argparse
import json
from pathlib import Path


def catalog(root, query=""):
    directory = root / "repo_events" / "igpo" / "tasks"
    query = query.casefold().strip()
    output = []
    for path in sorted(directory.glob("*.json")):
        task = json.loads(path.read_text(encoding="utf-8"))
        request = task["source_id"]
        module = (task.get("destination") or {}).get("module")
        status = task["status"]
        if query and not any(query in str(value).casefold() for value in (request, module, status)):
            continue
        receipts = set()
        for item in task["evidence"]:
            ref = item["ref"]
            candidate = Path(ref)
            parts = candidate.parts
            if (len(parts) == 5 and parts[:2] == ("repo_events", "origin_agents")
                    and parts[2] == module and parts[3] == "logs" and candidate.suffix == ".json"):
                receipt = (root / candidate).resolve()
                if receipt.is_relative_to(root) and receipt.is_file():
                    receipts.add(ref)
        output.append({
            "request_id": request,
            "module": module,
            "status": status,
            "coverage": "receipt_present" if receipts else "receipt_unverified",
            "receipt_count": len(receipts),
        })
    return output


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=Path.cwd())
    parser.add_argument("--query", default="")
    args = parser.parse_args()
    print(json.dumps(catalog(args.root.resolve(), args.query), ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
