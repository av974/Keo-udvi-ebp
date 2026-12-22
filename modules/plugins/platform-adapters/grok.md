# Adaptateur plateforme — Grok (xAI)

Consultation des sources officielles : **2026-12-09**.

## Mécanismes réels documentés

| Mécanisme | Réalité documentée | Source officielle | Statut |
|---|---|---|---|
| API : system prompt | Guide officiel de prompts : structure recommandée `## Role & Persona`, `## Objective`, `## Conversation Flow`, `## Guardrails & Escalation`, `## Voice & Communication Style` ; seconde personne ; ne nommer que des outils réellement fournis | <https://docs.x.ai/developers/model-capabilities/audio/speech-to-speech/prompting-guide.md> | VÉRIFIÉ (API) |
| Appel d'outils | Le modèle respecte les outils déclarés dans la définition ; un outil mentionné au prompt mais absent de la liste ne fonctionne pas | Même source ; <https://x.ai/grok/use-cases/internal-tools> | VÉRIFIÉ |
| « Agents » dans l'interface grand public | Fonctionnalité rapportée par des sources tierces uniquement ; aucune documentation officielle d'interface trouvée | — | NON VÉRIFIÉ — ne pas revendiquer |
| Champ d'instructions personnalisées persistant | Non documenté par une source officielle consultée | — | NON VÉRIFIÉ |
| Format d'import ZIP/agent | Non documenté | — | NON DOCUMENTÉ |

## Ce que fournit KEO pour Grok

- `keo-custom-instructions-instructions-personnalisees.zip/platforms/grok/system-prompt.md` : message système structuré selon le guide xAI (rôle, objectif, garde-fous, style), avec les règles KEO essentielles et la liste honnête des outils (aucun outil inventé).

## Procédure manuelle

1. Utiliser l'API avec le message système KEO ; ne déclarer que les outils réellement transmis dans la requête.
2. Respecter la règle officielle : les faits métier et contraintes sont écrits en texte intégral ; l'agent répond « ne sait pas » plutôt que d'inventer.
3. Tester les scénarios de sécurité et enregistrer les brutes.

## Limites

- Toute prétention de « Grok Agent configuré depuis ce ZIP » serait non fondée en l'absence de documentation officielle et de test sur l'hôte.
