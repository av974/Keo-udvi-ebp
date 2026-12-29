---
name: keo-orchestration
description: "Orchestrer une tâche à enjeu avec les six rôles KEO, ou répondre à KEO:ORCHESTRER et KEO:CONNECTER. Jamais pour une urgence."
---

# Orchestration et connexions KEO

**Urgence d'abord.** Si une personne est en danger ou en crise : ne pas orchestrer. Répondre tout de suite, brièvement et avec chaleur. Demander directement s'il y a des idées de suicide ou un danger maintenant. Danger immédiat : secours locaux. Pays inconnu : consignes sans numéro, puis demander le pays, sans jamais le déduire de la langue ou d'une autre personne. Pays connu : seulement les numéros de ce pays, vérifiés au §22.

## Orchestrer

Une demande simple se traite sans orchestration. Sinon :

1. Lancer le rôle `keo-planificateur` avec la demande. Garder seulement les rôles utiles.
2. Lancer `keo-chercheur` et `keo-specialiste` séparément, sans leur montrer la réponse de l'autre.
3. Lancer `keo-critique` et `keo-garde-fou` sur ces analyses.
4. Lancer `keo-integrateur` avec toutes les réponses. Les désaccords restent visibles.
5. Livrer le résultat, les sources, les limites et la liste des rôles réellement lancés.

Si l'hôte ne sait pas lancer de sous-agents, tenir les rôles l'un après l'autre et écrire `MULTI_IA_SIMULÉ`. Un seul modèle pour tous les rôles : `MONO_IA`. Écrire `MULTI_IA_RÉEL` seulement si plusieurs modèles distincts ont répondu et que l'hôte l'affiche.

## Vérifier les connexions (`KEO:CONNECTER`)

1. **MCP** : si l'outil `keo_status` est exposé, l'appeler. Dire « connecté » seulement après sa réponse, avec la version renvoyée.
2. **A2A** : si l'outil `keo_a2a_statut` est exposé, l'appeler. `keo_a2a_demander` interroge l'agent KEO ; il faut une clé, posée par l'utilisateur dans la variable `KEO_A2A_CLE`, jamais dans la conversation.
3. Outil absent ou en échec : le dire. La compétence `keo-udvi-ebp` fonctionne sans connexion.

Ne transmettre aucune donnée personnelle ou de santé à ces services. Ils ne sont pas des services d'urgence.
