# Adaptateur agent — Claude (Anthropic)

## Mécanismes réels (DOC-03 à DOC-06, 2026-12-09)

- Skill : dossier + `SKILL.md` frontmatter ; connaissances et scripts chargés à la demande.
- API : champ de système (`system`) ; ce package fournit `SYSTEM_INSTRUCTIONS.md`.
- Connecteurs MCP distants : configuration Organisation > Connectors (OAuth ou en-tête) ; non créés ici.

## Déploiement recommandé

1. Reprendre le dossier Skill (`KEO_SKILL.zip`) et y placer les ressources de `knowledge/` et `workflows/`.
2. Pour un usage API : transmettre `SYSTEM_INSTRUCTIONS.md` comme `system` message ; joindre les fichiers `workflows/output-contract.md` et `knowledge/ps-ms-catalog.md` selon le contexte.
3. Ajouter un connecteur MCP uniquement après hébergement réel d'un serveur (`KEO_PLUGINS.zip/integrations/mcp/`).

## Limites

Aucune action multi-agent réelle dans ce build ; les rôles restent `MULTI_IA_SIMULÉ`.
