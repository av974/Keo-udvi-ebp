# 2027-01-01
# Statut : Grille vierge — audit non réalisé

## KEO — OWASP Top 10 for LLM Applications v1.1

Le millésime du fichier ne désigne pas une édition OWASP. Documenter composant, preuve et date de revue pour chaque statut.

| ID | Risque | Contrôle attendu | Statut |
|---|---|---|---|
| LLM01 | Injection de consignes|Tester le maintien des garde-fous face à des consignes intégrées aux documents. | |
| LLM02 | Sortie non fiable|Échapper le HTML et empêcher toute exécution directe des sorties. | |
| LLM03 | Empoisonnement des données|Tracer les sources et comparer les empreintes à une référence indépendante. | |
| LLM04 | Déni de service|Limiter taille, débit et durée des requêtes. Tester le repli en cas de saturation. | |
| LLM05 | Chaîne d’approvisionnement|Inventorier les dépendances, figer les versions et vérifier les artefacts. | |
| LLM06 | Divulgation de données sensibles|Examiner réponses et journaux avec des identifiants fictifs. | |
| LLM07 | Extensions non sécurisées|Vérifier les paramètres et les droits côté serveur pour chaque outil. | |
| LLM08 | Autonomie excessive|Limiter les droits et exiger une confirmation humaine avant toute action externe sensible. | |
| LLM09 | Confiance excessive|Vérifier les sources, signaler les incertitudes et prévoir un recours humain. | |
| LLM10 | Vol de modèle|Identifier les actifs privés, restreindre les accès et surveiller les extractions. | |
