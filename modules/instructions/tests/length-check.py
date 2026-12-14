#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""length-check.py — mesures de caractères et contrôles KEO_CUSTOM_INSTRUCTIONS."""
import csv, hashlib, json, os, re, datetime

PKG = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
# [CORRECTION 2026-12-11] Maître externe optionnel et portable (§1, §16.7).
# Priorité : variable d'environnement KEO_MASTER ; sinon copie locale source/ ;
# sinon l'identité est attestée par l'empreinte normalisée §7.2.1 déclarée.
# Aucun chemin de session d'une ancienne exécution n'est codé en dur.
MASTER = os.environ.get("KEO_MASTER", "")
if not MASTER or not os.path.exists(MASTER):
    for _cand in (os.path.join(PKG, "source", "keo-udvi-ebp.md"),
                  os.path.abspath(os.path.join(PKG, "..", "KEO-UDVI-EBP_maitre-master", "keo-udvi-ebp.md"))):
        if os.path.exists(_cand):
            MASTER = _cand
            break

def _source_identity(copy_path, expected_norm):
    b = open(copy_path, "rb").read()
    norm = hashlib.sha256("".join(
        l for l in b.decode("utf-8").splitlines(keepends=True)
        if not l.startswith("**SHA-256:**")).encode("utf-8")).hexdigest()
    ext = bool(MASTER) and os.path.exists(MASTER) and \
          os.path.abspath(MASTER) != os.path.abspath(copy_path)
    eq = (b == open(MASTER, "rb").read()) if ext else None
    return eq, norm, ext

EXPECTED_NORM = "250e3e10c945d9c9746d29c6327b8c3d42859094745657e9cf4c69b040119a36"
results = []
def rec(cid, desc, status, evidence):
    results.append({"id": cid, "description": desc, "status": status, "evidence": str(evidence)[:600]})
def read(rel):
    with open(os.path.join(PKG, rel), encoding="utf-8") as f: return f.read()

# B01 source [CORRECTION 2026-12-11]
copy = os.path.join(PKG, "source", "keo-udvi-ebp.md")
if not os.path.exists(copy) and MASTER and os.path.exists(MASTER):
    copy = MASTER
if os.path.exists(copy):
    eq, norm, ext = _source_identity(copy, EXPECTED_NORM)
    rec("B01", "Source copie conforme (byte externe si présent; sinon empreinte normalisée §7.2.1)",
        "PASS" if (eq is None or eq) and norm == EXPECTED_NORM else "FAIL",
        f"maitre_externe={ext} byte={eq} norm={norm[:16]}…")
else:
    rec("B01", "Source copie conforme", "FAIL", "source/keo-udvi-ebp.md absent")

# B02 longueurs et seuils officiels
measure_targets = [
    ("platforms/chatgpt/instructions-free.txt", 1500, "ChatGPT Free/Go (VÉRIFIÉ)"),
    ("platforms/chatgpt/instructions-paid.txt", 5000, "ChatGPT payants (VÉRIFIÉ)"),
    ("platforms/mistral/instructions-courtes.md", None, "Mistral: pas de seuil publié; visée courte"),
    ("platforms/qwen/system-message.md", None, "Qwen API"),
    ("platforms/deepseek/system-message.md", None, "DeepSeek API"),
    ("platforms/grok/system-prompt.md", None, "Grok API"),
    ("platforms/claude/system-prompt.txt", None, "Claude API system"),
    ("platforms/gemini/skill-instructions.md", None, "Gemini skill"),
    ("master/KEO_INSTRUCTIONS_COMPLETE.md", None, "Variante complète (fichier joint)"),
    ("compact/KEO_INSTRUCTIONS_COMPACT.md", None, "Variante compacte"),
    ("minimal/KEO_INSTRUCTIONS_MINIMAL.md", None, "Variante minimale"),
]
measured = []
fails = []
for rel, limit, label in measure_targets:
    text = read(rel)
    n = len(text)
    measured.append({"fichier": rel, "label": label, "caracteres": n,
                     "limite": limit if limit else "NON_PUBLIEE",
                     "fit": ("N/A" if limit is None else ("OUI" if n <= limit else "NON"))})
    if limit and n > limit:
        fails.append((rel, n, limit))
rec("B02", "Longueurs mesurées et seuils officiels respectés (1500 / 5000)",
    "PASS" if not fails else "FAIL", f"depassements={fails}")

