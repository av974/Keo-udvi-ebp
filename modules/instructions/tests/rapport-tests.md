# Rapport des tests — KEO_CUSTOM_INSTRUCTIONS

- Horodatage (UTC) : 2026-12-14T13:18:56.201734+00:00
- PASS : 6 · FAIL : 0 · Verdict : **PASS GLOBAL**

| ID | Contrôle | Statut | Preuve |
|---|---|---|---|
| B01 | Source copie conforme (byte externe si présent; sinon empreinte normalisée §7.2.1) | PASS | maitre_externe=False byte=None norm=250e3e10c945d9c9… |
| B02 | Longueurs mesurées et seuils officiels respectés (1500 / 5000) | PASS | depassements=[] |
| B03 | Chaque fichier plateforme porte identité KEO, mode honnête et limite professionnelle | PASS | manques={} |
| B04 | Aucun secret/clé détecté | PASS | [] |
| B05 | coverage-matrix.csv couvre les 25 entrées (§S, §S.1, §0–§22) | PASS | lignes=25 |
| B06 | Fichiers de connaissance complémentaires présents | PASS | manquants=[] |

## Mesures de longueur
| Fichier | Caractères | Limite | Adéquation |
|---|---|---|---|
| platforms/chatgpt/instructions-free.txt | 1374 | 1500 | OUI |
| platforms/chatgpt/instructions-paid.txt | 3267 | 5000 | OUI |
| platforms/mistral/instructions-courtes.md | 1587 | NON_PUBLIEE | N/A |
| platforms/qwen/system-message.md | 2040 | NON_PUBLIEE | N/A |
| platforms/deepseek/system-message.md | 1891 | NON_PUBLIEE | N/A |
| platforms/grok/system-prompt.md | 1960 | NON_PUBLIEE | N/A |
| platforms/claude/system-prompt.txt | 3213 | NON_PUBLIEE | N/A |
| platforms/gemini/skill-instructions.md | 2343 | NON_PUBLIEE | N/A |
| master/KEO_INSTRUCTIONS_COMPLETE.md | 8435 | NON_PUBLIEE | N/A |
| compact/KEO_INSTRUCTIONS_COMPACT.md | 3478 | NON_PUBLIEE | N/A |
| minimal/KEO_INSTRUCTIONS_MINIMAL.md | 2093 | NON_PUBLIEE | N/A |

Note: l'exécution comportale sur chaque plateforme reste NON TESTÉE hors hôte (§6.2).
