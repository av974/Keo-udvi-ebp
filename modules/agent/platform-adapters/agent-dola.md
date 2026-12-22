# Adaptateur agent — Dola Work

Sources officielles consultées le 2026-12-09 (voir `KEO_PLUGINS/manifests/sources-documentation-officielles.csv`).

## Mécanisme réel

- **Skill** (format `SKILL.md` YAML) : le socle distribué par `keo-skill-competence-skills.zip` ; bêta, disponibilité selon compte (DOC-01).
- **Agent** : aucun format officiel « Agent ZIP » importable documenté. L'agent se déploie sous forme de `SYSTEM_INSTRUCTIONS.md` associé aux fichiers de connaissance, éventuellement regroupés en Skill.
- **Connecteurs** : catégorie distincte (DOC-02) ; toute intégration externe se configure dans l'interface, jamais déclarée depuis ce package.

## Déploiement recommandé

1. Installer `keo-skill-competence-skills.zip` (Upload Skill) si la bêta est accessible.
2. Reporter `SYSTEM_INSTRUCTIONS.md` dans la configuration système disponible de l'environnement ; ranger `workflows/`, `security/` et `policies/` comme ressources de la Skill. Les connaissances détaillées sont fournies séparément dans `keo-memoire-knowledge-connaissances.zip`.
3. Ne pas publier `agent.yaml` comme connecteur : c'est un manifeste descriptif.

## Limites

Bêta Skills ; aucune promesse de disponibilité, de persistance ou de second modèle (§1, §12.4).
