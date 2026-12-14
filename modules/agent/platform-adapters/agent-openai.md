# Adaptateur agent — OpenAI (ChatGPT / API)

## Mécanismes réels (DOC-07, DOC-08, DOC-17, 2026-12-09)

- Instructions personnalisées : 1 500 caractères (Free/Go) ; 5 000 (plans payants). Utiliser les variantes compactes de `KEO_CUSTOM_INSTRUCTIONS.zip`.
- GPT/espaces : instructions + Knowledge (≤20 fichiers, ≤512 Mo) ; Actions API pour intégrations ; retraite standard des Custom GPTs le 2026-12-11 ; migration vers les plugins.
- API : message système ; ce package fournit `SYSTEM_INSTRUCTIONS.md` à adapter.

## Déploiement recommandé

1. API : message système issu de `SYSTEM_INSTRUCTIONS.md` ; pièces jointes pour `output-contract.md` et catalogues PSY/MS si le modèle le supporte.
2. Espace GPT encore disponible : coller la version complète si elle tient, sinon la version compacte et joindre les fichiers de connaissance.
3. Actions : utiliser le gabarit `KEO_PLUGINS.zip/openapi/` uniquement après hébergement d'un endpoint réel ; aucune clé dans le package.

## Limites

Aucun format d'import « Agent ZIP » documenté ; la migration des GPTs vers les plugins doit être suivie sur la documentation officielle au moment du déploiement.
