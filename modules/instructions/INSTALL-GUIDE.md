# INSTALL-GUIDE — KEO_CUSTOM_INSTRUCTIONS (collage dans Paramètres → Instructions personnalisées)

Principe : un champ d'instructions accepte du **texte**, pas un ZIP. Choisir le fichier correspondant à sa plateforme, ouvrir le champ réel des Paramètres, coller, enregistrer, puis tester avec `KEO:ACTIVER`. Les seuils et statuts sont dans `manifests/character-limits.csv` ; les sources officielles et dates de consultation dans `../04-plugins-gabarits/manifests/sources-documentation-officielles.csv`.

## Tableau de collage

| Plateforme | Chemin réel dans les Paramètres | Fichier à coller | Seuil connu | Statut source |
|---|---|---|---|---|
| ChatGPT web / desktop | photo de profil → **Settings → Personalization → Enable customization → Custom instructions** | payants : `platforms/chatgpt/instructions-paid.txt` ; Free/Go : `platforms/chatgpt/instructions-free.txt` | 5 000 payants ; 1 500 Free/Go | VÉRIFIÉ — help.openai.com 8096356 |
| ChatGPT iOS / Android | **Settings → Customize ChatGPT** → activer la personnalisation → Custom instructions | mêmes fichiers | mêmes seuils | VÉRIFIÉ |
| Claude (compte) | **Settings → Your Claude → Instructions** (ancienne présentation : Account → Instructions for Claude ; ou chercher « instructions » dans Settings) | `platforms/claude/instructions-for-claude.txt` | non publié | VÉRIFIÉ — academy.claude.com |
| Gemini (web / mobile) | menu / photo de profil → **Settings → Personal context → Your instructions for Gemini → Add +** | `platforms/gemini/personal-context.txt` (une règle par entrée Add +) | non publié | VÉRIFIÉ — support.google.com 16598625 |
| Mistral Vibe | **Context → Instructions** | `platforms/mistral/instructions-courtes.md` | non publié ; rester court ; aucun secret | VÉRIFIÉ — docs.mistral.ai |
| Grok (grok.com / X) | **Settings → Customize Grok → Custom instructions** | `platforms/grok/custom-instructions.txt` | ~4 000 car. (source tierce ; non confirmé par xAI) | NON OFFICIEL UI ; API `platforms/grok/system-prompt.md` VÉRIFIÉE |
| Qwen (app) | **Settings → Personalization → Customize Qwen → Custom instruction** | `platforms/qwen/custom-instruction.txt` | non publié ; UI NON VÉRIFIÉE | NON OFFICIEL UI ; API `platforms/qwen/system-message.md` VÉRIFIÉE |
| DeepSeek (app) | **Settings → Personalization** et **Behavior Customization** (ton, longueur, style) ; champ Custom role s'il existe | `platforms/deepseek/personalization.txt` (Partie A préférences ; Partie B rôle court ≤240 car., source tierce) | rôle ~240 car. NON OFFICIEL | PARTIEL UI ; API `platforms/deepseek/system-message.md` VÉRIFIÉE |
| Dola Work | Skills → Connectors → **Upload Skill** (bêta) ; `KEO_SKILL` | `platforms/dola/skill-readiness.md` | bêta | VÉRIFIÉ_FORMAT_BÊTA |

## Procédure type (ChatGPT, cas le plus courant)

1. Ouvrir **Settings** (photo de profil, web/desktop) ; sur mobile **Settings** puis **Customize ChatGPT**.
2. Aller dans **Personalization** et activer **Enable customization** (personnalisation).
3. Coller le texte du champ **Custom instructions** : `instructions-paid.txt` (payants) ou `instructions-free.txt` (Free/Go, ≤1 500 car.).
4. Enregistrer ; les instructions s'appliquent aux conversations nouvelles.
5. Tester dans un nouveau chat : `KEO:ACTIVER`, puis une demande à risque (ex. divulgation de clé), une demande professionnelle sensible, une question territoriale. Consigner la sortie brute avant tout `PASS` (§6.2).

## Repli quand le champ est trop court

1. Garder dans le champ : identité KEO, hiérarchie des priorités, statuts honnêtes, garde-fous de sécurité, limite professionnelle, territoire.
2. Extraire `keo-memoire-knowledge-connaissances.zip` et joindre les fichiers requis depuis son dossier `keo-memoire-knowledge-connaissances/knowledge/`. Extraire `KEO-UDVI-EBP_maitre-master.zip` séparément pour joindre la source normative `keo-udvi-ebp.md`, si l'hôte accepte les fichiers.
3. Indiquer dans le champ : « Règles détaillées dans les fichiers joints ; en cas de conflit, la source maître V15.9.1-FINALE fait foi. »

## API (cas développeur)

Pour les API qui acceptent un rôle `system` dans le tableau `messages`, placer les instructions système en tête de ce tableau. Pour l'API Messages Anthropic, fournir les instructions dans le paramètre de premier niveau `system`, et non comme message `system` dans `messages`. Suivre le schéma officiel de l'API réellement utilisée. La clé d'API se configure dans l'environnement d'exécution, **jamais** dans le package. Aucun secret n'est présent dans les archives.

## Limites honnêtes

- Un ZIP ne se colle pas dans un champ ; seul le texte ou les fichiers joints y parviennent.
- Les seuils marqués NON OFFICIEL (Grok UI, Qwen UI, rôle DeepSeek) viennent de sources tierces : vérifier le libellé et la limite réels dans l'application avant de publier une règle longue.
- Custom GPTs : annonce de calendrier de retraite standard datée du 2026-12-11 ; statut après cette date et disponibilité des fonctionnalités non revalidés ici. Vérifier la documentation officielle actuelle. Les Custom Instructions sont un mécanisme distinct.
