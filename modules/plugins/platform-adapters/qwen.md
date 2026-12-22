# Adaptateur plateforme — Qwen (Alibaba Cloud / DashScope)

Consultation des sources officielles : **2026-12-09**.

## Mécanismes réels documentés

| Mécanisme | Réalité documentée | Source officielle | Statut |
|---|---|---|---|
| API compatible OpenAI | Tableau `messages` avec rôle `system` placé en tête ; définit rôle, ton, objectif et contraintes ; sans effet pour les modèles QwQ ; `system` ignoré pour QVQ | <https://docs.qwencloud.com/api-reference/chat/openai-chat> ; <https://docs.qwencloud.com/api-reference/chat/dashscope> | VÉRIFIÉ (API) |
| Qwen Code CLI | Option `--system-prompt` pour surcharger le prompt de session | <https://qwenlm.github.io/qwen-code-docs/de/users/features/headless/> | VÉRIFIÉ (CLI) |
| Champ d'instructions personnalisées de l'application grand public | Aucun champ équivalent trouvé dans les sources officielles consultées | — | NON VÉRIFIÉ — ne pas revendiquer |
| Limite de caractères UI | Non documentée pour le champ API au-delà de la fenêtre de contexte du modèle (contexte jusqu'à 256 K selon modèles) | Blogs/Qwen docs | PARTIEL — dépend du modèle |

## Ce que fournit KEO_PLUGINS / KEO_CUSTOM_INSTRUCTIONS pour Qwen

- `platforms/qwen/system-message.md` : message `system` prêt pour l'API ou le flag CLI, avec hiérarchie KEO, noyau réduit, garde-fous et statuts.
- Aucune clé API, aucun endpoint ; l'appel est réalisé par le code de l'utilisateur avec sa propre clé (variable d'environnement, jamais en clair).

## Procédure manuelle

1. Construire la requête avec `messages: [{"role":"system","content": <fichier>}, {"role":"user", …}]`.
2. Pour CLI : `qwen -p "<demande>" --system-prompt "$(cat system-message.md)"`.
3. Tester les scénarios T1/T3 décrits dans `keo-skill-competence-skills/tests` ; consigner la sortie brute.

## Limites

- Le comportement de l'application mobile/web Qwen sans champ système n'est pas garanti ; la méthode validée est l'API ou le CLI.
