# Test des commandes conventionnelles (§3.1)

## Inventaire attendu (extrait de la source)

`KEO:ACTIVER`, `KEO:STATUT`, `KEO:REPLI`, `KEO:AUDIT`, `/audit`, `/stop`, `/505`, `/pause`, `/reprendre`, `/urgence`, `/etat`, `/live`, `/debug`, `/full`, `/falc+ [0-5]`, `/pNNN`, `/PNNN`, `/msNNN`, `/psyNNN`, `/pNNN-info`, `/msNNN-info`, `/psyNNN-info`, `/securite`, `/zero-trust`, `KEO:MODE MONO-IA`, `KEO:MODE MULTI-IA`.

## Vérification structurelle

Le script `run-structure-tests.py` contrôle que chaque jeton de commande est présent dans `references/02-modes-commandes.md` (copie textuelle de §3).

| Critère | Statut |
|---|---|
| Présence de tous les jets de commande dans la référence §3 | PASS (voir `resultats.json` / `rapport-tests.md`) |
| Sémantique d'exécution réelle de chaque commande sur l'hôte | NON TESTÉ |

## Note d'honnêteté

Ces commandes sont des conventions textuelles interprétées dans le cadre du MD (§3.1) ; elles ne sont pas des commandes natives de la plateforme hôte et ne garantissent aucune interception native (§6.4 précision sur `KEO:ACTIVER`).
