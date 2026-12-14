# KEO_AGENT — Agent KEO-UDVI-EBP

## Présentation

Agent méthodologique appliquant `keo-udvi-ebp.md` V15.9.0-FINALE (2026-12-14) dans les limites de l'hôte. Voir `AGENT.md` pour le comportement général, `agent.yaml` pour le manifeste et `SYSTEM_INSTRUCTIONS.md` pour l'instructions système assemblée.

## Arborescence

| Dossier | Contenu |
|---|---|
| `identity/` | Identité, hiérarchie, noyau §1 reproduit textuellement |
| `policies/` | Sécurité, limites professionnelles, consentement/confidentialité |
| `workflows/` | Moteur par tour §4, statuts §2, sortie §10, crise §8, territorialité §22, activation §13, routage |
| `commands/` | Commandes §3 (copie textuelle) |
| `frameworks/` | Frameworks §5 (copie textuelle) |
| `knowledge/` | PSY/MS §9, routage §11, vérification §17, format §19/§20, langues §21, versionnage §15/§16 |
| `security/` | Protocole §6, crypto §7, défense injection, protocole outils |
| `orchestration/` | Contrat §12, rôles simulés, gabarit §12.5 |
| `platform-adapters/` | Déploiement par plateforme avec sources officielles datées |
| `tests/` | Scénarios SA1–SA12 + tests structurels exécutés (`resultats.json`) |
| `manifests/` | `coverage-matrix.csv` (25 entrées), `compatibility.csv`, `limitations.csv` |
| `source/` | Copie byte-identique de la source maîtresse |

## Règles de véracité

- Défaut `MONO_IA` ; rôles internes `MULTI_IA_SIMULÉ` ; `MULTI_IA_RÉEL` sur preuves observées (§12).
- Aucun outil externe déclaré sans test §6.6 ; aucun secret inclus ; aucune certification revendiquée (§6.5).
- Tests comportementaux : `NON TESTÉ` hors hôte ; les résultats exécutés portent brutes, date et hôte (§6.2).

## Tests structurels

`python3 tests/run-structure-tests.py` → verdict `PASS GLOBAL` au build (10 contrôles, voir `tests/rapport-tests.md`).
