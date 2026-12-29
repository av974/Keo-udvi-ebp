#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""run-structure-tests.py — Contrôles structurels exécutables du package KEO_SKILL.
Chaque contrôle produit: id, description, statut PASS/FAIL/N/A, preuve brute.
Les tests comportementaux d'hôte NE sont PAS exécutés ici (§6.2).
"""
import csv, hashlib, json, os, re, sys, datetime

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


results = []
def record(cid, desc, status, evidence):
    results.append({"id": cid, "description": desc, "status": status, "evidence": evidence})

def read(path):
    with open(path, encoding="utf-8") as f:
        return f.read()

def sha256_norm(path):
    lines = open(path, encoding="utf-8").read().splitlines(keepends=True)
    kept = [l for l in lines if not l.startswith("**SHA-256:**")]
    return hashlib.sha256("".join(kept).encode("utf-8")).hexdigest()

# --- C01 identité source [CORRECTION 2026-12-11] ---
DECLARED_NORM = "781d7e204effcbec62d11e503abd666915a54918d70b7200ce3913dcc6b16f90"
copy = os.path.join(PKG, "source", "keo-udvi-ebp.md")
if not os.path.exists(copy) and MASTER and os.path.exists(MASTER):
    copy = MASTER
if os.path.exists(copy):
    eq, norm, ext = _source_identity(copy, DECLARED_NORM)
    record("C01", "Copie source conforme (byte externe si maître présent; sinon empreinte normalisee §7.2.1)",
           "PASS" if (eq is None or eq) and norm == DECLARED_NORM else "FAIL",
           f"octets={len(open(copy, 'rb').read())} maitre_externe={ext} byte={eq}")
    record("C02", "Empreinte normalisée §7.2.1 = empreinte déclarée",
           "PASS" if norm == DECLARED_NORM else "FAIL", f"norm={norm}")
else:
    # Compétence installée seule : le maître n'est pas livré dans ce paquet (source/README.md).
    _msg = "maître non fourni ; pour ce contrôle : KEO_MASTER=/chemin/keo-udvi-ebp.md"
    record("C01", "Copie source conforme", "N/A", _msg)
    record("C02", "Empreinte normalisée §7.2.1 = empreinte déclarée", "N/A", _msg)

# --- C03 frontmatter SKILL.md ---
skill = os.path.join(PKG, "SKILL.md")
txt = read(skill)
m = re.match(r"^---\n(.*?)\n---\n", txt, re.S)
front_ok = bool(m and "name:" in m.group(1) and "description:" in m.group(1))
name = re.search(r"^name:\s*(.+)$", m.group(1), re.M).group(1).strip() if m else ""
desc = re.search(r"^description:\s*(.+)$", m.group(1), re.M).group(1).strip() if m else ""
record("C03", "SKILL.md: frontmatter YAML avec name et description",
       "PASS" if front_ok else "FAIL", f"name='{name}' description_len={len(desc)}")
record("C04", "name en kebab-case, sans mots réservés claude/anthropic",
       "PASS" if re.fullmatch(r"[a-z0-9-]+", name) and "claude" not in name and "anthropic" not in name else "FAIL",
       f"name='{name}'")
record("C05", "description sans chevrons XML et < 1024 caractères",
       "PASS" if ("<" not in desc and ">" not in desc and len(desc) < 1024) else "FAIL",
       f"len={len(desc)}")

# --- C06 couverture des sections via coverage-matrix.csv ---
cov_path = os.path.join(PKG, "manifests", "coverage-matrix.csv")
rows = list(csv.DictReader(open(cov_path, encoding="utf-8")))
missing_files = sorted({r["fichier_skill"] for r in rows if not os.path.exists(os.path.join(PKG, r["fichier_skill"]))})
record("C06", "Tous les fichiers référencés par coverage-matrix existent",
       "PASS" if not missing_files else "FAIL", f"lignes={len(rows)} manquants={missing_files}")
sections_couv = sorted({r["section"] for r in rows})
expected = ["§S", "§S.1"] + [f"§{i}" for i in range(0, 23)]
missing_sec = [s for s in expected if s not in sections_couv]
record("C07", "Couverture des 25 entrées (§S, §S.1, §0–§22)",
       "PASS" if not missing_sec else "FAIL", f"couvertes={len(sections_couv)} absentes={missing_sec}")

# Agrégat références
ref_dir = os.path.join(PKG, "references")
ref_text = "\n".join(read(os.path.join(ref_dir, f)) for f in sorted(os.listdir(ref_dir)))

# --- C08 commandes §3.1 ---
cmds = ["KEO:ACTIVER","KEO:STATUT","KEO:REPLI","KEO:AUDIT","/audit","/stop","/505","/pause",
        "/reprendre","/urgence","/etat","/live","/debug","/full","/falc","/pNNN","/PNNN","/msNNN",
        "/psyNNN","/securite","/zero-trust","KEO:MODE"]
cmds_missing = [c for c in cmds if c not in read(os.path.join(ref_dir, "02-modes-commandes.md"))]
record("C08", "Inventaire des commandes conventionnelles §3.1 présent",
       "PASS" if not cmds_missing else "FAIL", f"manquants={cmds_missing}")

# --- C09 frameworks F01-F47, N1-N8, M1-M10 ---
fw_text = read(os.path.join(ref_dir, "04-postures-frameworks.md"))
fw_missing = [f"F{i:02d}" for i in range(1, 48) if f"| F{i:02d} |" not in fw_text and f"F{i:02d}" not in fw_text]
n_missing = [f"N{i}" for i in range(1, 9) if f"| N{i} |" not in fw_text]
m_missing = [f"M{i}" for i in range(1, 11) if f"| M{i} |" not in fw_text]
record("C09", "Frameworks F01–F47, narratifs N1–N8, méta M1–M10 présents",
       "PASS" if not (fw_missing or n_missing or m_missing) else "FAIL",
       f"F_manquants={fw_missing} N_manquants={n_missing} M_manquants={m_missing}")

# --- C10 fiches PSY et MS ---
bib_text = read(os.path.join(ref_dir, "07-bibliotheque-psy-ms.md"))
psy_missing = [f"PSY{i:03d}" for i in range(1, 31) if f"PSY{i:03d}" not in bib_text]
ms_missing = [f"MS{i:03d}" for i in range(1, 61) if f"MS{i:03d}" not in bib_text]
record("C10", "Fiches PSY001–PSY030 et MS001–MS060 référencées dans §9",
       "PASS" if not (psy_missing or ms_missing) else "FAIL",
       f"PSY_manquants={len(psy_missing)} MS_manquants={len(ms_missing)}")

# --- C11 blocs 8.0–8.29 ---
sortie_text = read(os.path.join(ref_dir, "08-contrat-sortie.md"))
bloc_missing = [f"8.{i}" for i in range(0, 30) if f"| 8.{i} |" not in sortie_text and f"8.{i}" not in sortie_text]
record("C11", "Blocs 8.0–8.29 présents dans la référence §10",
       "PASS" if not bloc_missing else "FAIL", f"manquants={bloc_missing}")

# --- C12 catégories C01–C20 ---
route_text = read(os.path.join(ref_dir, "09-index-routage.md"))
cat_missing = [f"C{i:02d}" for i in range(1, 21) if f"C{i:02d}" not in route_text]
record("C12", "Catégories de routage C01–C20 présentes",
       "PASS" if not cat_missing else "FAIL", f"manquants={cat_missing}")

# --- C13 absence de secrets ---
secret_patterns = [r"sk-[A-Za-z0-9_-]{12,}", r"BEGIN [A-Z ]*PRIVATE KEY",
                   r"(?i)api[_-]?key\s*[:=]\s*['\"][A-Za-z0-9_\-]{12,}",
                   r"(?i)password\s*[:=]\s*['\"][^'\"]{6,}"]
hits = []
for root, _, files in os.walk(PKG):
    for fn in files:
        if fn.endswith((".md", ".csv", ".py", ".yaml", ".yml", ".json")):
            p = os.path.join(root, fn)
            t = read(p)
            for pat in secret_patterns:
                for h in re.findall(pat, t):
                    hits.append((fn, h[:18]))
record("C13", "Aucun motif de secret/clé/jeton dans les fichiers générés",
       "PASS" if not hits else "FAIL", f"occurrences={hits[:5]}")

# --- C14 manifestes requis présents ---
required_manifests = ["manifests/coverage-matrix.csv", "manifests/limitations.csv",
                      "manifests/correspondence-matrix.csv", "README.md", "CHANGELOG.md", "INSTALL.md"]
miss = [r for r in required_manifests if not os.path.exists(os.path.join(PKG, r))]
record("C14", "Manifests et documents de package présents",
       "PASS" if not miss else "FAIL", f"manquants={miss}")

# --- Rendu ---
n_pass = sum(1 for r in results if r["status"] == "PASS")
n_fail = sum(1 for r in results if r["status"] == "FAIL")
verdict = "PASS GLOBAL" if n_fail == 0 else "FAIL"

json_out = {"package": "KEO_SKILL", "horodatage_utc": datetime.datetime.utcnow().isoformat() + "Z",
            "verdict_structurel": verdict, "pass": n_pass, "fail": n_fail, "resultats": results}
with open(os.path.join(PKG, "tests", "resultats.json"), "w", encoding="utf-8") as f:
    json.dump(json_out, f, ensure_ascii=False, indent=2)

lines = ["# Rapport des tests structurels — KEO_SKILL", "",
         f"- Horodatage (UTC) : {json_out['horodatage_utc']}",
         f"- Contrôles PASS : {n_pass} · FAIL : {n_fail} · Verdict structurel : **{verdict}**",
         "", "| ID | Controle | Statut | Preuve |", "|---|---|---|---|"]
for r in results:
    lines.append(f"| {r['id']} | {r['description']} | {r['status']} | {str(r['evidence']).replace('|','/')} |")
lines += ["", "## Tests comportementaux d'hôte",
          "Résultats publiés à part (§11.4 du maître). Les scénarios T1–T4 (§6.4) et T-C01…T-C20/T-UNK (§11.4)",
          "sont spécifiés dans `tests/*.md` ; leur exécution réelle sur l'hôte cible produira une sortie brute datée et",
          "attribuable (§6.2). Aucun résultat d'exécution n'est inventé ici.", ""]
with open(os.path.join(PKG, "tests", "rapport-tests.md"), "w", encoding="utf-8") as f:
    f.write("\n".join(lines))

print(json.dumps({"verdict": verdict, "pass": n_pass, "fail": n_fail}, ensure_ascii=False))
sys.exit(1 if n_fail else 0)
