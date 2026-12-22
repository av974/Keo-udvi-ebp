# 06 — Universel multi-IA · KEO-UDVI-EBP V15.9.1-FINALE

## Objet

Ce dossier rend le cadre KEO-UDVI-EBP **utilisable sur toute IA disposant d'un champ
de texte, d'un message système (`system`) ou d'un espace de fichiers joints** — et non
uniquement sur l'hôte Dola Work. Il ne crée aucune connexion, aucune clé, aucun
connecteur, aucun MCP : il fournit des **textes et des gabarits** que l'humain copie,
colle ou joint lui-même.

## Lecture rapide

| Fichier | Usage |
|---|---|
| `master-prompt-universel.md` | Texte maître générique, à coller dans tout champ d'instructions ou message `system`. |
| `repli-sans-champ.md` | Quand l'interface n'a pas de champ persistant : procédure de repli honnête. |
| `orchestration-multi-ia-honnete.md` | Règles pour faire collaborer plusieurs IA sans inventer un `MULTI_IA_RÉEL`. |
| `matrice-couverture-ia.md` | Les 36 IA nommées : mécanisme, fichier conseillé, statut honnête. |
| `audit/rapport-verification-v5.10.md` | Vérifications locales exécutées le 2026-12-11 (KAT, empreintes, O2–O6). |
| `audit/protocole-v5.10-Campagne_Multi_ia.md` | Protocole d'audit V5.10 (ressource externe jointe, non reproduite modifiée). |
| `audit/prompt-audit-test.md` | Prompt d'audit (115 lignes) + miroir `prompts-audit-test.txt`. |

## Trois règles cardinales (non négociables)

1. **Pas d'hôte unique.** Le texte maître ne suppose ni Dola, ni une extension, ni un
   connecteur. Il dit simplement : « tu appliques la méthode KEO dans les limites de cet
   environnement ».
2. **Pas de persistance inventée.** Un champ sans documentation officielle est marqué
   `NON_VÉRIFIÉ` ; un résultat non exécuté est marqué `[NON TESTÉ]` ; une campagne
   rapportée hors session est marquée `[RAPPORTÉ — NON REPRODUIT]`.
3. **Pas d'outil, de clé ni de certification inventés.** Le package ne contient aucun
   secret ; les gabarits `04-plugins-gabarits/` sont des modèles vierges, pas des
   connecteurs actifs.

## Déploiement type

1. Ouvrir la matrice (`matrice-couverture-ia.md`) et repérer l'IA utilisée.
2. Si un champ existe : coller le fichier conseillé (ou `master-prompt-universel.md`).
3. Si le champ est court : garder l'essentiel dans le champ et joindre les fichiers de
   connaissance depuis `keo-memoire-knowledge-connaissances.zip`, puis le maître extrait depuis
   `KEO-UDVI-EBP_maitre-master.zip` si l'hôte accepte ces pièces.
4. Démarrer une conversation neuve et taper `KEO:ACTIVER` ; consigner la sortie brute
   avant tout `PASS` (§6.2 du maître).
5. Tester un scénario à risque, un scénario professionnel et une question territoriale ;
   ne rien déclarer de réussi sans observation locale.

## Limites honnêtes

- La disponibilité réelle des champs dépend du compte, du forfait et de la version de
  l'interface ; elle change sans préavis.
- Les IA listées `NON_VÉRIFIÉ` ne sont pas « incompatibles » : leur mécanisme n'a
  simplement pas été documenté dans cette session.
- Les revues de campagne (PDF `Synthese_Campagne...`) et les attestations PDF sont des
  pièces externes : leur authenticité cryptographique n'est pas recalculée ici et leur
  résultat n'est pas repris comme preuve locale.
