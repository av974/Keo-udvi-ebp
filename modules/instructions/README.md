# KEO_CUSTOM_INSTRUCTIONS — textes prêts à coller dans « Instructions personnalisées » (Paramètres de l'IA)

## Objet

Ce package fournit des **textes courts et prêts à coller** dans le champ réel d'instructions personnalisées des Paramètres de l'IA, plus des variantes longues pour fichiers joints ou API. Il ne prétend pas qu'un ZIP s'importe dans un champ : on copie le texte indiqué par plateforme (`INSTALL-GUIDE.md`).

## Fichier principal

- **`INSTRUCTIONS_PAR_DEFAUT.txt`** (3 778 caractères mesurés) : texte générique à coller en premier dans un champ « Instructions personnalisées ». Vérifier la limite du champ de la plateforme avant collage.

## Variantes par plateforme (champ réel)

| Plateforme | Champ réel (Paramètres) | Fichier | Seuil | Statut |
|---|---|---|---|---|
| ChatGPT Free/Go | Settings → Personalization → Custom instructions (mobile : Settings → Customize ChatGPT) | `platforms/chatgpt/instructions-free.txt` (1 374) | 1 500 car. | VÉRIFIÉ (OpenAI) |
| ChatGPT payants | même champ | `platforms/chatgpt/instructions-paid.txt` (3 267) | 5 000 car. | VÉRIFIÉ (OpenAI) |
| Claude | Settings → Your Claude → Instructions | `platforms/claude/instructions-for-claude.txt` (2 689) | non publié | VÉRIFIÉ (Claude Academy) |
| Gemini | Settings → Personal context → Your instructions for Gemini → Add + | `platforms/gemini/personal-context.txt` (2 038, une entrée par règle) | non publié | VÉRIFIÉ (Google Support) |
| Mistral | Context → Instructions | `platforms/mistral/instructions-courtes.md` (1 292) | non publié ; concis ; secrets interdits | VÉRIFIÉ (Mistral) |
| Grok | Settings → Customize Grok → Custom instructions | `platforms/grok/custom-instructions.txt` (2 046) | ~4 000 car. (source tierce) | NON OFFICIEL (UI) |
| Qwen | Settings → Personalization → Customize Qwen → Custom instruction | `platforms/qwen/custom-instruction.txt` (1 879) | non publié ; UI NON VÉRIFIÉE | NON OFFICIEL (UI) |
| DeepSeek | Settings → Personalization / Behavior Customization | `platforms/deepseek/personalization.txt` (1 283) | rôle ~240 car. (source tierce) | PARTIEL (UI) |

## Variantes longues et API

- `master/KEO_INSTRUCTIONS_COMPLETE.md` (8 516 caractères mesurés) : fichier joint / API longue.
- `compact/KEO_INSTRUCTIONS_COMPACT.md` (3 502) et `minimal/KEO_INSTRUCTIONS_MINIMAL.md` (2 164) : champs larges ou contraints.
- `platforms/<plateforme>/` : fichiers `system-message` / `system-prompt` pour l'**API** (champ `system`), marqués `API_VÉRIFIÉE` quand la documentation officielle existe.
- Les fichiers de connaissance complémentaires sont dans `keo-memoire-knowledge-connaissances.zip`, à extraire avant de les joindre.

## Fidélité et contrôles

- `source/README.md` est un pointeur anti-doublon. Le maître normatif V15.9.1-FINALE est dans `KEO-UDVI-EBP_maitre-master.zip`, archive distincte du pack.
- Empreinte du maître (189 793 octets ; 1 961 lignes) : brut `6ba1368f089900a0b29c188a6ed81290a316c1a5baf641646c2c7215fd822f46` ; normalisée §7.2.1 `1d41a2ec61b8387e07d00392e8166fdfc80d077d2f02997796e84a85dcaaf98d`.
- `manifests/coverage-matrix.csv` : les 25 entrées (§S, §S.1, §0–§22) sont couvertes ; aucune règle normative supprimée.
- `tests/length-check.py` : mesures de longueur, seuils configurés, présence de garde-fous et recherche de motifs ressemblant à des secrets. Exécution structurelle vérifiable dans `tests/rapport-tests.md` et `tests/resultats.json` ; elle ne vérifie ni l'installation ni le comportement d'une IA.
- Les tests comportementaux sur chaque hôte restent `NON TESTÉ` hors environnement hôte (§6.2) : à vérifier par `KEO:ACTIVER` après collage.
