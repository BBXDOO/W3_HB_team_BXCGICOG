"""Translate an admitted IGPO issue into one fixed Origin work request."""
import json
import os
from pathlib import Path

TITLE = "IGPO: ChatGPT folder report"


def request_from_event(event, allowed_logins):
    issue = event.get("issue", {})
    login = event.get("sender", {}).get("login", "").casefold()
    number = issue.get("number")
    if (
        event.get("action") != "opened"
        or issue.get("title") != TITLE
        or "pull_request" in issue
        or not login
        or login not in allowed_logins
        or type(number) is not int
        or number < 1
    ):
        return None
    return {
        "request_id": f"IGPO-ISSUE-{number}",
        "source": "BBEX",
        "target": "ChatGPT",
        "intent": "IGPO folder report: list the immediate entries in ChatGPT.",
        "payload": {"operations": [{"action": "list", "path": "ChatGPT"}]},
    }


def main():
    from tools.origin_cycle import directed_work

    event = json.loads(Path(os.environ["GITHUB_EVENT_PATH"]).read_text(encoding="utf-8"))
    allowed = {"bbxdoo"}
    allowed.update(login.strip().casefold() for login in os.environ.get("IGPO_ALLOWED_LOGINS", "").split(",") if login.strip())
    request = request_from_event(event, allowed)
    if request is None:
        return 0
    result = directed_work(Path.cwd(), "ChatGPT", request)
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return 0 if result["status"] in {"COMPLETED", "SKIPPED"} else 1


if __name__ == "__main__":
    raise SystemExit(main())
