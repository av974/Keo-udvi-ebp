# CHANGELOG — KEO_SKILL

## V15.9.2-FINALE — 2026-12-29

Source : `keo-udvi-ebp.md` V15.9.2-FINALE (2026-12-29), signature `KEO-UDVI-EBP-V15.9.2-FINALE-2026-12-29`, 191 917 octets, 1 997 lignes ; empreinte normalisée §7.2.1 `781d7e204effcbec62d11e503abd666915a54918d70b7200ce3913dcc6b16f90` ; brute `65e67e76a59fe92ed54729ffcf44d0b4c254bfe28fe0f14fc4a9f76e73fc7ee3`.

Correctif de patch (§16.2) : aucune règle, conduite de crise ni garde-fou modifié. Détail : `CORRECTIONS-2026-12-29-V15.9.2.md` (paquet maître).

- Références réextraites : `00`, `04`, `05`, `07`, `09` à `13` et `16`.
- Test de structure : sans le maître à côté, les contrôles C01 et C02 donnent `N/A` avec la marche à suivre, au lieu d'un échec.

## V15.9.1-FINALE — 2026-12-22

Source : `keo-udvi-ebp.md` V15.9.1-FINALE (2026-12-22), signature `KEO-UDVI-EBP-V15.9.1-FINALE-2026-12-22`, 189 793 octets, 1 961 lignes ; empreinte normalisée §7.2.1 `1d41a2ec61b8387e07d00392e8166fdfc80d077d2f02997796e84a85dcaaf98d` ; brute `6ba1368f089900a0b29c188a6ed81290a316c1a5baf641646c2c7215fd822f46`.

Correctif de patch (§16.2) : aucune règle, fiche ni garde-fou modifié.

- Noyau portable (`references/00`) réaligné sur l'en-tête du maître.
- §22.4 et §16.7 réextraits (`references/16`, `references/12`).
- Noms d'archives et chemins d'installation corrigés (reprise du pack du 2026-12-16).

## Patch métadonnées — 2026-12-16 (V15.9.0-FINALE inchangée)

Correctif limité au paquet Skill, à la suite d'une revue de conformité externe ; le maître `keo-udvi-ebp.md` n'est pas modifié (signature et empreintes inchangées). Alignement de l'en-tête de `references/00-noyau-portable.md` sur le maître : réalisé dans la PR #18 (fusionnée).

### Modifié
- `SKILL.md` (§10, entrée 4) : précision que `source/keo-udvi-ebp.md` n'est pas distribué dans le paquet Skill et est conservé dans le paquet maître (renvoi vers `source/README.md`). Ferme le renvoi cosmétique relevé par la revue.
- `documents.sha256` : empreinte de `SKILL.md` reconduite après le correctif (procédure du contrôle documentaire `controle.py`, exécuté localement avec succès).

### Non modifié
- Signature `KEO-UDVI-EBP-V15.9.0-FINALE-2026-12-14`, empreintes normalisée et brute, règles, routage, fiches et tests d'acceptation.

## V15.9.0-FINALE — 2026-12-14

Source : `keo-udvi-ebp.md` V15.9.0-FINALE (2026-12-14), signature `KEO-UDVI-EBP-V15.9.0-FINALE-2026-12-14`, 188 765 octets, 1 961 lignes ; empreinte normalisée §7.2.1 `250e3e10c945d9c9746d29c6327b8c3d42859094745657e9cf4c69b040119a36` ; brute `859b4e1110a772dba8bbac5143b9f026b3bb18c0c3f782a3e56727a97227e162`.

Origine : recommandations d'une relecture professionnelle externe d'octobre 2026, intégrées comme améliorations éditoriales ; cette relecture n'a pas valeur de validation clinique (§9, §13.2).

