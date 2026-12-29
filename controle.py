"""Contrôle documentaire hors ligne, Python 3.10+."""
from pathlib import Path
from hashlib import sha256

root = Path(__file__).resolve().parent
master = root / "keo-udvi-ebp.md"
expected = "65e67e76a59fe92ed54729ffcf44d0b4c254bfe28fe0f14fc4a9f76e73fc7ee3"
if sha256(master.read_bytes()).hexdigest() != expected:
    raise SystemExit("Empreinte du maître incorrecte")
for line in (root / "documents.sha256").read_text().splitlines():
    digest, name = line.split("  ", 1)
    if sha256((root / name).read_bytes()).hexdigest() != digest:
        raise SystemExit(f"Document modifié : {name}")
if len(list((root / "knowledge").glob("*.md"))) != 12:
    raise SystemExit("Nombre de fiches incorrect")
print("KEO V15.9.2 — maître, compétence, 12 fiches et procédures vérifiés.")
