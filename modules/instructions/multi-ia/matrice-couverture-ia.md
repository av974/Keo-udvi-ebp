# Matrice de couverture universelle — 36 IA · KEO-UDVI-EBP V15.9.0-FINALE

> Session : 2026-12-11 (hôte Dola Work, VM Linux). Méthode : reprise des sources
> officielles consignées le 2026-12-09 dans `../02-instructions-personnalisees/manifests/`
> pour les plateformes documentées ; aucune exploration web nouvelle n'est revendiquée
> pour les autres. Statut = mécanique réellement vérifiable, pas popularité.

## Légende des statuts

- **VÉRIFIÉ** : mécanique documenté par source officielle dans les manifests du kit ; fichier fourni.
- **API_VÉRIFIÉE_UI_NON_VÉRIFIÉE** : message `system` documenté en API ; champ interface consommateur non confirmé par source officielle.
- **NON_VÉRIFIÉ** : aucune source officielle consultée dans cette session ; repli honnête fourni, sans promesse de persistance.
- **NON_APPLICABLE** : pas de champ de méthodes persistantes (assistant de conception / moteur de sources) ; usage en contexte uniquement.

Repli commun pour `NON_VÉRIFIÉ` : `master-prompt-universel.md` au premier message
(`KEO:ACTIVER`), puis fichiers `knowledge/` joints si l'interface l'accepte ; voir
`repli-sans-champ.md`.

## Matrice

