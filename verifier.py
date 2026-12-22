import asyncio,httpx,hashlib
from mcp import ClientSession
from mcp.client.streamable_http import streamable_http_client
url="http://127.0.0.1:8765"
async def test():
    with httpx.Client(base_url=url,trust_env=False) as c:
        assert "/documents" in c.get("/openapi.json").json()["paths"]
        docs=c.get("/documents").json()
        assert len(docs)==13
        assert c.get("/documents/inconnu").status_code==404
        assert c.get("/.well-known/agent-card.json").json()["url"]==url+"/a2a"
        msg=dict(kind="message",messageId="test",role="user",parts=[dict(kind="text",text="catalogue")])
        assert c.post("/a2a",json=dict(jsonrpc="2.0",id=1,method="message/send",params=dict(message=msg))).json()["result"]["parts"][0]["text"].splitlines()==docs
        print("OpenAPI + A2A OK")
        async with streamable_http_client(url+"/mcp/") as (r,w,_):
            async with ClientSession(r,w) as s:
                await s.initialize()
                assert len((await s.list_tools()).tools)==2
                for name in docs:
                    data=(await s.call_tool("lire",{"nom":name})).content[0].text
                    assert data==c.get("/documents/"+name).json()
                    if name=="keo-udvi-ebp":
                        assert hashlib.sha256(data.encode()).hexdigest()=="6ba1368f089900a0b29c188a6ed81290a316c1a5baf641646c2c7215fd822f46"
                print("MCP OK",len(docs))
asyncio.run(test())
