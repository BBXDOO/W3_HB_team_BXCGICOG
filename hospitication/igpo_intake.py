"""Translate an admitted IGPO issue into one fixed Origin work request."""
import json
import os
from pathlib import Path

TITLE = "IGPO: ChatGPT folder report"
GUIDE_PATH = "docs/guides/IGPO_TH.md"
GUIDE_INTENT = "IGPO guide summary: summarize the Thai IGPO user's guide."


def is_guide_summary_title(title):
    return "สรุป" in title and "คู่มือ" in title and "igpo" in title.casefold()


def is_igpo_title(title):
    return title == TITLE or is_guide_summary_title(title)


def request_from_event(event, allowed_logins):
    issue = event.get("issue", {})
    login = event.get("sender", {}).get("login", "").casefold()
    number = issue.get("number")
    title = issue.get("title") or ""
    if (
        event.get("action") != "opened"
        or not is_igpo_title(title)
        or "pull_request" in issue
        or not login
        or login not in allowed_logins
        or type(number) is not int
        or number < 1
    ):
        return None
    summary = is_guide_summary_title(title)
    return {
        "request_id": f"IGPO-ISSUE-{number}",
        "source": "BBEX",
        "target": "Copilot-Gm" if summary else "ChatGPT",
        "intent": GUIDE_INTENT if summary else "IGPO folder report: list the immediate entries in ChatGPT.",
        "payload": {"operations": [{"action": "read", "path": GUIDE_PATH} if summary else {"action": "list", "path": "ChatGPT"}]},
    }


def main():
    from workflows.igpo import run_folder_report

    event = json.loads(Path(os.environ["GITHUB_EVENT_PATH"]).read_text(encoding="utf-8"))
    allowed = {"bbxdoo"}
    allowed.update(login.strip().casefold() for login in os.environ.get("IGPO_ALLOWED_LOGINS", "").split(",") if login.strip())
    request = request_from_event(event, allowed)
    if request is None:
        return 0
    result = run_folder_report(Path.cwd(), request)
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return 0 if result["status"] in {"COMPLETED", "SKIPPED"} else 1


if __name__ == "__main__":
    raise SystemExit(main())
