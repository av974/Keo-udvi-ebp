# Sources — NotebookLM / Gemini Notebook

- Statut honnête : **PARTIEL**
- Mécanique réelle : Réponses limitées aux sources chargées. Panneau Configure Chat → Custom Instructions (jusqu'à ~10 000 caractères selon sources secondaires); aucune page officielle Google consultée pour ce seuil le 2026-12-11.
- Seuils publiés : Custom Instructions (seuil ~10 000 car. secondaire); contrainte source-grounded
- Recherche web : 2026-12-11 (consultation directe des pages listées ; sources secondaires explicitement marquées).

| Source | Type | URL |
|---|---|---|
| https://camnangai.com/en/tools/gemini-notebook-practical-work-guide | secondaire | Guide secondaire — Custom Instructions 10 000 car. |
| https://googleworkspace.tscloud.co.jp/gemini/notebooklm-custom-instructions | secondaire | Guide secondaire — paramétrage |
| https://prompt-architects.com/blog/237-how-to-prompt-notebooklm-source-grounded-only | secondaire | Règle: réponses uniquement depuis les sources |

## Règle de statut
- `VÉRIFIÉ` : champ persistant documenté par une source officielle.
- `VÉRIFIÉ_FORMAT` : champ/personnalisation existante (officielle), seuil non publié.
- `API_VÉRIFIÉE_UI_NON_VÉRIFIÉE` : API documentée officiellement ; UI non documentée.
- `PARTIEL` : mécanique officielle sur un volet, incertaine/absente sur l'autre.
- `NON_VÉRIFIÉ` : aucune source officielle trouvée ; repli par conversation.
- `NON_APPLICABLE` : pas de personnalisation persistante de ce type.
