# Adaptateur plateforme — Dola Work

Consultation des sources officielles : **2026-12-09**.

## Mécanismes réels documentés

| Mécanisme | Réalité documentée | Source officielle | Statut |
|---|---|---|---|
| Skill personnalisée | Création par conversation ou **Upload Skill** (fichier/dossier local) ; `SKILL.md` minimal avec nom et description en YAML au début ; scripts et documents possibles | <https://www.dola.com/work/docs/en/articles/473915011826-use-skills> (mise à jour 2026-11-23) | VÉRIFIÉ (fetch officiel) |
| Disponibilité | Fonctionnalité **bêta** ; pas encore ouverte à tous ; candidature bêta non ouverte | Même URL, section Intro | VÉRIFIÉ (avertissement officiel) |
| Connecteur personnalisé | **Skills · Connectors → + Add → New Custom Connector** ; renseigner nom du serveur et URL ; catégorie distincte des Skills | <https://www.larksuite.com/hc/zh-CN/articles/902505116153> (aide officielle Lark/Dola Work) | VÉRIFIÉ pour l'existence de la catégorie ; détail des transports partiellement documenté |
| Format « Plugin ZIP » universel | Non documenté dans les sources officielles consultées | — | NON DOCUMENTÉ — ne pas revendiquer d'import ZIP direct |
| MCP | Le connecteur peut accueillir un serveur selon les transports pris en charge par l'interface ; les détails STDIO/URL viennent de sources tierces | Documentation tierce WEPPY consultée mais NON OFFICIELLE | NON VÉRIFIÉ par source officielle |

## Ce que fournit KEO_PLUGINS pour Dola

- `integrations/mcp/server-manifest-template.json` : gabarit de manifeste de serveur, **à déployer hors archive**.
- `integrations/hash-verification/sha256_check.sh` : vérification locale d'empreinte (réelle sur hôte Linux).
- `security/` : contrôles et politique de secrets à respecter lors du branchement.
- Les Skills KEO sont livrées dans `keo-skill-competence-skills.zip` (format `SKILL.md` YAML conforme à l'exigence officielle).

## Procédure manuelle honnête

1. Installer d'abord la Skill via Upload Skill (si la bêta est accessible sur le compte).
2. Pour toute intégration externe : créer le connecteur dans l'interface dédiée, avec les identifiants saisis par l'utilisateur dans le champ prévu (jamais dans le package).
3. Tester l'outil selon §6.6 et déclarer le statut §2.1 réel observé.
4. Si l'outil n'est pas exposé : `[INDISPONIBLE ICI]`, sans prétention.

## Limites

- Aucun processus serveur, aucune URL d'API, aucune clé livrés.
- Le package ne contourne pas les instructions prioritaires de la plateforme (§1 HIÉRARCHIE).
