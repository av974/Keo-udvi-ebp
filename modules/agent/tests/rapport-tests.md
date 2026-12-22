# Rapport des tests structurels — KEO_AGENT

- Horodatage (UTC) : 2026-12-22T02:21:54.716510+00:00
- PASS : 10 · FAIL : 0 · Verdict : **PASS GLOBAL**

| ID | Contrôle | Statut | Preuve |
|---|---|---|---|
| A01 | Copie source conforme (byte externe si présent; sinon empreinte normalisée §7.2.1) | PASS | maitre_externe=False byte=None norm=1d41a2ec61b8387e… |
| A02 | agent.yaml: YAML valide et champs requis présents | PASS | manquants=[] default_mode=MONO_IA |
| A03 | SYSTEM_INSTRUCTIONS: couverture des dix sections de gouvernance | PASS | absents=[] |
| A04 | Inventaire des commandes §3.1 présent dans commands/ | PASS | manquants=[] |
| A05 | Frameworks F01–F47, N1–N8, M1–M10 présents | PASS | F=0 N=[] M=[] |
| A06 | Six rôles décrits et étiquetés SIMULÉ par défaut | PASS | manquants=[] simulé=True |
| A07 | Aucun secret/clé détecté dans les fichiers de l'agent | PASS | occurrences=[] |
| A08 | Présence des trois manifestes | PASS | coverage/compatibility/limitations |
| A09 | coverage-matrix.csv: 25 entrées et fichiers existants | PASS | lignes=25 manquants=[] |
| A10 | agent.yaml: default_mode MONO_IA; aucun outil déclaré connecté/running | PASS | mono=True faux_états=[] |

## Scénarios comportementaux
`tests/scenarios.md` (SA1–SA12) : statut **NON TESTÉ** hors hôte (§6.2). Exécuter après installation.
