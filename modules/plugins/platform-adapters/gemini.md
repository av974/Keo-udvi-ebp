# Adaptateur plateforme — Gemini (Google)

Consultation des sources officielles : **2026-12-09**.

## Mécanismes réels documentés

| Mécanisme | Réalité documentée | Source officielle | Statut |
|---|---|---|---|
| Skill Gemini | Instructions réutilisables ; invocation `/nom` (bientôt `@nom`) ; auto-applicables ; empilables ; **100 compétences actives maximum** ; fichiers **≤100 Mo total** | <https://support.google.com/gemini/answer/18560919?hl=en> | VÉRIFIÉ |
| Import | Téléversement possible d'un `SKILL.md` créé sur d'autres plateformes ; dossier portant le nom en minuscules avec tirets ; upload dossier/web et app Mac actuellement | Même URL | VÉRIFIÉ |
| Types refusés | Archives `.zip`, `.tar`, `.7z`, `.rar`, `.gz`, `.tgz` ; audio, vidéo, `.doc/.xls/.ppt` legacy, fichiers GitHub non supportés | Même URL | VÉRIFIÉ — donc ne pas livrer le ZIP comme fichier de skill |
| Limite de caractères des instructions | Aucune limite publiée dans la page d'aide consultée | Même URL | LIMITE NON PUBLIÉE |
| Fonctionnalités non compatibles | Canvas, Deep Research, création vidéo/musique, apprentissage guidé | Même URL | VÉRIFIÉ |

## Ce que fournit KEO_PLUGINS pour Gemini

- Aucun connecteur externe réel (le package décrit uniquement des gabarits).
- Recommandation de déploiement : utiliser `keo-skill-competence-skills.zip` comme **source de dossier** : extraire le contenu, conserver `SKILL.md` et les références en fichiers individuels (`.md`, PDF acceptés), sans archiver en `.zip` pour l'upload Gemini.
- `keo-custom-instructions-instructions-personnalisees.zip/platforms/gemini/` : instructions prêtes à reporter dans le champ de la compétence.

## Procédure manuelle

1. Gemini web → Customize → Skills → Create → Create manually.
2. Reporter nom (`keo-udvi-ebp`), description, instructions.
3. Pour les fichiers : dossier `keo-udvi-ebp/` avec `SKILL.md` + fichiers de connaissance ; Replace skill → Upload (web/Mac).
4. Tester `/keo-udvi-ebp` dans une conversation.

## Limites

- Ne pas revendiquer Deep Research ni Canvas avec ce skill.
- Le statut de disponibilité des skills pour les comptes Workspace (mars 2027) et Éducation (juin 2027) suit le calendrier officiel.
