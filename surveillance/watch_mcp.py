"""KEO • Sonde MCP sans secret ni données utilisateur. Option --full : 90 fiches."""
import argparse
from pathlib import Path
from urllib.error import HTTPError, URLError
import itertools
import json
import sys
import time
from urllib.request import Request, urlopen

URL = "https://keo-knowledge-bridge.lovable.app/mcp"
VERSION = "2025-03-26"
SHA = "250e3e10c945d9c9746d29c6327b8c3d42859094745657e9cf4c69b040119a36"
EXPECTED = set("keo_status keo_list keo_read keo_search keo_psy_fiche keo_ms_fiche keo_crisis_protocol local_sha256".split())


def check(condition, label):
    if not condition:
        raise ValueError(label)


def monitor(full=False):
    ids = itertools.count(1)
    headers = {"User-Agent": "KEO-Health/1.0 (+https://github.com/av974/Keo-udvi-ebp)", "Accept": "application/json, text/event-stream", "Content-Type": "application/json"}

    def rpc(method, params, notify=False):
        payload = {"method": method, "jsonrpc": "2.0", "params": params}
        if not notify:
            payload["id"] = next(ids)
        for attempt in range(3):
            try:
                response = urlopen(Request(URL, json.dumps(payload).encode(), headers), timeout=15)
                break
            except (URLError, TimeoutError) as exc:
                code = getattr(exc, 'code', None)
                print(method, payload.get("id"), code or type(exc).__name__, flush=True)
                if attempt == 2 or code not in (None, 429, 500, 502, 503, 504):
                    raise
                delay = 65 if code == 429 else 4 * (attempt + 1)
                if isinstance(exc, HTTPError):
                    retry = exc.headers.get("Retry-After", "")
                    exc.close()
                    if retry:
                        if not retry.isdigit() or int(retry) > 90:
                            raise
                        delay = max(delay, int(retry))
                time.sleep(delay)
        with response:
            check(response.url == URL, "Redirection MCP")
            if method == "initialize" and response.headers.get("Mcp-Session-Id"):
                headers["Mcp-Session-Id"] = response.headers["Mcp-Session-Id"]
            if notify:
                return
            raw = response.read(524289)
            check(len(raw) <= 524288, "Réponse excessive")
            if response.headers.get_content_type() == "text/event-stream":
                raw = next(line[5:] for line in raw.splitlines() if line.startswith(b"data:"))
            data = json.loads(raw)
            check(data.get("jsonrpc") == "2.0" and data.get("id") == payload["id"]
                  and "error" not in data and "result" in data, method)
            return data["result"]

    def call(name, **kwargs):
        result = rpc("tools/call", {"name": name, "arguments": kwargs})
        check(not result.get("isError"), name)
        return "\n".join(c["text"] for c in result["content"] if c["type"] == "text")

    init = rpc("initialize", {"protocolVersion": VERSION, "capabilities": {},
                              "clientInfo": {"name": "keo-watch", "version": "1.0"}})
    check(init["protocolVersion"] == VERSION and init["serverInfo"]["name"] == "keo-knowledge-bridge", "Initialisation")
    headers["MCP-Protocol-Version"] = VERSION
    rpc("notifications/initialized", {}, notify=True)
    names = {t["name"] for t in rpc("tools/list", {})["tools"]}
    check(names == EXPECTED, "Catalogue MCP différent des huit outils attendus")
    status = call("keo_status")
    check("Version : V15.9.0-FINALE" in status and "SHA-256 normalisé calculé : " + SHA in status, "Version ou empreinte")
    if full:
        source = "KEO-UDVI-EBP_maitre-master.zip/KEO-UDVI-EBP_maitre-master/keo-udvi-ebp.md"
        master = (Path(__file__).resolve().parents[1] / "keo-udvi-ebp.md").read_text(encoding="utf-8")
        check(source in call("keo_list", contains="/keo-udvi-ebp.md"), "Liste des sources")
        check(SHA in call("local_sha256", path=source), "Empreinte de la source distante")
        check(source in call("keo_search", query="MS024", max_results=1), "Recherche MS024")
        check("### §8.3" in call("keo_crisis_protocol"), "Section de crise")
        for start in range(0, len(master), 60000):
            part = call("keo_read", path=source, offset=start, limit=60000)
            expected = master[start:start+60000]
            suffix = f"\n[suite : offset={start + len(expected)}]" if start + len(expected) < len(master) else ""
            check(part.partition("\n")[2] == expected + suffix, f"Contenu distant à partir de {start}")
        print("Source distante identique au maître local, 90 fiches incluses. Liste, recherche, SHA-256 et section de crise vérifiés.")
    total = 0
    for kind, limit in (("PSY", 30), ("MS", 60)):
        for n in [1, limit]:
            if full:
                time.sleep(1)
            label = f"{kind}{n:03d}"
            print(label, flush=True)
            text = call(f"keo_{kind.lower()}_fiche", numero=n)
            check("### " + label + " " in text and len(text) > 180, label)
            total += 1
    print(f"MCP OK | 8 outils répertoriés | V15.9.0-FINALE et empreinte déclarée conformes | {total} fiches contrôlées")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--full", action="store_true")
    args = parser.parse_args()
    try:
        monitor(args.full)
    except HTTPError as exc:
        print("MCP HTTP", exc.code)
        sys.exit(3 if exc.code == 403 else 1)
    except Exception as exc:
        reason = str(exc) if type(exc) is ValueError else type(exc).__name__
        sys.exit("Échec MCP : " + reason)
