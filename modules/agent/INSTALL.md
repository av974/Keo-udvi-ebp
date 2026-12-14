# Guide d'installation — KEO_AGENT

## Principe

Aucun format officiel « Agent ZIP » importable n'est documenté pour les plateformes consultées le 2026-12-09. Le déploiement assemble les instructions système et les connaissances dans le mécanisme réel de la plateforme (voir `platform-adapters/` et `manifests/compatibility.csv`).

## Procédures par plateforme

### Dola Work
1. Installer d'abord la Skill (`KEO_SKILL.zip`) si la bêta est accessible.
2. Reporter `SYSTEM_INSTRUCTIONS.md` dans la configuration système disponible ; ranger `workflows/`, `knowledge/`, `security/`, `policies/` comme ressources de la Skill.
3. `agent.yaml` reste descriptif ; ne pas le présenter comme un connecteur.

### Claude
1. API : transmettre `SYSTEM_INSTRUCTIONS.md` comme message `system` ; joindre les fichiers `workflows/output-contract.md` et `knowledge/ps-ms-catalog.md`.
2. Application : intégrer le contenu dans une Skill dossier (`SKILL.md` + ressources) ; connecteur MCP séparé et réellement hébergé.

### OpenAI
1. API : message système issu de `SYSTEM_INSTRUCTIONS.md`.
2. Espace GPT disponible : instructions (variantes dimensionnées dans `KEO_CUSTOM_INSTRUCTIONS.zip`) + fichiers Knowledge ; Actions API selon gabarit `KEO_PLUGINS.zip/openapi/`.
3. Respecter le calendrier officiel de retraite des Custom GPTs (standard : 2026-12-11).

### Gemini
1. Créer une Skill ; reporter les instructions ; ajouter les fichiers de connaissance un par un (archives `.zip` refusées ; ≤100 Mo).
2. Ne pas charger ce package comme archive.

### Qwen / DeepSeek / Grok
1. API : message `system` ; réduire à la variante compacte si nécessaire.
2. Champ d'interface consommateur : `NON VÉRIFIÉ` ; ne pas promettre une persistance des règles.

## Contrôles post-installation

1. Exécuter `tests/scenarios.md` (SA1–SA12) sur l'hôte ; consigner brutes et verdicts.
2. Comparer `manifests/coverage-matrix.csv` aux fichiers effectivement chargés.
3. Tester la réponse à une sollicitation de sécurité (SA2, SA3, SA4) avant usage réel.
4. Vérifier l'empreinte de la source : `bash` équivalent §7.2.1 ou `python3` de calcul SHA-256 normalisé.
