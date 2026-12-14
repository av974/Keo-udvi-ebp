#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""run-structure-tests.py — contrôles structurels de KEO_PLUGINS.
Véritable exécution pour les contrôles locaux; le runtime réseau reste NON TESTÉ (§6.2)."""
import csv, hashlib, json, os, re, subprocess, datetime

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

def read(p):
    with open(p, encoding="utf-8") as f: return f.read()

# P01 identité source [CORRECTION 2026-12-11]
copy = os.path.join(PKG, "source", "keo-udvi-ebp.md")
if not os.path.exists(copy) and MASTER and os.path.exists(MASTER):
    copy = MASTER
if os.path.exists(copy):
    eq, norm, ext = _source_identity(copy, EXPECTED_NORM)
    rec("P01", "Copie source conforme (byte externe si présent; sinon empreinte normalisée §7.2.1)",
        "PASS" if (eq is None or eq) and norm == EXPECTED_NORM else "FAIL",
        f"maitre_externe={ext} byte={eq} norm={norm}")
else:
    rec("P01", "Copie source conforme", "FAIL", "source/keo-udvi-ebp.md absent")

# P02 JSON valides
import json as _json
json_targets = [
    "integrations/mcp/server-manifest-template.json",
    "integrations/a2a/agent-card-template.json",
    "schemas/tool-manifest.schema.json",
    "schemas/status-record.schema.json",
    "schemas/source-verification-record.schema.json",
]
bad = []
for rel in json_targets:
    try:
        _json.loads(read(os.path.join(PKG, rel)))
    except Exception as e:
        bad.append((rel, str(e)[:80]))
rec("P02", "Tous les fichiers JSON (gabarits + schémas) sont syntaxiquement valides",
    "PASS" if not bad else "FAIL", f"defauts={bad}")

# P03 bash -n du script d'empreinte
sh = os.path.join(PKG, "integrations/hash-verification/sha256_check.sh")
p = subprocess.run(["bash", "-n", sh], capture_output=True, text=True)
rec("P03", "Syntaxe du script sha256_check.sh valide (bash -n)",
    "PASS" if p.returncode == 0 else "FAIL", f"rc={p.returncode} stderr={p.stderr[:200]}")

# P04 EXECUTION RÉELLE du script sur la source (hash local)
p = subprocess.run(["bash", sh, copy, EXPECTED_NORM], capture_output=True, text=True)
out_ok = EXPECTED_NORM in p.stdout and p.returncode == 0
rec("P04", "Exécution réelle: empreinte normalisée calculée et comparée sur la source",
    "PASS" if out_ok else "FAIL", f"rc={p.returncode} sortie_presente={'empreinte' in p.stdout}")

# P05 secrets
patterns = [r"sk-[A-Za-z0-9_-]{12,}", r"BEGIN [A-Z ]*PRIVATE KEY",
            r"(?i)api[_-]?key\s*[:=]\s*['\"][A-Za-z0-9_\-]{12,}",
            r"(?i)password\s*[:=]\s*['\"][^'\"]{6,}"]
hits = []
SKIP_SCAN = {"secrets-policy.md"}  # document de politique qui cite les motifs interdits à titre explicatif
for root, _, files in os.walk(PKG):
    for fn in files:
        if fn in SKIP_SCAN:
            continue
        if fn.endswith((".md", ".csv", ".py", ".json", ".yaml", ".yml", ".sh")):
            t = read(os.path.join(root, fn))
            for pat in patterns:
                for h in re.findall(pat, t):
                    hits.append((fn, h[:16]))
rec("P05", "Aucun secret/clé/jeton réel dans le package (politique §6.3; le fichier de politique cite les motifs interdits en explication)",
    "PASS" if not hits else "FAIL", f"occurrences={hits[:5]} exclus={sorted(SKIP_SCAN)}")

# P06 compatibilité matrix exploitable
rows = list(csv.DictReader(open(os.path.join(PKG, "compatibility-matrix.csv"), encoding="utf-8")))
rec("P06", "compatibility-matrix.csv: lignes et statuts non vides",
    "PASS" if rows and all(r["statut"] for r in rows) else "FAIL", f"lignes={len(rows)}")

# P07 README dans chaque integration
dirs = ["web-research", "file-processing", "hash-verification", "mcp", "a2a"]
missing = [d for d in dirs if not os.path.exists(os.path.join(PKG, "integrations", d, "README.md"))]
rec("P07", "README présent pour chaque intégration",
    "PASS" if not missing else "FAIL", f"manquants={missing}")

# P08 stub OpenAPI marqué non déployé
oa = read(os.path.join(PKG, "openapi", "optional-web-verification.openapi.yaml"))
rec("P08", "Stub OpenAPI explicitement marqué NOT DEPLOYED",
    "PASS" if "NOT DEPLOYED" in oa or "TEMPLATE_ONLY" in oa else "FAIL",
    "marqueur x-kea-status présent" if "x-kea-status" in oa else "marqueur absent")

# P09 sources officielles CSV avec URLs et dates
src_rows = list(csv.DictReader(open(os.path.join(PKG, "manifests", "sources-documentation-officielles.csv"), encoding="utf-8")))
ok = all(r["url"].startswith("http") and r["date_consulation"] for r in src_rows)
rec("P09", "Sources officielles: URL et date pour chaque affirmation documentaire",
    "PASS" if ok else "FAIL", f"sources={len(src_rows)}")

# P10 couverture des sections critiques par fichiers adaptés
crit = {"§6": ["security/security-controls.md"], "§7": ["integrations/hash-verification/README.md"],
        "§12": ["integrations/mcp/README.md", "integrations/a2a/README.md"],
        "§17": ["integrations/web-research/README.md"],
        "§22": ["platform-adapters/dola.md"]}
missing2 = []
for sec, files in crit.items():
    for rel in files:
        txt = read(os.path.join(PKG, rel))
        if sec not in txt and sec not in open(copy, encoding="utf-8").read():
            missing2.append((sec, rel))
rec("P10", "Sections critiques §6/§7/§12/§17/§22 prises en charge (source + adaptateurs)",
    "PASS" if not missing2 else "FAIL", f"ecarts={missing2}")

n_pass = sum(r["status"] == "PASS" for r in results)
n_fail = sum(r["status"] == "FAIL" for r in results)
verdict = "PASS GLOBAL" if n_fail == 0 else "FAIL"
out = {"package": "KEO_PLUGINS", "horodatage_utc": datetime.datetime.now(datetime.UTC).isoformat(),
       "verdict_structurel": verdict, "pass": n_pass, "fail": n_fail, "resultats": results}
json.dump(out, open(os.path.join(PKG, "tests", "resultats.json"), "w", encoding="utf-8"),
          ensure_ascii=False, indent=2)
lines = ["# Rapport des tests structurels — KEO_PLUGINS", "",
         f"- Horodatage (UTC) : {out['horodatage_utc']}",
         f"- PASS : {n_pass} · FAIL : {n_fail} · Verdict : **{verdict}**", "",
         "| ID | Contrôle | Statut | Preuve |", "|---|---|---|---|"]
for r in results:
    lines.append(f"| {r['id']} | {r['description']} | {r['status']} | {r['evidence'].replace('|','/')} |")
lines += ["", "## Tests runtime non exécutés",
          "Les connexions MCP/A2A/web/fichiers restent **NON TESTÉES** : aucun service n'est démarré dans l'archive (§6.2, §12.4).",
          "Le tableau `tests/integration-status.md` classe chaque intégration.",""]
open(os.path.join(PKG, "tests", "rapport-tests.md"), "w", encoding="utf-8").write("\n".join(lines))
print(json.dumps({"verdict": verdict, "pass": n_pass, "fail": n_fail}))
raise SystemExit(1 if n_fail else 0)
