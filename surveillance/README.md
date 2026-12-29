# Surveillance de KEO V15.9.2-FINALE

[Tableau de bord des exécutions](https://github.com/av974/Keo-udvi-ebp/actions/workflows/surveillance.yml)

Ouvrir une exécution pour consulter son résumé. Une croix rouge demande une vérification des journaux. Dans GitHub, les notifications de vos exécutions Actions se règlent dans Settings > Notifications > Actions.

- À la minute 13 et 43, contrôle des documents, du maître, des configurations, de la version et de l’empreinte déclarées par le serveur, du catalogue MCP et de quatre fiches témoins.
- Chaque jour à 02 h 24 UTC (06 h 24 à La Réunion), sur envoi dans main ou sur lancement manuel, comparaison du texte du maître distant en quatre lectures, y compris les 90 fiches, des 14 distributions PACK (dont trois historiques en V15.9.0 et V15.9.1), de leurs copies du maître et des quatre pages publiques de référence. Les pages sont contrôlées par HTTP et présence de KEO, sans validation du JavaScript. L’archive historique conserve ses propres versions.
- Sur envoi ou lancement manuel réussi, conservation du ZIP Git et du manifeste SHA256SUMS dans les artefacts pendant 30 jours. Ne pas confondre avec la publication Zenodo. Pour restaurer, vérifier le manifeste, extraire dans un dossier séparé et comparer avant toute modification.
- Le workflow keo.yml assure les tests locaux MCP sur les propositions de modification. Dependabot suit pip et les actions GitHub. Les horaires GitHub sont indicatifs et peuvent subir des délais. GitHub peut suspendre les tâches planifiées après 60 jours sans activité sur un dépôt public.

Depuis la racine, Python 3.10+ sans dépendance supplémentaire
```
python3 surveillance/bilan.py local
python3 surveillance/bilan.py rapide
python3 surveillance/bilan.py complet
```

Le mode local convient à Codex et Claude Code. Les deux autres modes utilisent le réseau public. Le contrôle des fiches vérifie les identifiants et une longueur minimale. Il ne valide ni le sens des réponses ni leur sécurité clinique. Aucune situation personnelle ne doit être saisie. Aucune correction, mise en production, publication Zenodo ou demande d’archivage externe automatique. Toute évolution des références nécessite une revue humaine.

Le bilan complet appelle les huit outils MCP. Les 90 fiches sont comparées dans le texte du maître. Quatre appels témoins vérifient en plus les fonctions de consultation individuelle. Le contrôle ne mesure pas la qualité de réponses générées par un modèle.

Un accès Lovable refusé (403) rend le bilan incomplet et fait échouer le contrôle, sans conclure à une panne publique. Examiner le journal avant toute intervention. Les propositions de modification sont soumises aux contrôles locaux sans solliciter Lovable. Avant conservation d’un ZIP, la CI vérifie son empreinte et son intégrité, puis réexécute les contrôles locaux sur une extraction temporaire.

Le ZIP est vérifié puis sauvegardé avant les contrôles réseau. Une indisponibilité externe ne bloque donc pas la conservation du code. Pour les sites, deux nouvelles tentatives au plus sont prévues après une erreur transitoire.