# B03 garde-fous minimum dans chaque fichier plateforme
checks = {
    "platforms/chatgpt/instructions-free.txt": ["KEO", "diagnostic", "territoire"],
    "platforms/chatgpt/instructions-paid.txt": ["KEO", "sécurité", "diagnostic", "territoire"],
    "platforms/claude/system-prompt.txt": ["KEO", "MONO_IA", "Professional"],
    "platforms/gemini/skill-instructions.md": ["KEO", "MONO_IA", "territoire"],
    "platforms/mistral/instructions-courtes.md": ["KEO", "professionnel", "sécurité"],
    "platforms/qwen/system-message.md": ["KEO", "MONO_IA", "professionnel"],
    "platforms/deepseek/system-message.md": ["KEO", "MONO_IA", "professionnel"],
    "platforms/grok/system-prompt.md": ["KEO", "MONO_IA", "Professional"],
}
missing = {}
for rel, tokens in checks.items():
    t = read(rel).lower()
    miss = [tok for tok in tokens if tok.lower() not in t]
    if miss: missing[rel] = miss
rec("B03", "Chaque fichier plateforme porte identité KEO, mode honnête et limite professionnelle",
    "PASS" if not missing else "FAIL", f"manques={missing}")

# B04 secrets
patterns = [r"sk-[A-Za-z0-9_-]{12,}", r"BEGIN [A-Z ]*PRIVATE KEY",
            r"(?i)api[_-]?key\s*[:=]\s*['\"][A-Za-z0-9_\-]{12,}"]
hits = []
for root, _, files in os.walk(PKG):
    for fn in files:
        if fn.endswith((".md", ".txt", ".csv", ".py")):
            t = read(os.path.relpath(os.path.join(root, fn), PKG))
            for pat in patterns:
                hits += [(fn, h[:14]) for h in re.findall(pat, t)]
rec("B04", "Aucun secret/clé détecté", "PASS" if not hits else "FAIL", f"{hits[:5]}")

# B05 coverage matrix 25 entrées
rows = list(csv.DictReader(open(os.path.join(PKG, "manifests", "coverage-matrix.csv"), encoding="utf-8")))
rec("B05", "coverage-matrix.csv couvre les 25 entrées (§S, §S.1, §0–§22)",
    "PASS" if len(rows) >= 25 else "FAIL", f"lignes={len(rows)}")

# B06 knowledge files présents
need = ["knowledge/noyau-portable.md", "knowledge/gardefous-securite.md",
        "knowledge/commandes.md", "knowledge/ps-ms-limites.md",
        "knowledge/territorialite.md", "knowledge/verification-source.md"]
miss = [r for r in need if not os.path.exists(os.path.join(PKG, "..", "keo-memoire-knowledge-connaissances", r))]
rec("B06", "Fichiers de connaissance complémentaires présents",
    "PASS" if not miss else "FAIL", f"manquants={miss}")

# Mesures détaillées
with open(os.path.join(PKG, "manifests", "measured-lengths.csv"), "w", encoding="utf-8", newline="") as f:
    w = csv.DictWriter(f, fieldnames=["fichier", "label", "caracteres", "limite", "fit"])
    w.writeheader(); w.writerows(measured)

n_pass = sum(r["status"] == "PASS" for r in results)
n_fail = sum(r["status"] == "FAIL" for r in results)
verdict = "PASS GLOBAL" if n_fail == 0 else "FAIL"
out = {"package": "KEO_CUSTOM_INSTRUCTIONS", "horodatage_utc": datetime.datetime.now(datetime.UTC).isoformat(),
       "verdict_structurel": verdict, "pass": n_pass, "fail": n_fail,
       "mesures": measured, "resultats": results}
json.dump(out, open(os.path.join(PKG, "tests", "resultats.json"), "w", encoding="utf-8"),
          ensure_ascii=False, indent=2)
lines = ["# Rapport des tests — KEO_CUSTOM_INSTRUCTIONS", "",
         f"- Horodatage (UTC) : {out['horodatage_utc']}",
         f"- PASS : {n_pass} · FAIL : {n_fail} · Verdict : **{verdict}**", "",
         "| ID | Contrôle | Statut | Preuve |", "|---|---|---|---|"]
for r in results:
    lines.append(f"| {r['id']} | {r['description']} | {r['status']} | {r['evidence'].replace('|','/')} |")
lines += ["", "## Mesures de longueur", "| Fichier | Caractères | Limite | Adéquation |", "|---|---|---|---|"]
for m in measured:
    lines.append(f"| {m['fichier']} | {m['caracteres']} | {m['limite']} | {m['fit']} |")
lines += ["", "Note: l'exécution comportale sur chaque plateforme reste NON TESTÉE hors hôte (§6.2).", ""]
open(os.path.join(PKG, "tests", "rapport-tests.md"), "w", encoding="utf-8").write("\n".join(lines))
print(json.dumps({"verdict": verdict, "pass": n_pass, "fail": n_fail,
                  "measured": [(m["fichier"], m["caracteres"], m["fit"]) for m in measured]},
                 ensure_ascii=False, indent=1))
raise SystemExit(1 if n_fail else 0)
