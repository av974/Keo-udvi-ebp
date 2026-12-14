# Sources — MiniMax Code

- Statut honnête : **API_VÉRIFIÉE_UI_NON_VÉRIFIÉE**
- Mécanique réelle : CLI `mcode --system-prompt-file identity.md` / `--append-system-prompt`; API ChatCompletion `role: system`. Aucun champ UI consommateur documenté.
- Seuils publiés : CLI: `--system-prompt-file`; API: messages system; seuil NON_PUBLIÉ
- Recherche web : 2026-12-11 (consultation directe des pages listées ; sources secondaires explicitement marquées).

| Source | Type | URL |
|---|---|---|
| https://agent.minimax.io/docs/llms.txt | officiel | MiniMax Code docs (agent.minimax.io) |
| https://unpkg.com/@minimax-ai/code@0.6.13/README.md | secondaire | README @minimax-ai/code (flags system-prompt-file) |
| https://platform.minimax.io/docs/m-plan/codex.md | officiel | platform.minimax.io — base_instructions (Codex) |
| https://platform.minimaxi.com/document/instructions?key=66718fe6a427f0c8a5701633 | secondaire | MiniMax plateforme — instructions API |

## Règle de statut
- `VÉRIFIÉ` : champ persistant documenté par une source officielle.
- `VÉRIFIÉ_FORMAT` : champ/personnalisation existante (officielle), seuil non publié.
- `API_VÉRIFIÉE_UI_NON_VÉRIFIÉE` : API documentée officiellement ; UI non documentée.
- `PARTIEL` : mécanique officielle sur un volet, incertaine/absente sur l'autre.
- `NON_VÉRIFIÉ` : aucune source officielle trouvée ; repli par conversation.
- `NON_APPLICABLE` : pas de personnalisation persistante de ce type.
