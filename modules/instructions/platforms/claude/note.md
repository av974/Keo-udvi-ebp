# Claude — note de déploiement

Consultations officielles : 2026-12-09 (D03–D06 du `KEO_PLUGINS/manifests/sources-documentation-officielles.csv`).

## Mécanismes réels

| Mécanisme | Réalité documentée |
|---|---|
| Skill | Dossier avec `SKILL.md` ; frontmatter YAML `name` kebab-case et `description` ; corps Markdown, fichiers de référence et scripts ; chargement progressif |
| API | Champ `system` ; `system-prompt.txt` fourni pour ce cas |
| Connecteur MCP distant | Organization → Connectors → Add → Custom → Web ; OAuth ou en-tête ; géré par Owner en Team/Enterprise |

## Recommandation

1. **Priorité à la Skill** (`keo-skill-competence-skills.zip`) : format natif `SKILL.md` respecté par les Skills Claude.
2. **API** : transmettre `system-prompt.txt` comme message `system` ; joindre les connaissances extraites de `keo-memoire-knowledge-connaissances.zip` si l'appel le permet.
3. **Connecteurs** : seul un serveur réellement hébergé peut être ajouté ; le package Plugins fournit des gabarits, aucune connexion active.

## Limites

- Aucun champ d'instructions personnalisées global documenté pour l'application grand public n'a été trouvé dans les sources officielles consultées : ne pas promettre de persistance hors Skill/API.
- Seuil de `description` : écart 200 vs 1024 caractères entre documents officiels ; le `SKILL.md` fourni reste sous les deux seuils.
