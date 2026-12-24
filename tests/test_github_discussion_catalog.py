from tools import github_discussion_catalog as catalog


def test_discussion_adapter_is_bound_to_host_repository(monkeypatch):
    monkeypatch.setenv("GITHUB_REPOSITORY", "BBXDOO/example")
    monkeypatch.setenv("W3_DISCUSSION_CATALOG_TOKEN", "fixture-token")
    calls = []

    def read_page(repository, token, cursor):
        calls.append((repository, token, cursor))
        return {
            "nodes": [{"id": cursor or "one", "name": "Category", "slug": cursor or "one"}],
            "pageInfo": {"hasNextPage": cursor is None, "endCursor": "two"},
        }

    monkeypatch.setattr(catalog, "read_page", read_page)
    adapter = catalog.category_adapter()
    assert adapter.available()
    assert not adapter.accepts({"repository": "other/example"})
    context = {"task_id": "test", "request": {"repository": "bbxdoo/example"}}
    assert adapter.accepts(context["request"])
    result = adapter.handler(context)
    assert calls == [("BBXDOO/example", "fixture-token", None), ("BBXDOO/example", "fixture-token", "two")]
    assert adapter.verifier(context, result)["passed"]
    result["categories"].append(result["categories"][0])
    assert not adapter.verifier(context, result)["passed"]
