# Adaptateur agent — Claude (Anthropic)

## Mécanismes réels (DOC-03 à DOC-06, 2026-12-09)

- Skill : dossier + `SKILL.md` frontmatter ; connaissances et scripts chargés à la demande.
- API : champ de système (`system`) ; ce package fournit `SYSTEM_INSTRUCTIONS.md`.
- Connecteurs MCP distants : configuration Organisation > Connectors (OAuth ou en-tête) ; non créés ici.

## Déploiement recommandé

1. Reprendre le dossier Skill (`keo-skill-competence-skills.zip`) et y placer les ressources de `workflows/` ; les connaissances complémentaires sont dans `keo-memoire-knowledge-connaissances.zip`.
2. Pour un usage API : transmettre `SYSTEM_INSTRUCTIONS.md` comme `system` message ; joindre `workflows/output-contract.md` et, selon le contexte, `keo-memoire-knowledge-connaissances/knowledge/ps-ms-catalog.md`.
3. Ajouter un connecteur MCP uniquement après hébergement réel d'un serveur (`keo-plugins-briques-plugins.zip/integrations/mcp/`).

## Limites

Aucune action multi-agent réelle dans ce build ; les rôles restent `MULTI_IA_SIMULÉ`.
