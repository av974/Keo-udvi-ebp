"""Démarrer Codex avec le serveur documentaire du projet uniquement."""
import json
from pathlib import Path
import subprocess
import sys

root = Path(__file__).resolve().parent
settings = {
    "command": sys.executable,
    "args": [str(root / "keo_service.py"), "--stdio"],
}
if __name__ == "__main__":
    args = ["codex"]
    for key, value in settings.items():
        args.extend(["-c", f"mcp_servers.keo.{key}={json.dumps(value, ensure_ascii=False)}"])
    sys.exit(subprocess.call(args + sys.argv[1:], cwd=root))
