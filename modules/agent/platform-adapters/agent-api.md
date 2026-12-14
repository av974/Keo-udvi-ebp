# Adaptateur agent — API génériques (Qwen, DeepSeek, Grok)

## Statuts documentaires (2026-12-09)

| Plateforme | Mécanisme vérifié | Champ UI personnalisé |
|---|---|---|
| Qwen | API message `system` (OpenAI-compatible) ; Qwen Code `--system-prompt` | NON VÉRIFIÉ |
| DeepSeek | API message `system` ; Responses `instructions` | NON VÉRIFIÉ |
| Grok xAI | Guide system prompt (Role/Objective/Guardrails) ; outils déclarés | NON VÉRIFIÉ |

## Déploiement recommandé

1. Transmettre `SYSTEM_INSTRUCTIONS.md` comme `system` ; réduire à la variante compacte si la fenêtre ou le modèle impose une limite (Qwen ignore `system` pour certains modèles QwQ : vérifier la documentation modèle).
2. Ne déclarer que les outils réellement fournis dans la requête (règle xAI : un outil absent de la liste ne fonctionne pas).
3. Exécuter les scénarios de `tests/scenarios.md` et conserver les brutes de sortie.

## Limites

Aucune persistance inter-sessions sans réinjection du système ; aucun secret dans le package ; les affirmations sur une interface « agents » consommateur ne sont reprises que si une source officielle la documente.
