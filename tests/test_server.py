from mcp_server.server import format_citations, hybrid_search


def test_hybrid_search_returns_citations():
    payload = hybrid_search("citation rules", top_k=3)
    assert payload["query"] == "citation rules"
    assert len(payload["results"]) >= 1
    assert "citation" in payload["results"][0]


def test_format_citations():
    assert format_citations(["doc_001", "doc_002"]) == ["[doc_001]", "[doc_002]"]
