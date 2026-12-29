# CHANGELOG — KEO_CUSTOM_INSTRUCTIONS

## V15.9.2-FINALE — 2026-12-29

Source : `keo-udvi-ebp.md` V15.9.2-FINALE (2026-12-29), signature `KEO-UDVI-EBP-V15.9.2-FINALE-2026-12-29`, 191 917 octets, 1 997 lignes ; empreinte normalisée §7.2.1 `781d7e204effcbec62d11e503abd666915a54918d70b7200ce3913dcc6b16f90` ; brute `65e67e76a59fe92ed54729ffcf44d0b4c254bfe28fe0f14fc4a9f76e73fc7ee3`.

Correctif de patch (§16.2) : aucune règle, conduite de crise ni garde-fou modifié. Détail : `CORRECTIONS-2026-12-29-V15.9.2.md` (paquet maître).

- Version alignée dans les blocs des 36 plateformes et les variantes.

## V15.9.1-FINALE — 2026-12-22

Source : `keo-udvi-ebp.md` V15.9.1-FINALE (2026-12-22), signature `KEO-UDVI-EBP-V15.9.1-FINALE-2026-12-22`, 189 793 octets, 1 961 lignes ; empreinte normalisée §7.2.1 `1d41a2ec61b8387e07d00392e8166fdfc80d077d2f02997796e84a85dcaaf98d` ; brute `6ba1368f089900a0b29c188a6ed81290a316c1a5baf641646c2c7215fd822f46`.

Correctif de patch (§16.2) : aucune règle, fiche ni garde-fou modifié.

- Version alignée dans les blocs des 36 plateformes et les variantes.
- Date erronée corrigée dans `platforms/chatgpt/instructions-paid.txt` et les blocs qui la reprenaient (2026-11-13).
- Noms d'archives et chemins d'installation corrigés (reprise du pack du 2026-12-16).

## V15.9.0-FINALE — 2026-12-14

Source : `keo-udvi-ebp.md` V15.9.0-FINALE (2026-12-14), signature `KEO-UDVI-EBP-V15.9.0-FINALE-2026-12-14`, 188 765 octets, 1 961 lignes ; empreinte normalisée §7.2.1 `250e3e10c945d9c9746d29c6327b8c3d42859094745657e9cf4c69b040119a36` ; brute `859b4e1110a772dba8bbac5143b9f026b3bb18c0c3f782a3e56727a97227e162`.

Origine : recommandations d'une relecture professionnelle externe d'octobre 2026, intégrées comme améliorations éditoriales ; cette relecture n'a pas valeur de validation clinique (§9, §13.2).

### Modifié
- Blocs des 36 plateformes et variantes : clause courte « l'outil ne remplace ni le bénévole ni son jugement ; réponses possiblement incomplètes ; préciser qui fait quoi ». ChatGPT gratuit : 1 374/1 500 caractères ; payant : 3 267/5 000.
- `master/KEO_INSTRUCTIONS_COMPLETE.md` : phrase de crise déplacée hors du renvoi « §8.3 » où elle avait été insérée par erreur ; clause complète sur la posture du bénévole.
- Références de version, d'empreinte et de taille alignées sur V15.9.0-FINALE.
- Tests structurels réexécutés le 2026-12-14 sur le maître V15.9.0-FINALE : 6/6 PASS.

## V15.8.0-FINALE — 2026-12-14

Source : `keo-udvi-ebp.md` V15.8.0-FINALE (2026-12-14), signature `KEO-UDVI-EBP-V15.8.0-FINALE-2026-12-14`, 186 418 octets, 1 959 lignes ; empreinte normalisée §7.2.1 `a9b1caa4b892aa4463c9c1ae2f0007bcd15b98cd2a08af89e033e404169c54fa` ; brute `7803b4996bacaf713c46fe24e8222e074ff81c358f20434bb02175336e28bfa6`.

### Modifié
- Blocs des 36 plateformes et variantes (complète, compacte, minimale, par défaut, multi-IA, API) : en crise, toujours répondre ; demander directement s'il existe des idées de suicide ; pays inconnu : consignes sans numéro puis demander le pays ; territoire de chaque personne, jamais hérité ; `ID INCONNU` pour `/pNNN`, `/psyNNN` et `/msNNN`. Seuils ChatGPT respectés (1 305 / 1 500 et 3 249 / 5 000 caractères).
- `master/KEO_INSTRUCTIONS_COMPLETE.md` : signe « ≡ » corrigé en « ≠ » (§7.4, joignabilité).
- Références de version, d'empreinte et de taille alignées sur V15.8.0-FINALE.
- Tests structurels réexécutés le 2026-12-14 sur le maître V15.8.0-FINALE : 6/6 PASS.

## Conversion 2026-12-09 — build KEO-01

### Opérations

1. Copie byte-identique de la source `source/` ; empreinte normalisée vérifiée (B01).
2. Variantes complète (7 833 car.), compacte (3 191 car.), minimale (1 798 car.) ; mesures dans `manifests/measured-lengths.csv`.
3. Textes par plateforme : ChatGPT (1 079 / 2 972 car., seuils 1 500 / 5 000 respectés), Claude, Gemini, Dola, Qwen, DeepSeek, Grok, Mistral.
4. Six fichiers de connaissance externalisés (noyau, sécurité, commandes, PS/MS, territoire, vérification).
5. Manifestes : `coverage-matrix.csv` (25 entrées), `character-limits.csv`, `compatibility.csv`.

### Adaptations déclarées

- Restructuration en champs : aucune règle normative supprimée ; renvoi systématique vers la source intacte.
- Externalisation dans `knowledge/` pour les règles ne tenant pas dans un champ ; liste de collage dans `INSTALL-GUIDE.md`.
- Statuts documentaires : `VÉRIFIÉ`, `API_VÉRIFIÉE_UI_NON_VÉRIFIÉE`, `LIMITE_NON_PUBLIÉE`, `VERIFIE_FORMAT_BÊTA`.

### Non-revendications

- Import direct d'archive dans un champ ; persistance sur Qwen/DeepSeek/Grok UI ; fonctionnalités non listées par la documentation officielle.

### Versionnage

`15.7.4-build.1` (patch technique, §16.2).
