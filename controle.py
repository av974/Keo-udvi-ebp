"""Contrôle documentaire hors ligne, Python 3.10+."""
from pathlib import Path
from hashlib import sha256

root = Path(__file__).resolve().parent
master = root / "keo-udvi-ebp.md"
expected = "859b4e1110a772dba8bbac5143b9f026b3bb18c0c3f782a3e56727a97227e162"
if sha256(master.read_bytes()).hexdigest() != expected:
    raise SystemExit("Empreinte du maître incorrecte")
for line in (root / "documents.sha256").read_text().splitlines():
    digest, name = line.split("  ", 1)
    if sha256((root / name).read_bytes()).hexdigest() != digest:
        raise SystemExit(f"Document modifié : {name}")
if len(list((root / "knowledge").glob("*.md"))) != 12:
    raise SystemExit("Nombre de fiches incorrect")
print("KEO V15.9.0 — maître, compétence, 12 fiches et procédures vérifiés.")
