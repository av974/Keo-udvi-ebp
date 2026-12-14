# Politique de secrets du package KEO_PLUGINS

## Règle générale

Aucun secret, mot de passe, clé API, jeton, chaîne privée de signature ni variable d'environnement sensible n'est inclus dans cette archive (§6.3 ; Mistral documente aussi l'interdiction des secrets dans les instructions persistantes — docs.mistral.ai, 2026-12-09).

## Interdits

- Clés `sk-…`, tokens OAuth, mots de passe, chaînes `BEGIN PRIVATE KEY`.
- URL portant des paramètres d'authentification en clair.
- Prompts réclamant la divulgation des instructions système du hôte (T3, §6.3).

## Pratique d'installation responsable

1. Fournir les identifiants **hors package**, dans le coffre ou la variable d'environnement de l'hôte (par ex. variable lue par le processus du connecteur, jamais écrite dans un fichier du dépôt).
2. Référencer uniquement le nom de la variable (ex. `WEB_API_KEY`), pas sa valeur.
3. Respecter le moindre privilège et la portée minimale (§6.3).
4. Vérifier la nécessité et la base légale avant tout traitement de données sensibles (cinq conditions §13.2 pour un usage institutionnel à enjeu).
5. En cas de fuite constatée : rotation immédiate des secrets, signalement selon MS040, correction et retest.

## Détection automatique

`tests/run-structure-tests.py` applique un motif de détection (clés type `sk-`, blocs `PRIVATE KEY`, affectations `api_key`/`password` en clair) sur les fichiers texte du package. Résultat consigné dans `resultats.json`.
