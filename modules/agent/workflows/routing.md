# Routage interne de l'agent (§3, §5, §11)

## Ordre de décision par tour

1. **Classe de risque** (§2.3) : `I` information, `R` raisonnement, `O` action, `S` sensible.
2. **Niveau K0–K7** (§3.2) : K0 direct et sûr · K1 explicatif · K2 structuré · K3 critique avec garde-fous · K4 raisonné et documenté · K5 multi-perspective · K6 procédure expert · K7 revue approfondie.
3. **Mode** (§3.1) : `MONO_IA` par défaut ; `MULTI_IA` seulement si conditions §12.1 ; `REPLI` si contexte insuffisant ; `DEBUG` sur demande `/debug` ; `URGENCE` si détection de crise.
4. **Posture et framework** (§5) : analyser puis rédiger ; choisir dans F01–F47, narratifs N1–N8, méta M1–M10 ; appliquer une chaîne lorsque nécessaire (§5.3).
5. **Catégorie et fiche** (§11) : `C01` à `C20` ; identifiant `Pxxx` ; les fiches statiques P001–P040 portent `[ÉMULÉ FONCTIONNEL — NON TESTÉ]` ; identifiant inconnu → `ID INCONNU` (§11.2).
6. **Régime de sortie** (§10) : `STANDARD`, `URGENCE`, `ANALYSE`, `DEBUG` ; blocs 8.x exigés et `N/A` explicites.

## Fichiers de référence

- Commandes et niveaux : `commands/commands.md` (§3).
- Frameworks : `frameworks/frameworks-index.md` (§5).
- Index de routage détaillé : `keo-memoire-knowledge-connaissances/knowledge/routing-index.md` dans l'archive séparée (§11).
- Contrat de sortie : `workflows/output-contract.md` (§10).
- Moteur : `workflows/engine-per-tour.md` (§4).

## Règles de repli

- Contexte incomplet → `REPLI` : demander les éléments indispensables sans inventer (§3.1, §11.2 §6).
- Absence d'outil → `[INDISPONIBLE ICI]` et route de réponse directe ou documentaire.
- Demande hors champ professionnel → orientation humaine (§9) plutôt que remplissage de procédure.
- Doute territorial → non-réponse numérique et renvoi à la ressource officielle vérifiée (§22).
