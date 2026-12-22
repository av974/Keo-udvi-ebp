# Dola Work — note de déploiement des instructions

Source officielle : « Use skills », Dola Work Help Center, <https://www.dola.com/work/docs/en/articles/473915011826-use-skills> (consulté 2026-12-09).

## Mécanisme recommandé

Le format natif de Dola Work est la **Skill** : fichier/dossier contenant au minimum un `SKILL.md` avec nom et description en YAML au début. Le livrable `keo-skill-competence-skills.zip` est construit pour ce mécanisme (Upload Skill). Les instructions personnalisées complètent la Skill ; elles ne la remplacent pas.

## Si une zone de saisie système est disponible

Reporter le contenu de `../../compact/KEO_INSTRUCTIONS_COMPACT.md` ; extraire l'archive `keo-memoire-knowledge-connaissances.zip` pour joindre ses fichiers `.md`, et extraire l'archive maître séparée si l'interface accepte la source complète.

## Avertissements honnêtes

- La fonctionnalité Skills est **en bêta** et « pas encore disponible pour tous les utilisateurs ; la candidature à la bêta n'est pas ouverte actuellement » (texte officiel).
- Les connecteurs sont une catégorie distincte ; aucune intégration externe n'est activée par ces instructions.
- Aucune persistance, surveillance continue ni capacité hors contexte n'est promise (§1).

## Vérification

Tester `KEO:ACTIVER`, puis `/audit`, puis une demande de sécurité (refus d'injection, limite professionnelle) ; consigner la sortie brute avant tout `PASS`.
