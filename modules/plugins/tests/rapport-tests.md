# Rapport des tests structurels — KEO_PLUGINS

- Horodatage (UTC) : 2026-12-14T13:59:50.999963+00:00
- PASS : 10 · FAIL : 0 · Verdict : **PASS GLOBAL**

| ID | Contrôle | Statut | Preuve |
|---|---|---|---|
| P01 | Copie source conforme (byte externe si présent; sinon empreinte normalisée §7.2.1) | PASS | maitre_externe=False byte=None norm=250e3e10c945d9c9746d29c6327b8c3d42859094745657e9cf4c69b040119a36 |
| P02 | Tous les fichiers JSON (gabarits + schémas) sont syntaxiquement valides | PASS | defauts=[] |
| P03 | Syntaxe du script sha256_check.sh valide (bash -n) | PASS | rc=0 stderr= |
| P04 | Exécution réelle: empreinte normalisée calculée et comparée sur la source | PASS | rc=0 sortie_presente=True |
| P05 | Aucun secret/clé/jeton réel dans le package (politique §6.3; le fichier de politique cite les motifs interdits en explication) | PASS | occurrences=[] exclus=['secrets-policy.md'] |
| P06 | compatibility-matrix.csv: lignes et statuts non vides | PASS | lignes=20 |
| P07 | README présent pour chaque intégration | PASS | manquants=[] |
| P08 | Stub OpenAPI explicitement marqué NOT DEPLOYED | PASS | marqueur x-kea-status présent |
| P09 | Sources officielles: URL et date pour chaque affirmation documentaire | PASS | sources=17 |
| P10 | Sections critiques §6/§7/§12/§17/§22 prises en charge (source + adaptateurs) | PASS | ecarts=[] |

## Tests runtime non exécutés
Les connexions MCP/A2A/web/fichiers restent **NON TESTÉES** : aucun service n'est démarré dans l'archive (§6.2, §12.4).
Le tableau `tests/integration-status.md` classe chaque intégration.
