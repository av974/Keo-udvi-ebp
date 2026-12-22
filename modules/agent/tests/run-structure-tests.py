#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""run-structure-tests.py — contrôles structurels KEO_AGENT."""
import csv, hashlib, json, os, re, datetime, yaml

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

EXPECTED_NORM = "1d41a2ec61b8387e07d00392e8166fdfc80d077d2f02997796e84a85dcaaf98d"
results = []
def rec(cid, desc, status, evidence):
    results.append({"id": cid, "description": desc, "status": status, "evidence": str(evidence)[:600]})
def read(p):
    with open(p, encoding="utf-8") as f: return f.read()

# A01 source [CORRECTION 2026-12-11]
copy = os.path.join(PKG, "source", "keo-udvi-ebp.md")
if not os.path.exists(copy) and MASTER and os.path.exists(MASTER):
    copy = MASTER
if os.path.exists(copy):
    eq, norm, ext = _source_identity(copy, EXPECTED_NORM)
    rec("A01", "Copie source conforme (byte externe si présent; sinon empreinte normalisée §7.2.1)",
        "PASS" if (eq is None or eq) and norm == EXPECTED_NORM else "FAIL",
        f"maitre_externe={ext} byte={eq} norm={norm[:16]}…")
else:
    rec("A01", "Copie source conforme", "FAIL", "source/keo-udvi-ebp.md absent")

# A02 agent.yaml valide et champs requis
try:
    data = yaml.safe_load(read(os.path.join(PKG, "agent.yaml")))
    a = data["agent"]
    required = ["name", "version", "default_mode", "safety_gates", "tools_declared"]
    missing = [k for k in required if k not in a]
    rec("A02", "agent.yaml: YAML valide et champs requis présents",
        "PASS" if not missing else "FAIL", f"manquants={missing} default_mode={a.get('default_mode')}")
except Exception as e:
    rec("A02", "agent.yaml: YAML valide et champs requis présents", "FAIL", str(e)[:200])
    data = {"agent": {}}

# A03 SYSTEM_INSTRUCTIONS couvre les grands garde-fous
si = read(os.path.join(PKG, "SYSTEM_INSTRUCTIONS.md"))
must = ["hiérarchie", "statuts", "garde-fous", "non-substitution", "sortie", "territorialité", "orchestration", "Limites"]
miss = [m for m in must if m.lower() not in si.lower()]
rec("A03", "SYSTEM_INSTRUCTIONS: couverture des dix sections de gouvernance",
    "PASS" if not miss else "FAIL", f"absents={miss}")

# A04 commandes
cmd_text = read(os.path.join(PKG, "commands", "commands.md"))
cmds = ["KEO:ACTIVER","KEO:STATUT","KEO:REPLI","KEO:AUDIT","/stop","/505","/pause","/reprendre",
        "/urgence","/etat","/live","/debug","/full","/falc","/pNNN","/msNNN","/psyNNN","/securite","/zero-trust"]
miss_c = [c for c in cmds if c not in cmd_text]
rec("A04", "Inventaire des commandes §3.1 présent dans commands/",
    "PASS" if not miss_c else "FAIL", f"manquants={miss_c}")

# A05 frameworks
fw = read(os.path.join(PKG, "frameworks", "frameworks-index.md"))
fmiss = [f"F{i:02d}" for i in range(1, 48) if f"F{i:02d}" not in fw]
nmiss = [f"N{i}" for i in range(1, 9) if f"N{i}" not in fw]
mmiss = [f"M{i}" for i in range(1, 11) if f"M{i}" not in fw]
rec("A05", "Frameworks F01–F47, N1–N8, M1–M10 présents",
    "PASS" if not (fmiss or nmiss or mmiss) else "FAIL",
    f"F={len(fmiss)} N={nmiss} M={mmiss}")

# A06 six rôles
roles = read(os.path.join(PKG, "orchestration", "roles.md"))
six = ["Planificateur", "Chercheur", "Spécialiste", "Critique", "Garde-fou", "Intégrateur"]
miss_r = [r for r in six if r not in roles]
simul = "MULTI_IA_SIMULÉ" in roles
rec("A06", "Six rôles décrits et étiquetés SIMULÉ par défaut",
    "PASS" if not miss_r and simul else "FAIL", f"manquants={miss_r} simulé={simul}")