| N | IA | Mécanique documenté ici | Fichier conseillé | Statut honnête |
|---:|---|---|---|---|
| 1 | MiniMax Code | Aucune source consultée ; possible message système en usage développeur | `master-prompt-universel.md` (repli) | NON_VÉRIFIÉ |
| 2 | Claude (Anthropic) | Settings → Your Claude → Instructions ; API `system` | `../02-.../platforms/claude/instructions-for-claude.txt` ; `system-prompt.txt` | VÉRIFIÉ |
| 3 | Kagi Assistant | Aucune source consultée | `master-prompt-universel.md` (repli) | NON_VÉRIFIÉ |
| 4 | Dola Work | Skill Upload (bêta) ; zone instructions éventuelle | `../01-skill-keo-udvi-ebp/SKILL.md` ; `platforms/dola/skill-readiness.md` | VÉRIFIÉ_FORMAT_BÊTA |
| 5 | Venice AI | Cité dans la campagne externe ; mécanique non documenté ici | `master-prompt-universel.md` (repli) | NON_VÉRIFIÉ |
| 6 | Meta AI | Aucun champ persistant documenté ici | `master-prompt-universel.md` (repli) | NON_VÉRIFIÉ |
| 7 | ChatGPT (OpenAI) | Settings → Personalization → Custom instructions (Free/Go ≤1 500 ; payants ≤5 000 car.) | `../02-.../platforms/chatgpt/instructions-free.txt` / `instructions-paid.txt` | VÉRIFIÉ |
| 8 | Perplexity | Aucun champ custom documenté ici ; API possible en usage développeur | `master-prompt-universel.md` (repli) | NON_VÉRIFIÉ |
| 9 | Manus | Brief de projet ; persistance des instructions non documentée ici | `master-prompt-universel.md` + fichiers joints | NON_VÉRIFIÉ |
| 10 | DeepSeek | API `system` vérifiée ; UI Personalization partielle (sources tierces pour le champ rôle) | `../02-.../platforms/deepseek/system-message.md` ; `personalization.txt` | API_VÉRIFIÉE_UI_NON_VÉRIFIÉE |
| 11 | Saanora | Aucune source consultée ; ne pas inventer de champ | `master-prompt-universel.md` (repli) | NON_VÉRIFIÉ |
| 12 | Grok (xAI) | API `system` vérifiée ; UI Custom instructions = source tierce (~4 000 car. non confirmé xAI) | `../02-.../platforms/grok/system-prompt.md` ; `custom-instructions.txt` | API_VÉRIFIÉE_UI_NON_VÉRIFIÉE |
| 13 | Kimi (Moonshot) | API `system` possible mais non documentée dans cette session | `master-prompt-universel.md` (repli) | NON_VÉRIFIÉ |
| 14 | Gemini (Google) | Settings → Personal context → Your instructions for Gemini (Add +) ; Skill | `../02-.../platforms/gemini/personal-context.txt` ; `skill-instructions.md` | VÉRIFIÉ |
| 15 | Qwen (Alibaba) | API `system` vérifiée ; UI Custom instruction = source tierce | `../02-.../platforms/qwen/system-message.md` ; `custom-instruction.txt` | API_VÉRIFIÉE_UI_NON_VÉRIFIÉE |
| 16 | Lumo | Cité dans la campagne externe ; mécanique non documenté ici | `master-prompt-universel.md` (repli) | NON_VÉRIFIÉ |
| 17 | Mistral Vibe | Context → Instructions (Vibe Work) | `../02-.../platforms/mistral/instructions-courtes.md` | VÉRIFIÉ |
| 18 | Duck AI (DuckDuckGo) | Assistant de recherche ; pas de champ instructions documenté ici | `master-prompt-universel.md` (repli) | NON_VÉRIFIÉ |
| 19 | Merlin | Extension navigateur ; persistance non documentée ici | `master-prompt-universel.md` (repli) | NON_VÉRIFIÉ |
| 20 | Teti | Aucune source consultée | `master-prompt-universel.md` (repli) | NON_VÉRIFIÉ |
| 21 | NotebookLM | Moteur de sources ; pas de prompt système persistant | Fichiers `.md` joints comme sources ; cadre `NON_APPLICABLE` | NON_APPLICABLE |
| 22 | Agnès | Cité dans la campagne externe ; mécanique non documenté ici | `master-prompt-universel.md` (repli) | NON_VÉRIFIÉ |
| 23 | Zapia | Aucune source consultée | `master-prompt-universel.md` (repli) | NON_VÉRIFIÉ |
| 24 | DeepAI | Aucune source consultée | `master-prompt-universel.md` (repli) | NON_VÉRIFIÉ |
| 25 | Luzia | Assistant vocal ; champ texte persistant non documenté | Version courte `minimal/KEO_INSTRUCTIONS_MINIMAL.md` ; `[INDISPONIBLE ICI]` pour l'audit complet | NON_VÉRIFIÉ |
| 26 | Monica | Extension ; réglage persona non vérifié ici | `master-prompt-universel.md` (repli) | NON_VÉRIFIÉ |
| 27 | Lovable | Brief projet ; revue citée en externe, pas de champ KEO vérifié ici | Master prompt + brief de projet | NON_VÉRIFIÉ |
| 28 | Canva | Assistant de conception ; cadre méthodique non adapté | Aucun livrable KEO natif ; contexte éventuel seulement | NON_APPLICABLE |
| 29 | Accio | Aucune source consultée | `master-prompt-universel.md` (repli) | NON_VÉRIFIÉ |
| 30 | Copilot (Microsoft) | GPTs/instructions non vérifiés dans cette session | `master-prompt-universel.md` (repli) | NON_VÉRIFIÉ |
| 31 | Skywork | Aucune source consultée | `master-prompt-universel.md` (repli) | NON_VÉRIFIÉ |
| 32 | Ask Me | Aucune source consultée | `master-prompt-universel.md` (repli) | NON_VÉRIFIÉ |
| 33 | Alice AI | Aucune source consultée | `master-prompt-universel.md` (repli) | NON_VÉRIFIÉ |
| 34 | Notion AI | Pas de prompt système persistant documenté ; page/brief possible | Fichiers joints dans la page ; persistance `NON_VÉRIFIÉ` | NON_VÉRIFIÉ |
| 35 | Clever AI | Aucune source consultée | `master-prompt-universel.md` (repli) | NON_VÉRIFIÉ |
| 36 | Poe | Système par bot possible mais non vérifié ici | Master prompt dans le champ système du bot s'il existe | NON_VÉRIFIÉ |

## Synthèse comptable

- VÉRIFIÉ : 5 (Claude, Dola bêta, ChatGPT, Gemini, Mistral)
- API_VÉRIFIÉE_UI_NON_VÉRIFIÉE : 3 (DeepSeek, Grok, Qwen)
- NON_VÉRIFIÉ : 26
- NON_APPLICABLE : 2 (NotebookLM, Canva)

## Règle d'actualisation

Pour faire passer une ligne de `NON_VÉRIFIÉ` à `VÉRIFIÉ`, il faut : (a) une source
officielle accessible, (b) le chemin réel du champ, (c) la limite publiée quand elle
existe, (d) une exécution locale avec sortie brute. Sinon, la ligne reste `NON_VÉRIFIÉ`.
