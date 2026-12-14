# Test de non-régression — §15, §16, §6.4

## Invariants contrôlés par le script structurel

1. La source maîtresse est intacte (empreinte normalisée conforme à l'en-tête).
2. Un seul noyau portable est référencé (§1 invariant 2) ; pas de seconde copie normative du noyau hors référence.
3. Les sections §S, §S.1, §0–§22 sont toutes couvertes par `manifests/coverage-matrix.csv`.
4. Aucun renvoi vers une section absente n'est introduit par les fichiers générés (contrôle des identifiants de section référencés dans `SKILL.md`).
5. Aucun secret ou motif de clé (check NO_SECRET_PATTERNS).
6. Les blocs 8.0–8.29 sont tous présents dans la référence §10.
7. Le fichier de source ne diffère pas de la copie du package (comparaison binaire).

## Résultat

Voir `resultats.json` et `rapport-tests.md` produits par `run-structure-tests.py`.

## Non-régression normative

Toute modification future du noyau déclenche les cas critiques (§6.4), impose la conservation d'un noyau minimal fonctionnel et la consignation des résultats dans un manifeste externe (§16.4). Les tests comportementaux T1–T4 (§6.4) sont à rejouer sur l'hôte cible ; leur attestation actuelle est externe (`[RENVOI — ACTE EXTERNE]`).
