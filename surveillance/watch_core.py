"""Contrôles hors ligne de V15.9.2-FINALE à lancer à la racine du dépôt."""
import hashlib
import json
import re
from pathlib import Path

RAW = "65e67e76a59fe92ed54729ffcf44d0b4c254bfe28fe0f14fc4a9f76e73fc7ee3"
NORMAL = "781d7e204effcbec62d11e503abd666915a54918d70b7200ce3913dcc6b16f90"
VERSION = "15.9.2"
NAME = "keo-udvi-ebp"
MCP = "https://keo-knowledge-bridge.lovable.app/mcp"


def check(ok, subject):
    if not ok:
        raise SystemExit("Écart KEO : " + subject)


def read(path):
    return Path(path).read_text(encoding="utf-8")


def main():
    raw = Path(NAME + ".md").read_bytes()
    check(len(raw) == 191917 and raw.count(b"\n") == 1997, "taille ou lignes du maître")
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
    check(f"\nname: {NAME}\n" in skill, "nom de la compétence")
    copie = Path(f".agents/skills/{NAME}/source/{NAME}.md").read_bytes()
    check(hashlib.sha256(copie).hexdigest() == RAW, "maître inclus dans la compétence")
    check(plugin["mcpServers"]["keo-knowledge-bridge"] == {"type": "http", "url": MCP},
          "configuration MCP Claude")
    passerelle = plugin["mcpServers"]["keo-a2a"]
    check(passerelle["args"] == ["${CLAUDE_PLUGIN_ROOT}/connexions/keo_a2a_mcp.py"]
          and passerelle["env"] == {"KEO_A2A_CLE": "${KEO_A2A_CLE:-}"}
          and Path("connexions/keo_a2a_mcp.py").is_file(), "passerelle A2A")
    check(len(list(Path("agents").glob("keo-*.md"))) == 6, "six rôles d'orchestration")
    check("hooks/demarrage.txt" in read("hooks/hooks.json") and "aucun numéro" in read("hooks/demarrage.txt"),
          "règle de crise au démarrage")
    ref = json.loads(read("VERSION.json"))
    check((ref["version"], ref["maitre"]["sha256_brut"], ref["maitre"]["sha256_normalise"], ref["version_plugin"])
          == (f"V{VERSION}-FINALE", RAW, NORMAL, VERSION), "VERSION.json")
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
