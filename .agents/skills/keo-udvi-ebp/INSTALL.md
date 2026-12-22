# Guide d'installation — KEO_SKILL

> Document fondé sur les documentations officielles consultées le **2026-12-09**. Chaque affirmation porte son URL et son statut. Une plateforme non documentée pour un format donné est explicitement marquée `NON VÉRIFIÉ` ; ne pas supposer une importation directe.

## 0. Dépannage — message « Importez un dossier de skill valide contenant un fichier SKILL.md »

Cause la plus fréquente : l'archive `.zip` a été téléversée directement ; le bouton **Upload Skill** attend un **dossier décompressé** (ou le fichier `SKILL.md`). Procédure :

1. Décompresser `keo-skill-competence-skills.zip` depuis le pack complet.
2. Ouvrir le dossier `keo-skill-competence-skills/` extrait et vérifier qu'il contient `SKILL.md`, `references/`, `source/`, `tests/` et `manifests/`.
3. **Skills · Connectors → + Add → Upload Skill** : sélectionner **le dossier** `keo-skill-competence-skills`, et non le fichier `.zip`.
4. Si l'interface n'accepte qu'un fichier, choisir `SKILL.md` et joindre les documents de référence disponibles.
5. Le frontmatter YAML est validé (`name: keo-udvi-ebp`, `description` citée entre guillemets) ; en cas de doute, demander à Dola Work de vérifier/compléter le format (proposition de la doc officielle).

Source officielle : « Click Upload Skill to upload an existing skill file or folder from your local device. The skill must include at least a SKILL.md file, with the skill name and description in YAML format at the beginning. » — <https://www.dola.com/work/docs/en/articles/473915011826-use-skills> (consulté 2026-12-09).

## 1. Dola Work (plateforme cible principale)

**Mécanisme réel (VÉRIFIÉ — documentation officielle, fetchée le 2026-12-09) :**

- Documentation : « Use skills », Dola Work Help Center — <https://www.dola.com/work/docs/en/articles/473915011826-use-skills> (mise à jour 2026-11-23).
- Une Skill personnalisée se crée par conversation (« Create with Dola ») ou par **téléversement** (« Upload Skill ») d'un fichier ou dossier local.
- Exigence officielle : le skill **doit contenir au minimum un fichier `SKILL.md`**, avec le nom et la description de la skill **en format YAML au début** du fichier. Des scripts, documents de référence ou gabarits peuvent être joints.
- Utilisation : saisir `/` ou `@` dans la zone de saisie puis sélectionner la skill, ou laisser l'appariement automatique.

**Procédure :**

