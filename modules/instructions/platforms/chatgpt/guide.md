# ChatGPT — guide de collage (OpenAI)

Sources officielles consultées le 2026-12-09 (voir `../../manifests/character-limits.csv`).

## Où coller

1. **Instructions personnalisées (compte Free/Go ou payant)** : `Paramètres → Personnalisation → Instructions personnalisées`.
   - Free/Go : limite officielle **1 500 caractères** → utiliser `instructions-free.txt`.
   - Plus/Pro/Business/Enterprise/Education : limite officielle **5 000 caractères** (relèvement du 15 juil. 2026) → utiliser `instructions-paid.txt`.
2. **GPT / espace de travail (là où disponible)** : champ **Instructions** du builder ; joindre des fichiers de connaissance (limite officielle : jusqu'à **20 fichiers**, **512 Mo par fichier** selon modèle). Fichiers recommandés, depuis le dossier racine du pack extrait : `keo-memoire-knowledge-connaissances/knowledge/noyau-portable.md`, `gardefous-securite.md`, `ps-ms-limites.md`, `territorialite.md`, puis `KEO-UDVI-EBP_maitre-master/keo-udvi-ebp.md` depuis l'archive maître séparée.
3. **Actions API** : gabarit conceptuel dans `keo-plugins-briques-plugins.zip/openapi/` ; aucune clé n'est fournie.

## Points d'honnêteté

- Une annonce datée du **2026-12-11** décrit un calendrier de retraite standard des Custom GPTs ; son statut après cette date n'a pas été revalidé ici. Vérifier la documentation officielle actuelle avant de choisir un format propriétaire.
- Un ZIP d'instructions n'est pas importé tel quel dans un champ : copier le texte correspondant ou joindre les fichiers.
- Tests comportementaux : à exécuter dans la conversation ; consigner la sortie brute avant tout `PASS`.

## Vérification de longueur

Le script `../../tests/length-check.py` mesure les deux fichiers et contrôle les seuils 1 500 / 5 000.
