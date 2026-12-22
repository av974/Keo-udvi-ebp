# Adaptateur agent — OpenAI (ChatGPT / API)

## Mécanismes réels (DOC-07, DOC-08, DOC-17, 2026-12-09)

- Instructions personnalisées : 1 500 caractères (Free/Go) ; 5 000 (plans payants). Utiliser les variantes compactes de `keo-custom-instructions-instructions-personnalisees.zip`.
- GPT/espaces : instructions + Knowledge ; Actions API pour intégrations. Une annonce de retraite standard des Custom GPTs datée du 2026-12-11 n'a pas été revalidée après cette date ; vérifier la documentation actuelle.
- API : message système ; ce package fournit `SYSTEM_INSTRUCTIONS.md` à adapter.

## Déploiement recommandé

1. API : message système issu de `SYSTEM_INSTRUCTIONS.md` ; pièces jointes pour `output-contract.md` et catalogues PSY/MS si le modèle le supporte.
2. Espace GPT encore disponible : coller la version complète si elle tient, sinon la version compacte et joindre les fichiers de connaissance.
3. Actions : utiliser le gabarit `keo-plugins-briques-plugins.zip/openapi/` uniquement après hébergement d'un endpoint réel ; aucune clé dans le package.

## Limites

Aucun format d'import « Agent ZIP » documenté ; la migration des GPTs vers les plugins doit être suivie sur la documentation officielle au moment du déploiement.
