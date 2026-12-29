import asyncio
from langchain_mcp_adapters.client import MultiServerMCPClient


async def main() -> None:
    client = MultiServerMCPClient(
        {
            "hybrid_rag": {
                "command": "uv",
                "args": ["run", "python", "-m", "mcp_server.server"],
                "transport": "stdio",
            }
        }
    )
    tools = await client.get_tools()
    print("Loaded MCP tools:", [t.name for t in tools])

    search_tool = next(t for t in tools if t.name == "hybrid_search")
    result = await search_tool.ainvoke({"query": "citation rules", "top_k": 3})
    print("Search result:", result)


if __name__ == "__main__":
    asyncio.run(main())
