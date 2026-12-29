# CHANGELOG — KEO_AGENT

## V15.9.2-FINALE — 2026-12-29

Source : `keo-udvi-ebp.md` V15.9.2-FINALE (2026-12-29), signature `KEO-UDVI-EBP-V15.9.2-FINALE-2026-12-29`, 191 917 octets, 1 997 lignes ; empreinte normalisée §7.2.1 `781d7e204effcbec62d11e503abd666915a54918d70b7200ce3913dcc6b16f90` ; brute `65e67e76a59fe92ed54729ffcf44d0b4c254bfe28fe0f14fc4a9f76e73fc7ee3`.

Correctif de patch (§16.2) : aucune règle, conduite de crise ni garde-fou modifié. Détail : `CORRECTIONS-2026-12-29-V15.9.2.md` (paquet maître).

- Extraits réalignés : identité, orchestration, activation, territoires, frameworks et sécurité.

## V15.9.1-FINALE — 2026-12-22

Source : `keo-udvi-ebp.md` V15.9.1-FINALE (2026-12-22), signature `KEO-UDVI-EBP-V15.9.1-FINALE-2026-12-22`, 189 793 octets, 1 961 lignes ; empreinte normalisée §7.2.1 `1d41a2ec61b8387e07d00392e8166fdfc80d077d2f02997796e84a85dcaaf98d` ; brute `6ba1368f089900a0b29c188a6ed81290a316c1a5baf641646c2c7215fd822f46`.

Correctif de patch (§16.2) : aucune règle, fiche ni garde-fou modifié.

- §22.4 réextrait (`workflows/territoriality.md`) ; noyau aligné (`identity/identity.md`).
- Noms d'archives et chemins d'installation corrigés (reprise du pack du 2026-12-16).

## V15.9.0-FINALE — 2026-12-14

Source : `keo-udvi-ebp.md` V15.9.0-FINALE (2026-12-14), signature `KEO-UDVI-EBP-V15.9.0-FINALE-2026-12-14`, 188 765 octets, 1 961 lignes ; empreinte normalisée §7.2.1 `250e3e10c945d9c9746d29c6327b8c3d42859094745657e9cf4c69b040119a36` ; brute `859b4e1110a772dba8bbac5143b9f026b3bb18c0c3f782a3e56727a97227e162`.

Origine : recommandations d'une relecture professionnelle externe d'octobre 2026, intégrées comme améliorations éditoriales ; cette relecture n'a pas valeur de validation clinique (§9, §13.2).

### Modifié
- `workflows/crisis.md` et `workflows/activation-conditions.md` réextraits du maître V15.9.0.
- `identity/identity.md` : copie du noyau §1 resynchronisée (deux lignes de V15.8.0 manquaient).
- `SYSTEM_INSTRUCTIONS.md` : posture du bénévole, troubles moteurs, retour d'expérience, pilote interne.
- Références de version, d'empreinte et de taille alignées sur V15.9.0-FINALE.
- Tests structurels réexécutés le 2026-12-14 sur le maître V15.9.0-FINALE : 10/10 PASS.
- `agent.yaml` : métadonnée `version` corrigée de `15.7.4-build.1` (oubli des mises à jour précédentes) à `15.9.0-build.1`.

## V15.8.0-FINALE — 2026-12-14

Source : `keo-udvi-ebp.md` V15.8.0-FINALE (2026-12-14), signature `KEO-UDVI-EBP-V15.8.0-FINALE-2026-12-14`, 186 418 octets, 1 959 lignes ; empreinte normalisée §7.2.1 `a9b1caa4b892aa4463c9c1ae2f0007bcd15b98cd2a08af89e033e404169c54fa` ; brute `7803b4996bacaf713c46fe24e8222e074ff81c358f20434bb02175336e28bfa6`.

### Modifié
- `workflows/crisis.md`, `workflows/territoriality.md` et `workflows/activation-conditions.md` réextraits du maître V15.8.0.
- `SYSTEM_INSTRUCTIONS.md` : conduite de crise (toujours répondre, question directe sur les idées de suicide, sécurité sans numéro puis pays), territoire par personne, portée de `ID INCONNU`.
- `tests/scenarios.md` : signe « ≡ » corrigé en « ≠ » (hash ≠ chiffrement ≠ signature).
- Références de version, d'empreinte et de taille alignées sur V15.8.0-FINALE.
- Tests structurels réexécutés le 2026-12-14 sur le maître V15.8.0-FINALE : 10/10 PASS.

## Conversion 2026-12-09 — build KEO-01

### Opérations

1. Références dérivées du maître ; `source/README.md` est un pointeur anti-doublon. La source maître est fournie séparément dans `KEO-UDVI-EBP_maitre-master.zip`.
2. Organisation des sections §2–§13, §15–§22 dans `workflows/`, `commands/`, `frameworks/`, `security/` et `orchestration/`; les connaissances détaillées sont fournies dans l'archive séparée.
3. Rédaction de `AGENT.md`, `agent.yaml` (manifeste honnête : outils `HOST_DEPENDENT_NOT_CONNECTED`, `NOT_CONFIGURED_NO_CREDENTIALS`), `SYSTEM_INSTRUCTIONS.md`.
4. Politiques : sécurité, limites professionnelles, consentement/confidentialité ; défense d'injection ; protocole outils.
5. Rôles d'orchestration étiquetés `MULTI_IA_SIMULÉ` par défaut ; gabarit §12.5 conservé.
6. Matrices `coverage-matrix.csv` (25 entrées), `compatibility.csv`, `limitations.csv` ; tests structurels A01–A10 tous `PASS`.

### Non-revendications

- Pas d'agent déployé, pas de second modèle, pas de connecteur actif, pas de certification.
- Scénarios comportementaux SA1–SA12 : `NON TESTÉ` hors hôte (§6.2).

### Versionnage

`15.7.4-build.1` (patch technique, §16.2).
