# Adaptateur plateforme — Claude (Anthropic)

Consultation des sources officielles : **2026-12-09**.

## Mécanismes réels documentés

| Mécanisme | Réalité documentée | Source officielle | Statut |
|---|---|---|---|
| Skill | Dossier avec `SKILL.md` ; frontmatter YAML `name` (64 car. max, kebab-case, exclut `claude`/`anthropic`) et `description` ; corps Markdown, références et scripts | <https://support.claude.com/en/articles/12512198-how-to-create-custom-skills> ; <https://docs.anthropic.com/en/docs/claude-code/slash-commands> ; guide PDF <https://resources.anthropic.com/hubfs/The-Complete-Guide-to-Building-Skill-for-Claude.pdf> | VÉRIFIÉ |
| Connecteur MCP distant | Organization settings > Connectors > Add > Custom > Web ; URL MCP distante ; OAuth ou en-tête Bearer/clé ; géré par Owner en Team/Enterprise | <https://support.claude.com/en/articles/11175166-get-started-with-custom-connectors-using-remote-mcp> ; <https://claude.com/docs/connectors/custom/remote-mcp.md> | VÉRIFIÉ |
| Compatibilité exécution | Skill utilisable dans l'app Claude, Claude Code et via l'API (d'après les docs Skills) | Docs Claude Code | VÉRIFIÉ (mécanisme) ; non exécuté dans ce build |
| Seuil description | Écart 200 car. (extrait article d'aide) vs 1024 car. (guide PDF) | Documents officiels | PARTIEL — revalider ; description fournie sous les deux seuils |

## Ce que fournit KEO_PLUGINS pour Claude

- Gabarit `integrations/mcp/server-manifest-template.json` à faire héberger par un vrai serveur MCP, puis à ajouter comme connecteur distant.
- `integrations/a2a/agent-card-template.json` si un déploiement multi-agents est un jour réalisé hors de l'archive.
- Le package Skill (`KEO_SKILL.zip`) respecte le format `SKILL.md` ; le nom `keo-udvi-ebp` est kebab-case et dépourvu de mots réservés.

## Procédure manuelle

1. Copier le dossier de Skill dans l'emplacement Skills de l'environnement (Claude Code : `~/.claude/skills/keo-udvi-ebp/`).
2. Pour un connecteur : héberger un serveur MCP réel (SDK officiel), copier l'URL, l'ajouter dans Connectors avec l'authentification appropriée.
3. Tester chaque outil selon §6.6 ; consigner la sortie brute.

## Limites

- Le package ne déploie aucun serveur MCP (§12.4).
- Les connecteurs personnels peuvent être soumis aux permissions du plan ; vérifier la page d'organisation avant de promettre une disponibilité.