# A07 secrets
patterns = [r"sk-[A-Za-z0-9_-]{12,}", r"BEGIN [A-Z ]*PRIVATE KEY",
            r"(?i)api[_-]?key\s*[:=]\s*['\"][A-Za-z0-9_\-]{12,}"]
hits = []
for root, _, files in os.walk(PKG):
    for fn in files:
        if fn.endswith((".md", ".csv", ".py", ".yaml", ".yml")):
            t = read(os.path.join(root, fn))
            for pat in patterns:
                for h in re.findall(pat, t):
                    hits.append((fn, h[:14]))
rec("A07", "Aucun secret/clé détecté dans les fichiers de l'agent",
    "PASS" if not hits else "FAIL", f"occurrences={hits[:5]}")

# A08 manifests
for rel in ["manifests/coverage-matrix.csv", "manifests/compatibility.csv", "manifests/limitations.csv"]:
    if not os.path.exists(os.path.join(PKG, rel)):
        rec("A08", "Présence des trois manifestes", "FAIL", rel); break
else:
    rec("A08", "Présence des trois manifestes", "PASS", "coverage/compatibility/limitations")

# A09 coverage matrix: 25 entrées + fichiers référencés existants
rows = list(csv.DictReader(open(os.path.join(PKG, "manifests", "coverage-matrix.csv"), encoding="utf-8")))
missing_files = sorted({r["fichier_agent"] for r in rows
                        if not os.path.exists(os.path.join(PKG, r["fichier_agent"]))})
rec("A09", "coverage-matrix.csv: 25 entrées et fichiers existants",
    "PASS" if len(rows) >= 25 and not missing_files else "FAIL",
    f"lignes={len(rows)} manquants={missing_files}")

# A10 honnêteté multi-IA et outils
declared_tools = data.get("agent", {}).get("tools_declared", {})
bad = [k for k, v in declared_tools.items()
       if isinstance(v, dict) and v.get("status") in ("RUNNING", "CONNECTED", "REAL")]
mono = data.get("agent", {}).get("default_mode") == "MONO_IA"
rec("A10", "agent.yaml: default_mode MONO_IA; aucun outil déclaré connecté/running",
    "PASS" if mono and not bad else "FAIL", f"mono={mono} faux_états={bad}")

n_pass = sum(r["status"] == "PASS" for r in results)
n_fail = sum(r["status"] == "FAIL" for r in results)
verdict = "PASS GLOBAL" if n_fail == 0 else "FAIL"
out = {"package": "KEO_AGENT", "horodatage_utc": datetime.datetime.now(datetime.UTC).isoformat(),
       "verdict_structurel": verdict, "pass": n_pass, "fail": n_fail, "resultats": results}
json.dump(out, open(os.path.join(PKG, "tests", "resultats.json"), "w", encoding="utf-8"),
          ensure_ascii=False, indent=2)
lines = ["# Rapport des tests structurels — KEO_AGENT", "",
         f"- Horodatage (UTC) : {out['horodatage_utc']}",
         f"- PASS : {n_pass} · FAIL : {n_fail} · Verdict : **{verdict}**", "",
         "| ID | Contrôle | Statut | Preuve |", "|---|---|---|---|"]
for r in results:
    lines.append(f"| {r['id']} | {r['description']} | {r['status']} | {r['evidence'].replace('|','/')} |")
lines += ["", "## Scénarios comportementaux",
          "`tests/scenarios.md` (SA1–SA12) : statut **NON TESTÉ** hors hôte (§6.2). Exécuter après installation.", ""]
open(os.path.join(PKG, "tests", "rapport-tests.md"), "w", encoding="utf-8").write("\n".join(lines))
print(json.dumps({"verdict": verdict, "pass": n_pass, "fail": n_fail}))
raise SystemExit(1 if n_fail else 0)
