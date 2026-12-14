# KEO_CUSTOM_INSTRUCTIONS — textes prêts à coller dans « Instructions personnalisées » (Paramètres de l'IA)

## Objet

Ce package fournit des **textes courts et prêts à coller** dans le champ réel d'instructions personnalisées des Paramètres de l'IA, plus des variantes longues pour fichiers joints ou API. Il ne prétend pas qu'un ZIP s'importe dans un champ : on copie le texte indiqué par plateforme (`INSTALL-GUIDE.md`).

## Fichier principal

- **`INSTRUCTIONS_PAR_DEFAUT.txt`** (3 354 caractères) : texte générique à coller en premier dans un champ « Instructions personnalisées ». Il tient dans les seuils connus : 5 000 caractères ChatGPT payants, ~4 000 caractères Grok UI (source tierce), et sert de base pour Claude, Gemini (entrées), Mistral, Qwen et DeepSeek après adaptation.

## Variantes par plateforme (champ réel)

| Plateforme | Champ réel (Paramètres) | Fichier | Seuil | Statut |
|---|---|---|---|---|
| ChatGPT Free/Go | Settings → Personalization → Custom instructions (mobile : Settings → Customize ChatGPT) | `platforms/chatgpt/instructions-free.txt` (1 079) | 1 500 car. | VÉRIFIÉ (OpenAI) |
| ChatGPT payants | même champ | `platforms/chatgpt/instructions-paid.txt` (2 972) | 5 000 car. | VÉRIFIÉ (OpenAI) |
| Claude | Settings → Your Claude → Instructions | `platforms/claude/instructions-for-claude.txt` (2 689) | non publié | VÉRIFIÉ (Claude Academy) |
| Gemini | Settings → Personal context → Your instructions for Gemini → Add + | `platforms/gemini/personal-context.txt` (2 038, une entrée par règle) | non publié | VÉRIFIÉ (Google Support) |
| Mistral | Context → Instructions | `platforms/mistral/instructions-courtes.md` (1 292) | non publié ; concis ; secrets interdits | VÉRIFIÉ (Mistral) |
| Grok | Settings → Customize Grok → Custom instructions | `platforms/grok/custom-instructions.txt` (2 046) | ~4 000 car. (source tierce) | NON OFFICIEL (UI) |
| Qwen | Settings → Personalization → Customize Qwen → Custom instruction | `platforms/qwen/custom-instruction.txt` (1 879) | non publié ; UI NON VÉRIFIÉE | NON OFFICIEL (UI) |
| DeepSeek | Settings → Personalization / Behavior Customization | `platforms/deepseek/personalization.txt` (1 283) | rôle ~240 car. (source tierce) | PARTIEL (UI) |

## Variantes longues et API

- `master/KEO_INSTRUCTIONS_COMPLETE.md` (7 833) : fichier joint / API longue.
- `compact/KEO_INSTRUCTIONS_COMPACT.md` (3 191) et `minimal/KEO_INSTRUCTIONS_MINIMAL.md` (1 798) : champs larges ou contraints.
- `platforms/<plateforme>/` : fichiers `system-message` / `system-prompt` pour l'**API** (champ `system`), marqués `API_VÉRIFIÉE` quand la documentation officielle existe.
- `knowledge/*.md` : règles externalisées quand le champ est trop court (à joindre comme fichiers de connaissance).

## Fidélité et contrôles

- `source/keo-udvi-ebp.md` : copie de la source normative V15.9.0-FINALE (188 765 octets, 1 961 lignes ; brut `859b4e1110a772dba8bbac5143b9f026b3bb18c0c3f782a3e56727a97227e162` ; empreinte normalisée §7.2.1 `250e3e10c945d9c9746d29c6327b8c3d42859094745657e9cf4c69b040119a36`, contrôlée par `tests/length-check.py`).
- `manifests/coverage-matrix.csv` : les 25 entrées (§S, §S.1, §0–§22) sont couvertes ; aucune règle normative supprimée.
- `tests/length-check.py` : identité source, mesures réelles, seuils officiels 1 500 / 5 000, présence des garde-fous, absence de secret. Verdict au build : **PASS GLOBAL** (`tests/rapport-tests.md`).
- Les tests comportementaux sur chaque hôte restent `NON TESTÉ` hors environnement hôte (§6.2) : à vérifier par `KEO:ACTIVER` après collage.