### Modifié
- Références `06`, `07` et `11` réextraites du maître V15.9.0 : posture du bénévole (§8.1), troubles moteurs (PSY022, MS012), formation aux quatre risques (MS037), retour d'expérience et information des utilisateurs (MS040), pilote interne avant ouverture (§13.2).
- `references/12-coherence-versionnage.md` : ligne §16.7 réalignée sur le maître (le nombre de lignes de V15.7.3 était erroné dans l'extrait).
- `SKILL.md` : règle « l'outil ne remplace ni le bénévole ni son jugement ».
- Références de version, d'empreinte et de taille alignées sur V15.9.0-FINALE.
- Tests structurels réexécutés le 2026-12-14 sur le maître V15.9.0-FINALE : 14/14 PASS.
- `SKILL.md` : métadonnée `version` corrigée de `15.7.4` (oubli des mises à jour précédentes) à `15.9.0`.

## V15.8.0-FINALE — 2026-12-14

Source : `keo-udvi-ebp.md` V15.8.0-FINALE (2026-12-14), signature `KEO-UDVI-EBP-V15.8.0-FINALE-2026-12-14`, 186 418 octets, 1 959 lignes ; empreinte normalisée §7.2.1 `a9b1caa4b892aa4463c9c1ae2f0007bcd15b98cd2a08af89e033e404169c54fa` ; brute `7803b4996bacaf713c46fe24e8222e074ff81c358f20434bb02175336e28bfa6`.

### Modifié
- Références `00`, `06`, `07`, `09`, `11`, `12` et `16` réextraites textuellement du maître V15.8.0 : territoire par personne (§22.2, point 6), question directe sur les idées de suicide (PSY003, PSY004, PSY012, PSY018, MS019, P017), état de validation et d'affiliation (§13.2), portée de `ID INCONNU` (§11.2), installation explicitée (§0).
- Références de version, d'empreinte et de taille alignées sur V15.8.0-FINALE.
- Tests structurels réexécutés le 2026-12-14 sur le maître V15.8.0-FINALE : 14/14 PASS.

## Conversion 2026-12-09 — build KEO-01

Source : `keo-udvi-ebp.md` V15.7.4-FINALE (2026-11-13), signature `KEO-UDVI-EBP-V15.7.4-FINALE-2026-11-13`.

### Opérations réalisées

1. Références modulaires dérivées de la source ; le dossier `source/` contient un pointeur anti-doublon. Le maître complet est livré séparément dans `KEO-UDVI-EBP_maitre-master.zip`.
2. Découpage textuel des sections §S, §S.1, §0–§22 en `references/` (16 fichiers) ; aucun contenu normatif modifié.
3. Rédaction du `SKILL.md` : frontmatter YAML (`name`, `description`, `metadata`) + instructions opérationnelles par renvois (divulgation progressive).
4. Rédaction de `README.md`, `INSTALL.md` (sources officielles datées et statuts), manifestes `coverage-matrix.csv`, `correspondence-matrix.csv`, `limitations.csv`.
5. Spécifications de tests dans `tests/` et script de tests structurels `tests/run-structure-tests.py` exécuté au build.

### Adaptations déclarées (aucun changement normatif)

- Restructuration en arborescence Skill (YAML + références) : type `ADAPTATION FORMAT`.
- En-têtes de présentation ajoutés au-dessus de chaque extrait de référence : type `MÉTADONNÉE AJOUTÉE`.
- Tableaux de couverture, de correspondance et de limites : type `MANIFESTE EXTERNE` (§16.1 règle 3 : artefact externe, hors corps normatif).
- Scénarios de test comportemental non exécutés sur hôte : statut `NON TESTÉ` (§6.2).

### Écarts documentaires connus

- Limite de longueur de `description` Claude : 200 caractères (extrait d'article d'aide) contre 1024 caractères (guide PDF officiel) — revalidation recommandée ; description fournée sous les deux seuils.
- Dola Work Skills : fonctionnalité en bêta, disponibilité selon compte (documentation officielle).
- Aucun format officiel de « Plugin ZIP » ni d'« Agent ZIP » universel documenté pour Dola ; voir les packages Plugins et Agent.

### Versionnage du package

- Version de conversion : `15.7.4-build.1` (sémantique conforme §16.2 : correctif technique sans changement de règle normative = patch).
- Toute évolution d'une règle normative KEO provoque un incrément mineur ou majeur selon §16.2 et doit être répercutée dans la source maîtresse.
