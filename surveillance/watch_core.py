"""Contrôles hors ligne de V15.9.1-FINALE à lancer à la racine du dépôt."""
import hashlib
import json
import re
from pathlib import Path

RAW = "6ba1368f089900a0b29c188a6ed81290a316c1a5baf641646c2c7215fd822f46"
NORMAL = "1d41a2ec61b8387e07d00392e8166fdfc80d077d2f02997796e84a85dcaaf98d"
VERSION = "15.9.1"
NAME = "keo-udvi-ebp"
MCP = "https://keo-knowledge-bridge.lovable.app/mcp"


def check(ok, subject):
    if not ok:
        raise SystemExit("Écart KEO : " + subject)


def read(path):
    return Path(path).read_text(encoding="utf-8")


def main():
    raw = Path(NAME + ".md").read_bytes()
    check(len(raw) == 189793 and raw.count(b"\n") == 1961, "taille ou lignes du maître")
    text = raw.decode("utf-8")
    heads = re.findall(r"^### ((?:PSY|MS)\d+) (.+)$", text, re.M)
    expected = [f"{p}{n:03}" for p, end in (("PSY", 30), ("MS", 60))
                for n in range(1, end + 1)]
    check([code for code, _ in heads] == expected, "séquence des 90 fiches")
    for code, title in heads:
        check(f"`/{code.lower()}`" in title, f"commande de {code}")
    check(hashlib.sha256(raw).hexdigest() == RAW, "SHA-256 brut du maître")
    body = b"".join(line for line in raw.splitlines(True)
                    if not line.startswith(b"**SHA-256:**"))
    check(hashlib.sha256(body).hexdigest() == NORMAL, "SHA-256 normalisé")
    print("Maître intact, 30 PSY et 60 MS avec commandes correspondantes.")

    plugin = json.loads(read(".claude-plugin/plugin.json"))
    market = json.loads(read(".claude-plugin/marketplace.json"))
    check(plugin["name"] == market["name"] == NAME, "nom du plugin")
    check(plugin["version"] == market["metadata"]["version"] == VERSION, "version Claude")
    check(any(p["name"] == NAME and p["version"] == VERSION and p["source"] == "./"
              for p in market["plugins"]), "référencement marketplace")
    check(plugin["skills"] == "./.agents/skills/", "dossier des compétences")
    skill = read(f".agents/skills/{NAME}/SKILL.md")
    check(f'source_sha256_normalized: "{NORMAL}"' in skill, "empreinte de la compétence")
    check(plugin["mcpServers"] == {"keo-knowledge-bridge": {"type": "http", "url": MCP}},
          "configuration MCP Claude")
    check(json.loads(read(".vscode/mcp.json"))["servers"]["keo"] == {
        "type": "stdio", "command": "python",
        "args": ["${workspaceFolder}/keo_service.py", "--stdio"]
    } and Path("keo_service.py").is_file(), "configuration locale VS Code")
    check('sandbox_mode = "read-only"' in read(f".codex/agents/{NAME}.toml").splitlines(),
          "lecture seule de l’agent Codex")
    cff = read("CITATION.cff").splitlines()
    check(f'version: "{VERSION}-FINALE"' in cff, "version de la citation")
    check(plugin["license"] == "CC-BY-NC-SA-4.0" and 'license: "CC-BY-NC-SA-4.0"' in cff,
          "licence dans le plugin et la citation")
    print("Métadonnées et configurations Claude, VS Code et Codex conformes (test statique).")


if __name__ == "__main__":
    main()
