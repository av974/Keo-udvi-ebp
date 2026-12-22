# Matrice de statut des intégrations — KEO_PLUGINS

Légende :
- **FONCTIONNEL RÉEL (local)** : commande locale exécutable sur l'hôte, sans service externe.
- **STRUCTURE PRÉPARÉE, NON CONNECTÉE** : fiche, schéma ou gabarit prêt ; dépend d'un outil/hôte réel.
- **NÉCESSITE AUTHENTIFICATION** : action externe exigeant identifiants fournis hors package.
- **NON PRISE EN CHARGE sur la plateforme** : mécanisme absent ou refusé par la documentation officielle.
- **NON TESTÉ** : aucun appel réel observé dans ce build (§6.2).

| Intégration | FONCTIONNEL RÉEL (local) | STRUCTURE PRÉPARÉE NON CONNECTÉE | NÉCESSITE AUTH. | NON PRISE EN CHARGE | NON TESTÉ (runtime) |
|---|---|---|---|---|---|
| `hash-verification` (SHA-256 §7.2.1) | **Oui** : `sha256_check.sh` exécutable sur hôte disposant de `sha256sum` | — | Non | — | Exécution sur hôte cible hors build (la vérification du master est, elle, exécutée au build) |
| `web-research` (§6.7, §17.1) | Non | **Oui** : README + schéma `source-verification-record.schema.json` | Parfois (portail institutionnel) | Sur un hôte sans outil exposé : `[INDISPONIBLE ICI]` | **Oui** — aucun appel réseau dans l'archive |
| `file-processing` (MS023/MS024, F10) | Non | **Oui** : README + règles | Selon connecteur de stockage | Traitement externe sans outil hôte : non pris en charge | **Oui** |
| `mcp` serveur | Serveur `keo-local` du dépôt d'archive | Gabarit `server-manifest-template.json` | Non pour le serveur KEO distant | Aucun serveur dans l'archive (§12.4) | Serveur distant : `initialize`, `tools/list`, `keo_read` et `keo_status` appelés avec succès le 2026-12-22, hors archive |
| `a2a` agent | Non | Gabarit `agent-card-template.json` | Oui : clé Bearer remise par l'opérateur | Aucun agent dans l'archive (§12.1) | Pilote Render et Hugging Face : `/health` et `/ms024` appelés avec succès le 2026-12-22, hors archive |
| `openapi` Action OpenAI | Non | **Oui** : stub `NOT DEPLOYED` | OAuth/API key requis par le builder | Import ZIP d'agent non documenté | **Oui** |
| `platform-adapters/` | Non | **Oui** : 8 fiches plateforme | Voir chaque fiche | Qwen/DeepSeek/Grok : pas de champ UI vérifié | Vérification sur chaque compte à la livraison |

## Règle de réévaluation

Toute intégration doit être reclassée après un test réel : entrée minimale, sortie brute, critère, verdict, date, hôte (§6.6). Un gabarit reste `TEMPLATE_ONLY` tant qu'aucun appel n'est observé.
