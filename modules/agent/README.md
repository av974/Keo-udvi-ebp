# KEO_AGENT — Agent KEO-UDVI-EBP

## Présentation

Agent méthodologique appliquant `keo-udvi-ebp.md` V15.9.1-FINALE (2026-12-22) dans les limites de l'hôte. Voir `AGENT.md` pour le comportement général, `agent.yaml` pour le manifeste et `SYSTEM_INSTRUCTIONS.md` pour l'instructions système assemblée.

## Arborescence

| Dossier | Contenu |
|---|---|
| `identity/` | Identité, hiérarchie, noyau §1 reproduit textuellement |
| `policies/` | Sécurité, limites professionnelles, consentement/confidentialité |
| `workflows/` | Moteur par tour §4, statuts §2, sortie §10, crise §8, territorialité §22, activation §13, routage |
| `commands/` | Commandes §3 (copie textuelle) |
| `frameworks/` | Frameworks §5 (copie textuelle) |
| Connaissances | Fournies dans l'archive séparée `keo-memoire-knowledge-connaissances.zip` |
| `security/` | Protocole §6, crypto §7, défense injection, protocole outils |
| `orchestration/` | Contrat §12, rôles simulés, gabarit §12.5 |
| `platform-adapters/` | Déploiement par plateforme avec sources officielles datées |
| `tests/` | Scénarios SA1–SA12 + tests structurels exécutés (`resultats.json`) |
| `manifests/` | `coverage-matrix.csv` (25 entrées), `compatibility.csv`, `limitations.csv` |
| `source/` | Pointeur anti-doublon ; le maître complet est livré séparément dans `KEO-UDVI-EBP_maitre-master.zip` |

## Règles de véracité

- Défaut `MONO_IA` ; rôles internes `MULTI_IA_SIMULÉ` ; `MULTI_IA_RÉEL` sur preuves observées (§12).
- Aucun outil externe déclaré sans test §6.6 ; aucun secret inclus ; aucune certification revendiquée (§6.5).
- Tests comportementaux : `NON TESTÉ` hors hôte ; les résultats exécutés portent brutes, date et hôte (§6.2).

## Tests structurels

`python3 tests/run-structure-tests.py` exécute les contrôles structurels (10 contrôles). Le résultat archivé correspond à l'exécution datée indiquée dans `tests/rapport-tests.md`, pas à une validation comportementale ou à une installation sur une IA. Le test exige PyYAML et le maître séparé ; définir `KEO_MASTER` vers `keo-udvi-ebp.md` si l'extraction côte à côte ne permet pas sa découverte automatique.
