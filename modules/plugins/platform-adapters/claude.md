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

- L'adresse du serveur MCP KEO en service, `https://keo-knowledge-bridge.lovable.app/mcp`, à ajouter comme connecteur distant (`integrations/mcp/README.md`).
- Les adresses de l'agent A2A KEO pilote et un gabarit d'Agent Card (`integrations/a2a/`).
- Le package Skill (`keo-skill-competence-skills.zip`) respecte le format `SKILL.md` ; le nom `keo-udvi-ebp` est kebab-case et dépourvu de mots réservés.

## Procédure manuelle

1. Copier le dossier de Skill dans l'emplacement Skills de l'environnement (Claude Code : `~/.claude/skills/keo-udvi-ebp/`).
2. Pour un connecteur : ajouter dans Connectors l'URL du serveur MCP KEO ci-dessus (sans authentification), ou celle de votre propre serveur avec l'authentification appropriée.
3. Tester chaque outil selon §6.6 ; consigner la sortie brute.

## Limites

- Le package ne déploie aucun serveur MCP (§12.4).
- Les connecteurs personnels peuvent être soumis aux permissions du plan ; vérifier la page d'organisation avant de promettre une disponibilité.
