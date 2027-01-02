from pathlib import Path
from contextlib import asynccontextmanager
from uuid import uuid4
from fastapi import FastAPI, HTTPException
from starlette.middleware.trustedhost import TrustedHostMiddleware
from mcp.server.mcpserver import MCPServer
import uvicorn

root = Path(__file__).resolve().parent
docs = {p.stem:p for p in root.glob("knowledge/*.md")}
docs["keo-udvi-ebp"] = next(root.glob("keo-udvi-ebp.md"))
base = "http://127.0.0.1:8765"
mcp = MCPServer("KEO")

@asynccontextmanager
async def lifespan(app):
    async with mcp.session_manager.run():
        yield

app = FastAPI(title="KEO local", lifespan=lifespan, servers=[{"url":base}])
app.add_middleware(TrustedHostMiddleware, allowed_hosts=["127.0.0.1","localhost"])

@app.get("/documents", operation_id="catalogue")
@mcp.tool()
def catalogue() -> list[str]:
    """Liste les identifiants des documents KEO."""
    return sorted(docs)

@app.get("/documents/{nom}", operation_id="lire")
@mcp.tool()
def lire(nom:str) -> str:
    """Lit un document KEO par identifiant exact."""
    if nom not in docs:
        raise HTTPException(404, "Document inconnu")
    return docs[nom].read_text(encoding="utf-8")

@app.get("/.well-known/agent-card.json", include_in_schema=False)
def card():
    return dict(name="KEO", description="Consultation documentaire locale", url=base+"/a2a",
        version="15.9.2", protocolVersion="0.3.0", preferredTransport="JSONRPC",
        capabilities={"streaming":False}, defaultInputModes=["text/plain"],
        defaultOutputModes=["text/plain"], skills=[dict(id="lire",name="Lire",
        description="Envoyer catalogue ou un identifiant de document",tags=["KEO"])])

@app.post("/a2a", include_in_schema=False)
def send(body:dict):
    reply = {"jsonrpc":"2.0","id":body.get("id")}
    if body.get("method") != "message/send":
        return reply | {"error":{"code":-32601,"message":"Method not found"}}
    try:
        msg = body["params"]["message"]
        part, = msg["parts"]
        if msg["role"]!="user" or part["kind"]!="text" or not msg["messageId"]:
            raise ValueError
        key = part["text"].strip()
        answer = "\n".join(catalogue()) if key=="catalogue" else lire(key)
    except (KeyError,TypeError,ValueError,AttributeError,HTTPException):
        return reply | {"error":{"code":-32602,"message":"Envoyer catalogue ou un identifiant valide"}}
    return reply | {"result":dict(kind="message",role="agent",messageId=str(uuid4()),
        parts=[dict(kind="text",text=answer)])}

app.mount("/mcp", mcp.streamable_http_app(streamable_http_path="/", json_response=True, stateless_http=True))
if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser()
    parser.add_argument("--stdio", action="store_true", help="Canal MCP local, sans port réseau")
    if parser.parse_args().stdio:
        mcp.run(transport="stdio")
    else:
        uvicorn.run(app,host="127.0.0.1",port=8765,access_log=False)
