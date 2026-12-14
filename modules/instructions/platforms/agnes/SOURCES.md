# Sources — Agnes AI

- Statut honnête : **API_VÉRIFIÉE_UI_NON_VÉRIFIÉE**
- Mécanique réelle : API compatible OpenAI `POST /v1/chat/completions` avec messages system (wiki officiel + miroir GitHub). UI consommateur non documentée.
- Seuils publiés : API: system message; UI: NON_VÉRIFIÉE
- Recherche web : 2026-12-11 (consultation directe des pages listées ; sources secondaires explicitement marquées).

| Source | Type | URL |
|---|---|---|
| https://wiki.agnes-ai.com/zh-Hans/docs/agnes-25-flash | secondaire | Agnes-Ai Docs (officiel) |
| https://github.com/lj1270998580-crypto/Agnes-help-skill/blob/main/agnes-ai-api-documentation.md | secondaire | Miroir GitHub — endpoint et format |

## Règle de statut
- `VÉRIFIÉ` : champ persistant documenté par une source officielle.
- `VÉRIFIÉ_FORMAT` : champ/personnalisation existante (officielle), seuil non publié.
- `API_VÉRIFIÉE_UI_NON_VÉRIFIÉE` : API documentée officiellement ; UI non documentée.
- `PARTIEL` : mécanique officielle sur un volet, incertaine/absente sur l'autre.
- `NON_VÉRIFIÉ` : aucune source officielle trouvée ; repli par conversation.
- `NON_APPLICABLE` : pas de personnalisation persistante de ce type.
