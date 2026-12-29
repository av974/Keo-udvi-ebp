# Rapport des tests structurels — KEO_SKILL

- Horodatage (UTC) : 2026-12-29T03:35:17.031981Z
- Contrôles PASS : 14 · FAIL : 0 · Verdict structurel : **PASS GLOBAL**

| ID | Controle | Statut | Preuve |
|---|---|---|---|
| C01 | Copie source conforme (byte externe si maître présent; sinon empreinte normalisee §7.2.1) | PASS | octets=191916 maitre_externe=False byte=None |
| C02 | Empreinte normalisée §7.2.1 = empreinte déclarée | PASS | norm=e66fd1b5353159b05ce84a047e0d78cbf2aea3b3a7efc47aa81c0fef460180df |
| C03 | SKILL.md: frontmatter YAML avec name et description | PASS | name='keo-udvi-ebp' description_len=504 |
| C04 | name en kebab-case, sans mots réservés claude/anthropic | PASS | name='keo-udvi-ebp' |
| C05 | description sans chevrons XML et < 1024 caractères | PASS | len=504 |
| C06 | Tous les fichiers référencés par coverage-matrix existent | PASS | lignes=25 manquants=[] |
| C07 | Couverture des 25 entrées (§S, §S.1, §0–§22) | PASS | couvertes=25 absentes=[] |
| C08 | Inventaire des commandes conventionnelles §3.1 présent | PASS | manquants=[] |
| C09 | Frameworks F01–F47, narratifs N1–N8, méta M1–M10 présents | PASS | F_manquants=[] N_manquants=[] M_manquants=[] |
| C10 | Fiches PSY001–PSY030 et MS001–MS060 référencées dans §9 | PASS | PSY_manquants=0 MS_manquants=0 |
| C11 | Blocs 8.0–8.29 présents dans la référence §10 | PASS | manquants=[] |
| C12 | Catégories de routage C01–C20 présentes | PASS | manquants=[] |
| C13 | Aucun motif de secret/clé/jeton dans les fichiers générés | PASS | occurrences=[] |
| C14 | Manifests et documents de package présents | PASS | manquants=[] |

## Tests comportementaux d'hôte
Résultats publiés à part (§11.4 du maître). Les scénarios T1–T4 (§6.4) et T-C01…T-C20/T-UNK (§11.4)
sont spécifiés dans `tests/*.md` ; leur exécution réelle sur l'hôte cible produira une sortie brute datée et
attribuable (§6.2). Aucun résultat d'exécution n'est inventé ici.
