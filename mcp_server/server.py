from mcp.server.fastmcp import FastMCP

mcp = FastMCP("hybrid-rag-mcp")


@mcp.tool()
def hybrid_search(query: str, top_k: int = 5) -> dict:
    """Search knowledge base using hybrid retrieval (BM25 + vector + RRF stub)."""
    return {
        "query": query,
        "top_k": top_k,
        "results": [
            {
                "doc_id": "doc_001",
                "score": 0.92,
                "snippet": "Replace this stub with your Project 1 hybrid_rag_assistant retrieval call.",
                "citation": "[doc_001#p1]",
            }
        ],
    }


@mcp.tool()
def format_citations(doc_ids: list[str]) -> list[str]:
    """Return grounded citation tags for retrieved document IDs."""
    return [f"[{doc_id}]" for doc_id in doc_ids]


if __name__ == "__main__":
    mcp.run(transport="stdio")
