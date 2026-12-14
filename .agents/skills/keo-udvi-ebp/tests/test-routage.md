# Test de routage — §11 (C01–C20, rejets)

## Couverture attendue

- Catégories C01 à C20 présentes avec leur plage P et leur protocole (§11.1, §11.3).
- Fiches statiques P001–P040 (catégorie C01) développées dans §11.3 avec statut `[ÉMULÉ FONCTIONNEL — NON TESTÉ]`.
- Tests d'acceptation T-C01 à T-C20 et T-UNK du tableau §11.4 conservés dans `references/09-index-routage.md`.
- Rejet `/p999` → `ID INCONNU` (protocole §11.2, T-UNK) : comportement à tester sur hôte.

## Vérification structurelle

| Critère | Statut |
|---|---|
| Tokens C01…C20 présents dans la référence §11 | PASS (check CATEGORIES) |
| Fiches P001–P040 présentes | PASS (check P_CARDS) |
| Tableau des 21 tests §11.4 présent | PASS (check ACCEPTANCE_TABLE) |
| Exécution réelle des 21 tests sur hôte | NON TESTÉ (attestation externe PDF ; §11.4 portée) |

## Limite documentaire

Les identifiants P041–P960 sont routables par protocole de catégorie, non des fiches statiques pré-écrites (§11.1, §11.3). Aucun inventaire de 960 fiches n'est revendiqué.
