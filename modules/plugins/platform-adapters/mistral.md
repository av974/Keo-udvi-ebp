# Adaptateur plateforme — Mistral (Vibe Work / Le Chat)

Consultation des sources officielles : **2026-12-09**.

## Mécanismes réels documentés

| Mécanisme | Réalité documentée | Source officielle | Statut |
|---|---|---|---|
| Custom instructions | Barre latérale **Context → Instructions** ; préférences persistantes pour toutes les nouvelles tâches ; appliquées avec le prompt, les fichiers joints, les **Connectors**, **Libraries** et **Skills** | <https://docs.mistral.ai/vibe/work/custom-instructions> | VÉRIFIÉ |
| Priorités | Une Skill active prime sur les instructions personnalisées ; les Tools exécutent indépendamment du ton ; les instructions ne changent pas l'exécution des connecteurs | Même URL | VÉRIFIÉ |
| Recommandations officielles | Instructions courtes et spécifiques ; pas de brief de projet ; **ne pas inclure de secrets ni d'identifiants** | Même URL | VÉRIFIÉ |
| Limite de caractères | Non publiée dans la page consultée | Même URL | LIMITE NON PUBLIÉE — privilégier la variante courte |
| Skills / Connectors / Libraries | Concepts distincts documentés par la même documentation ; la migration historique des Agents Chat vers Skills relève de sources secondaires | docs.mistral.ai | PARTIEL sur les modules secondaires |

## Ce que fournit KEO_PLUGINS pour Mistral

- `keo-custom-instructions-instructions-personnalisees.zip/platforms/mistral/instructions-courtes.md` : variante courte conforme aux recommandations (rôle, format, langue, limites, non-secrets).
- Le package Plugins ne déclare aucun connecteur Mistral réel ; tout branchement Connector se fait dans l'interface selon la configuration du compte.

## Procédure manuelle

1. Context → Instructions → choisir un ton et coller la variante courte.
2. Ne rien saisir de sensible ; les règles sensibles de KEO sont portées par les fichiers de connaissance ou la Skill si disponible.
3. Sauvegarder ; vérifier sur une nouvelle tâche (les tâches existantes ne sont pas modifiées).

## Limites

- Pas d'import d'archive documenté ; ne pas présenter le ZIP comme un module installable.
