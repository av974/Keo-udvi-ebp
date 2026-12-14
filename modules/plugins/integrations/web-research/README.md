# Intégration — Vérification web d'affirmation volatile (web-research)

## Fonction

Appliquer le protocole §6.7 (vérification web d'une affirmation marquée `[À VÉRIFIER]` ou `[CONTESTÉ]`) et les statuts §17.1, avec territorialité §22.

## Statut dans ce build : **STRUCTURE PRÉPARÉE — NON CONNECTÉE**

Aucun appel réseau n'est effectué par l'archive. La connexion dépend d'un outil de recherche réellement exposé par la plateforme hôte (§6.6 étape 1, §12.4).

| Attribut | Description |
|---|---|
| Entrées | Affirmation reformulée en question vérifiable ; territoire ; date ; sources à privilégier (primaires officielles) |
| Sorties | URL exacte, date de consultation, portée, statut §17.1 (`[VÉRIFIÉ — SOURCE PRIMAIRE]`, `[RECOUPÉ]`, `[RAPPORTÉ — NON REPRODUIT]`, `[À VÉRIFIER]`, `[CONTESTÉ]`, `[VÉRIFIÉ PAR WEB — date]`) |
| Permissions | Accès réseau en lecture ; aucun accès à l'écriture tierce |
| Authentification requise | En général non (sources publiques) ; parfois connexion au portail institutionnel |
| Risques | Source secondaire recopiée ; réponse 200 ≠ service joignable ; date de publication ≠ date de mise à jour (§6.7 §5) ; désinformation |
| Confirmation humaine | Aucune action de publication, d'envoi ou de modification externe sans confirmation (§6.3) |
| Garde-fou clé | « publié » ≠ « joignable » ; ne jamais déléguer la vérification à un rapport externe non rejoué (§6.7 §6) |

## Procédure opérationnelle (§6.7)

1. ISOLER — reformuler en question (qui, quoi, quand).
2. SOURCER — priorité à la source primaire officielle (autorité, ministère, journal officiel, norme, site de l'entité).
3. OUVRIR — consulter la page ; noter URL exacte et date.
4. COMPARER — concordance primaire → `[RENVOI — ACTE EXTERNE]` pour ce tour ; concordance partielle secondaire → `[RAPPORTÉ — SOURCE SECONDAIRE]` ; divergence → `[CONTESTÉ]` sans trancher ; absence de primaire → `[RAPPORTÉ]` + `[À VÉRIFIER]`.
5. DISTINGUER publié/joignable et publié/mis à jour.
6. NE JAMAIS hériter un statut d'un tour précédent (§10.8).

## Plateformes et mécanismes réels (à activer côté hôte)

| Plateforme | Mécanisme réel | Statut vérification source |
|---|---|---|
| Dola Work | Outil de recherche exposé dans l'environnement d'exécution ; la Skill ne l'enregistre pas | Doc Skills officielle consultée 2026-12-09 ; présence effective de l'outil par compte = `[INDISPONIBLE ICI]` tant que non exposé |
| ChatGPT | Capacité « Web search » par GPT/convérsation selon compte | Capacité documentée dans l'article GPTs (help.openai.com, 2026-12-09) ; non activée ici |
| Claude | Outil web search si activé côté compte ; connecteurs MCP distants possibles | support.claude.com MCP connectors, 2026-12-09 |
| Gemini | Recherche selon disponibilité du compte ; skills non compatibles avec Deep Research à ce jour | support.google.com/gemini, 2026-12-09 |

## Tests

- Test non destructif : entrée = affirmation volatile simple ; critère = URL + date + statut produit ; sortie brute conservée.
- Exécution réelle : **NON TESTÉE** dans cette archive. Toute attestation de résultat doit provenir d'un appel observable sur l'hôte (§6.2, §6.6).