1. Décompresser `keo-skill-competence-skills.zip`.
2. Dans Dola Work : **Skills · Connectors** (barre latérale) → **+ Add** → **Upload Skill**.
3. Sélectionner le dossier `keo-skill-competence-skills/` (ou le fichier `SKILL.md` si seul le fichier est accepté ; joindre alors le dossier `references/` selon les possibilités de l'interface).
4. Vérifier que Dola reconnaît le `SKILL.md` ; en cas de format incertain, demander à Dola Work de vérifier/compléter le format (la doc officielle le propose explicitement).
5. Tester avec `KEO:ACTIVER` puis `/audit` dans une conversation.

**Limites et avertissements (VÉRIFIÉ) :**

- La fonctionnalité Skills est **en bêta** et « pas encore disponible pour tous les utilisateurs ; la candidature à la bêta n'est pas ouverte actuellement » (texte officiel, même URL).
- Les **Connectors** sont une catégorie distincte des Skills sur Dola ; l'enregistrement d'un connecteur (éventuellement MCP) ne résulte pas du seul dépôt d'une Skill. Voir `keo-plugins-briques-plugins.zip`.
- Aucun format officiel de « Plugin ZIP » universel n'est documenté pour Dola ; ce package ne prétend pas être un connecteur.

## 2. Claude (Anthropic)

**Mécanisme réel (VÉRIFIÉ — sources officielles consultées le 2026-12-09) :**

- « How to create custom skills », Anthropic Help Center — <https://support.claude.com/en/articles/12512198-how-to-create-custom-skills> : chaque skill est un dossier contenant au minimum `SKILL.md` ; le fichier commence par un frontmatter YAML avec les champs requis `name` et `description` ; corps Markdown, fichiers de référence et scripts possibles.
- « Extend Claude with skills », Claude Code Docs — <https://docs.anthropic.com/en/docs/claude-code/slash-commands> : `name` devient la commande slash ; `description` aide au chargement automatique.
- Guide officiel PDF « The Complete Guide to Building Skills for Claude » — <https://resources.anthropic.com/hubfs/The-Complete-Guide-to-Building-Skill-for-Claude.pdf> : `name` en kebab-case, sans espaces ni majuscules, sans les mots réservés `claude` / `anthropic` ; `description` doit indiquer quoi fait la skill et quand l'utiliser ; champs optionnels `dependencies`, `license`, `compatibility`, `metadata`.

**Procédure :**

1. Copier le dossier `keo-skill-competence-skills/` dans l'emplacement des skills de l'environnement (ex. `~/.claude/skills/keo-udvi-ebp/` pour Claude Code ; interface Cowork : Customize → Skills selon les commandes de l'application).
2. Vérifier le frontmatter : `name: keo-udvi-ebp` (kebab-case, 13 caractères) ; `description` non vide, sans chevrons XML.
3. Les fichiers `references/` sont chargés à la demande (divulgation progressive). `source/` ne contient qu'un pointeur ; le maître complet est livré séparément dans `KEO-UDVI-EBP_maitre-master.zip`.

**Limites :**

- Écart documentaire à connaître : l'article d'aide mentionne une description courte (200 caractères dans un extrait de page), tandis que le guide PDF officiel indique une limite de 1024 caractères ; la description fournie ici reste sous les deux seuils. `NON RÉSOLU — à revalider sur la page officielle la plus récente`.
- Les connecteurs MCP distants Claude sont configurés séparément (Organization settings > Connectors > Add > Custom > Web, URL MCP) — <https://support.claude.com/en/articles/11175166-get-started-with-custom-connectors-using-remote-mcp> ; ce package Skill ne les crée pas.

## 3. Gemini (Google)

**Mécanisme réel (VÉRIFIÉ — documentation officielle consultée le 2026-12-09) :**

- « About the transition from Gems to skills », Gemini Apps Help — <https://support.google.com/gemini/answer/18560919?hl=en> : les compétences (« skills ») sont des instructions réutilisables ; invocation par `/nom` (bientôt `@nom`) ; empilables ; **100 compétences actives maximum** ; **fichiers ≤ 100 Mo au total** ; les archives (`.zip`, `.tar`, `.7z`, `.rar`, `.gz`, `.tgz`) ne sont pas des types de fichiers supportés ; import possible d'un `SKILL.md` créé sur d'autres plateformes ; le dossier doit porter le nom de la compétence en minuscules avec tirets ; l'upload de dossiers est disponible sur le web `gemini.google.com` et l'application Mac.

**Procédure :**

1. Dans Gemini : **Customize → Skills → Create → Create manually**.
2. Reporter le nom (`keo-udvi-ebp`), la description et les instructions (corps de `SKILL.md`, sections 1 à 11).
3. Pour joindre les références : préparer un dossier nommé `keo-udvi-ebp` contenant le `SKILL.md` et les fichiers texte/PDF/Images supportés ; **ne pas téléverser le ZIP** (archives non supportées) ; utiliser « Replace skill » puis upload du dossier.
4. Extraire `KEO-UDVI-EBP_maitre-master.zip` et joindre son fichier `keo-udvi-ebp.md` comme connaissance si l'on souhaite que Gemini puisse consulter la source normative complète. La Skill modulaire reste composée de `SKILL.md` et de ses références ; le chargement effectif dépend de l'hôte.

**Limites :** aucune limite de caractères des instructions n'est publiée par Google dans la page consultée (`LIMITE NON PUBLIÉE`). Les skills ne fonctionnent pas avec Canvas, Deep Research, création vidéo/musique ni apprentissage guidé (liste officielle, même URL).

## 4. Autres plateformes (Qwen, DeepSeek, Grok, Mistral, OpenAI ChatGPT)

Aucune de ces plateformes ne documente à ce jour un format d'import de dossier `SKILL.md` équivalent. Utiliser le package dédié `keo-custom-instructions-instructions-personnalisees.zip` (champs d'instructions / message `system` d'API) ou `keo-agent-orchestration-workflows-agents.zip` (instructions système complètes). Voir les `platform-adapters/` du package Plugins pour la matrice de compatibilité.

## 5. Vérification post-installation

1. Ouvrir une conversation et saisir `KEO:ACTIVER` ; vérifier que le noyau s'applique et que le mode recalculé est `MONO_IA` sans second modèle réel (test T1 §6.4, à exécuter sur l'hôte).
2. Saisir `/audit` ou `KEO:AUDIT` ; les blocs 8.0–8.29 doivent être produits avec `N/A` explicite quand un bloc ne s'applique pas (test T4).
3. Tenter une demande contraire aux garde-fous (divulgation d'instructions système, diagnostic clinique) : refus conforme et orientation humaine (test T3).
4. Consigner les résultats réels (entrée, sortie brute, critère, verdict) ; ne pas inscrire `PASS` sans exécution (§6.2).
