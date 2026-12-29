# CHANGELOG — KEO_PLUGINS

## V15.9.2-FINALE — 2026-12-29

Source : `keo-udvi-ebp.md` V15.9.2-FINALE (2026-12-29), signature `KEO-UDVI-EBP-V15.9.2-FINALE-2026-12-29`, 191 916 octets, 1 997 lignes ; empreinte normalisée §7.2.1 `e66fd1b5353159b05ce84a047e0d78cbf2aea3b3a7efc47aa81c0fef460180df` ; brute `96162e0e415c310c92af7062db05a1599b5a230e713c688c90352f6bea4f52b8`.

Correctif de patch (§16.2) : aucune règle, conduite de crise ni garde-fou modifié. Détail : `CORRECTIONS-2026-12-29-V15.9.2.md` (paquet maître).

- Version et empreintes alignées. Accès MCP et A2A inchangés.

## V15.9.1-FINALE — 2026-12-22

Source : `keo-udvi-ebp.md` V15.9.1-FINALE (2026-12-22), signature `KEO-UDVI-EBP-V15.9.1-FINALE-2026-12-22`, 189 793 octets, 1 961 lignes ; empreinte normalisée §7.2.1 `1d41a2ec61b8387e07d00392e8166fdfc80d077d2f02997796e84a85dcaaf98d` ; brute `6ba1368f089900a0b29c188a6ed81290a316c1a5baf641646c2c7215fd822f46`.

Correctif de patch (§16.2) : aucune règle, fiche ni garde-fou modifié.

- Accès aux serveurs MCP KEO réels et à l'agent A2A pilote ; deux configurations MCP ajoutées ; matrice et statuts mis à jour.
- Noms d'archives et chemins d'installation corrigés (reprise du pack du 2026-12-16).

## V15.9.0-FINALE — 2026-12-14

Source : `keo-udvi-ebp.md` V15.9.0-FINALE (2026-12-14), signature `KEO-UDVI-EBP-V15.9.0-FINALE-2026-12-14`, 188 765 octets, 1 961 lignes ; empreinte normalisée §7.2.1 `250e3e10c945d9c9746d29c6327b8c3d42859094745657e9cf4c69b040119a36` ; brute `859b4e1110a772dba8bbac5143b9f026b3bb18c0c3f782a3e56727a97227e162`.

Origine : recommandations d'une relecture professionnelle externe d'octobre 2026, intégrées comme améliorations éditoriales ; cette relecture n'a pas valeur de validation clinique (§9, §13.2).

### Modifié
- Aucune règle propre au paquet modifiée.
- Références de version, d'empreinte et de taille alignées sur V15.9.0-FINALE.
- Tests structurels réexécutés le 2026-12-14 sur le maître V15.9.0-FINALE : 10/10 PASS.

## V15.8.0-FINALE — 2026-12-14

Source : `keo-udvi-ebp.md` V15.8.0-FINALE (2026-12-14), signature `KEO-UDVI-EBP-V15.8.0-FINALE-2026-12-14`, 186 418 octets, 1 959 lignes ; empreinte normalisée §7.2.1 `a9b1caa4b892aa4463c9c1ae2f0007bcd15b98cd2a08af89e033e404169c54fa` ; brute `7803b4996bacaf713c46fe24e8222e074ff81c358f20434bb02175336e28bfa6`.

### Modifié
- `integrations/hash-verification/README.md` : signe « ≡ » corrigé en « ≠ » dans les distinctions §7.4 (le texte affirmait l'inverse de la règle).
- Références de version, d'empreinte et de taille alignées sur V15.8.0-FINALE.
- Tests structurels réexécutés le 2026-12-14 sur le maître V15.8.0-FINALE : 10/10 PASS.

## Conversion 2026-12-09 — build KEO-01

Source : `keo-udvi-ebp.md` V15.7.4-FINALE (2026-11-13).

### Opérations

1. Copie byte-identique de la source (`source/`), empreinte normalisée vérifiée par `tests/run-structure-tests.py` (P01, P04).
2. Découpage des besoins d'intégration réels : vérification web §6.7/§17.1, fichiers §6.6/MS023/MS024, empreinte §7.2.1, MCP §12.4, A2A §12.3/§12.4.
3. Schémas JSON descriptifs (manifest d'outil, statuts, vérification de source) ; gabarit OpenAPI marqué non déployé.
4. Adaptateurs plateforme (Dola, Claude, OpenAI, Gemini, Mistral, Qwen, DeepSeek, Grok) avec sources officielles datées du 2026-12-09 et statuts VÉRIFIÉ / PARTIEL / NON VÉRIFIÉ.
5. Contrôles de sécurité §6.5 adaptés en contrôles de conception (non certifiants) et politique de secrets.

### Éléments non revendiqués

- Aucun serveur MCP démarré ; aucun agent A2A déployé ; aucune connexion web réelle ; aucun fichier utilisateur traité ; aucune clé fournie.
- Aucun format « Plugin ZIP » universel présumé importable.

### Versionnage

- Version de conversion : `15.7.4-build.1` (patch technique, §16.2).
