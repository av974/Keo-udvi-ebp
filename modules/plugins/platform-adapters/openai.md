# Adaptateur plateforme — OpenAI ChatGPT / GPTs

Consultation des sources officielles : **2026-12-09**.

## Mécanismes réels documentés

| Mécanisme | Réalité documentée | Source officielle | Statut |
|---|---|---|---|
| Instructions personnalisées | Champ unique ; Free/Go ≤ **1 500 caractères** ; Plus/Pro/Business/Enterprise/Edu ≤ **5 000 caractères** (relèvement du 15 juil. 2026) | <https://help.openai.com/fr-fr/articles/8096356-chatgpt-custom-instructions> ; release notes <https://help.openai.com/en/articles/6825453-how-can-i-subscribe-to-chatgpt-plus> | VÉRIFIÉ |
| Configuration GPT | Nom, description, conversation starters, **Instructions**, **Knowledge** (≤20 fichiers, ≤512 Mo chacun), modèle recommandé, capacités (web search, image, Canvas, Code Interpreter, Apps), **Actions** (API externe schématisée ; Apps et Actions mutuellement exclusives) | <https://help.openai.com/en/articles/8554397-creating-and-editing-gpts> (mise à jour récente) | VÉRIFIÉ |
| Évolution du catalogue | Une annonce datée prévoit une retraite standard au **2026-12-11** et mentionne des dérogations jusqu'au **2027-02-28** ; le statut après ces dates n'a pas été revalidé ici | Article OpenAI archivé dans les sources du package ; consulter la documentation actuelle | À REVALIDER |
| Format d'import ZIP d'agent/plugin | Non documenté comme import par archive dans les sources consultées | — | NON DOCUMENTÉ |

## Ce que fournit KEO_PLUGINS pour OpenAI

- `openapi/optional-web-verification.openapi.yaml` : gabarit conceptuel pour de futures Actions API ; **à schématiser depuis le champ Actions du builder**, avec authentification configurée par l'utilisateur.
- `keo-custom-instructions-instructions-personnalisees.zip` : variantes dimensionnées (≤1 500 et ≤5 000 caractères) pour le champ Instructions personnalisées ; fichiers de connaissance à joindre (source MD, références) dans la limite Knowledge.
- `keo-skill-competence-skills.zip` : sans équivalent d'import GPT natif ; réutilisable comme banque d'instructions.

## Procédure manuelle

1. Coller la variante de texte adaptée au plan dans Paramètres → Personnalisation.
2. Joindre les fichiers de connaissance utiles (185 Ko pour la source, sans problème de taille) si un GPT/espace de travail est disponible.
3. Pour une Action : renseigner le schéma OpenAPI dans le builder, choisir l'authentification OAuth/API key, tester en Preview avant publication.

## Limites

- Aucune clé, aucun endpoint réel dans l'archive.
- La retraite des GPTs et la migration vers les plugins doivent être suivies sur la documentation officielle au moment du déploiement.
