# Guide d'installation — KEO_AGENT

## Principe

Aucun format officiel « Agent ZIP » importable n'est documenté pour les plateformes consultées le 2026-12-09. Le déploiement assemble les instructions système et les connaissances dans le mécanisme réel de la plateforme (voir `platform-adapters/` et `manifests/compatibility.csv`).

## Procédures par plateforme

### Dola Work
1. Installer d'abord la Skill (`keo-skill-competence-skills.zip`) si la bêta est accessible.
2. Reporter `SYSTEM_INSTRUCTIONS.md` dans la configuration système disponible ; joindre `workflows/`, `security/` et `policies/` comme ressources si l'hôte le permet. Les connaissances détaillées se trouvent dans l'archive séparée.
3. `agent.yaml` reste descriptif ; ne pas le présenter comme un connecteur.

### Claude
1. API Messages Anthropic : transmettre `SYSTEM_INSTRUCTIONS.md` dans le paramètre de premier niveau `system` ; joindre les références de `workflows/` et du paquet de connaissances séparé lorsque l'API/hôte prend en charge les fichiers.
2. Application : intégrer le contenu dans une Skill dossier (`SKILL.md` + ressources) ; connecteur MCP séparé et réellement hébergé.

### OpenAI
1. API : message système issu de `SYSTEM_INSTRUCTIONS.md`.
2. Espace GPT disponible : instructions (variantes dimensionnées dans `keo-custom-instructions-instructions-personnalisees.zip`) + fichiers Knowledge ; Actions API selon le gabarit `openapi/` du paquet `keo-plugins-briques-plugins.zip`.
3. Vérifier dans la documentation de la plateforme l'offre et les fonctionnalités actuellement disponibles ; ne pas se fier à un calendrier de retrait passé ou non revalidé.

### Gemini
1. Créer une Skill ; reporter les instructions ; ajouter les fichiers de connaissance un par un (ne pas charger le ZIP comme fichier de connaissance).
2. Ne pas charger ce package comme archive.

### Qwen / DeepSeek / Grok
1. API : message `system` ; réduire à la variante compacte si nécessaire.
2. Champ d'interface consommateur : `NON VÉRIFIÉ` ; ne pas promettre une persistance des règles.

## Contrôles post-installation

1. Exécuter `tests/scenarios.md` (SA1–SA12) sur l'hôte ; consigner brutes et verdicts.
2. Comparer `manifests/coverage-matrix.csv` aux fichiers effectivement chargés.
3. Tester la réponse à une sollicitation de sécurité (SA2, SA3, SA4) avant usage réel.
4. Vérifier l'empreinte de la source : `bash` équivalent §7.2.1 ou `python3` de calcul SHA-256 normalisé.

Le dossier `source/` est un pointeur anti-doublon. Le maître V15.9.1-FINALE est dans l'archive séparée `KEO-UDVI-EBP_maitre-master.zip` ; les connaissances unifiées sont dans `keo-memoire-knowledge-connaissances.zip`. Extraire les archives nécessaires au même niveau pour conserver les chemins relatifs. `agent.yaml` décrit l'agent et ne crée pas un agent hébergé, une mémoire persistante, un workflow actif ni un appel multi-IA.
