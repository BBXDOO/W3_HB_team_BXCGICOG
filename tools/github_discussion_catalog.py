"""Read Discussion category metadata for the repository trusted by the host."""

from http.client import HTTPSConnection
import json
import os

from workflows.support_catalog import Adapter

CAPABILITY = "github_discussion_catalog_read"
QUERY = """
query($owner: String!, $name: String!, $after: String) {
  repository(owner: $owner, name: $name) {
    discussionCategories(first: 100, after: $after) {
      nodes { id name slug }
      pageInfo { hasNextPage endCursor }
    }
  }
}
"""


def read_page(repository, token, cursor):
    owner, name = repository.split("/")
    body = json.dumps({"query": QUERY, "variables": {
        "owner": owner, "name": name, "after": cursor,
    }})
    connection = HTTPSConnection("api.github.com", timeout=10)
    try:
        connection.request("POST", "/graphql", body, {
            "Authorization": f"Bearer {token}",
            "Content-Type": "application/json",
            "User-Agent": "W3-Orchestration",
        })
        response = connection.getresponse()
        if response.status != 200:
            raise ValueError(f"GitHub API returned HTTP {response.status}")
        data = json.loads(response.read(1_000_000))
    finally:
        connection.close()
    if data.get("errors"):
        codes = sorted({str(error.get("type", "UNKNOWN")) for error in data["errors"]})
        raise ValueError(f"GitHub GraphQL error ({', '.join(codes)})")
    return data["data"]["repository"]["discussionCategories"]


def category_adapter():
    # The request selects the capability. Only the host supplies repository and token.
    repository = os.environ.get("GITHUB_REPOSITORY", "")
    token = os.environ.get("W3_DISCUSSION_CATALOG_TOKEN", "")

    def accepts(request):
        requested = request.get("repository")
        return isinstance(requested, str) and requested.casefold() == repository.casefold()

    def fetch(context):
        result = {"repository": repository, "task_id": context["task_id"],
                  "resolved": False, "mutated": False, "categories": []}
        cursor = None
        try:
            for _ in range(10):
                page = read_page(repository, token, cursor)
                result["categories"].extend(page["nodes"])
                info = page["pageInfo"]
                if info["hasNextPage"] is False:
                    return {**result, "resolved": True}
                next_cursor = info["endCursor"]
                if not next_cursor or next_cursor == cursor:
                    break
                cursor = next_cursor
        except (OSError, ValueError, KeyError, TypeError) as exc:
            reason = str(exc) if isinstance(exc, ValueError) and str(exc).startswith("GitHub ") else type(exc).__name__
            return {**result, "reason": reason}
        return {**result, "reason": "Discussion category pagination did not finish."}

    def verify(context, result):
        nodes = result["categories"]
        valid = all(
            isinstance(node, dict)
            and set(node) == {"id", "name", "slug"}
            and all(isinstance(value, str) and value for value in node.values())
            for node in nodes
        )
        return {"passed": (
            result["resolved"] is True
            and result["repository"] == repository
            and accepts(context["request"])
            and result["task_id"] == context["task_id"]
            and valid
            and len({node["id"] for node in nodes}) == len(nodes)
        )}

    return Adapter(
        "tools/github_discussion_catalog.py", "TOOL", frozenset({CAPABILITY}),
        fetch, verify, available=lambda: bool(token) and len(repository.split("/")) == 2,
        accepts=accepts,
    )
