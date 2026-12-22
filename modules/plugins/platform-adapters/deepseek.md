# Adaptateur plateforme — DeepSeek

Consultation des sources officielles : **2026-12-09**.

## Mécanismes réels documentés

| Mécanisme | Réalité documentée | Source officielle | Statut |
|---|---|---|---|
| API chat | Tableau `messages` avec `role: system` en tête (style/ rôle/ limites) ; compatibilité de format avec l'API OpenAI | <https://api-docs.deepseek.com/zh-cn/api/create-response/> (champ `instructions` : première message système) ; documentation API officielle platform.deepseek.com | VÉRIFIÉ (API) |
| Paramètres | `reasoning.effort` (none/low/high/max), `max_output_tokens` ; fenêtre de contexte selon modèle | Même source | VÉRIFIÉ |
| Champ d'instructions personnalisées de l'application de chat | Aucun champ officiel documenté dans les sources consultées | — | NON VÉRIFIÉ — ne pas revendiquer |
| Connecteurs / plugins | Aucun format de plugin ZIP documenté dans la source officielle consultée | — | NON DOCUMENTÉ |

## Ce que fournit KEO pour DeepSeek

- `keo-custom-instructions-instructions-personnalisees.zip/platforms/deepseek/system-message.md` : contenu `system` pour l'API, incluant noyau réduit, hiérarchie, garde-fous professionnels et règles de territorialité.
- Clé API : fournie par l'utilisateur dans son environnement ; jamais écrite dans le package.

## Procédure manuelle

1. Requête `POST https://api.deepseek.com/chat/completions` avec `model` choisi et `messages` débutant par le message système KEO.
2. Vérifier que les longues règles tiennent dans la fenêtre de contexte ; sinon privilégier la version compacte + fichiers de connaissance fournis par le client API.
3. Exécuter les tests de sécurité T3 et consigner les brutes.

## Limites

- Pas d'assurance sur une persistance des règles entre sessions sans réinjection du message système (§1 « Limites »).
