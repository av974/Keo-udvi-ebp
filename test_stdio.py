import asyncio
from pathlib import Path
import sys
from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client

async def test_stdio():
    root = Path(__file__).resolve().parent
    params = StdioServerParameters(command=sys.executable, args=[str(root / "keo_service.py"), "--stdio"])
    async with stdio_client(params) as streams, ClientSession(*streams) as client:
        await client.initialize()
        tools = await client.list_tools()
        assert {t.name for t in tools.tools} == {"catalogue", "lire"}
        docs = [root / "keo-udvi-ebp.md", *sorted((root / "knowledge").glob("*.md"))]
        for doc in docs:
            reply = await client.call_tool("lire", {"nom": doc.stem})
            assert not reply.is_error and reply.content[0].text == doc.read_text(encoding="utf-8")
        assert (await client.call_tool("lire", {"nom":"../LICENSE"})).is_error
        print(f"MCP stdio : {len(docs)} documents et refus hors catalogue vérifiés")

if __name__ == "__main__":
    asyncio.run(test_stdio())
