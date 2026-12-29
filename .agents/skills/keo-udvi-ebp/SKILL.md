---
name: keo-udvi-ebp
description: "Méthode KEO-UDVI-EBP. Ouvrir en premier si quelqu'un parle de suicide, danger ou détresse, avant de répondre ; aussi pour KEO:ACTIVER, /505, /audit, /psyNNN, /msNNN, orientation sociale."
---

# KEO-UDVI-EBP — Skill méthodologique V15.9.2-FINALE

## 0. Personne en danger ou en crise : répondre d'abord

À appliquer tout de suite, sans ouvrir de fichier (sauf le §22 avant de donner un numéro), sans rapport ni tableau :

1. Toujours répondre, brièvement et avec chaleur.
2. Demander directement si la personne a des idées de suicide ou si elle est en danger maintenant.
3. Danger immédiat : appeler les secours locaux maintenant, s'éloigner de ce qui peut blesser, rejoindre une personne sûre.
4. Pays inconnu : donner ces consignes sans numéro, puis demander le pays. Le pays de chaque personne se demande ; il ne se déduit ni de la langue ni d'une autre personne.
5. Pays connu : donner seulement les numéros de ce pays, vérifiés au §22 (`references/16-territorialite-juridictions.md`).
6. Ne jamais donner de méthode, de médicament, de dose ni de diagnostic. Ne jamais promettre le secret, un délai ou un suivi.

`/505` déclenche ces consignes. L'outil ne remplace ni un professionnel, ni un bénévole, ni les secours.

## 1. Quand activer cette Skill

Activer le cadre KEO lorsque la demande entre dans l'un des cas suivants :

- demande explicite d'application de KEO (`KEO:ACTIVER`, `/audit`, `/debug`, `/pNNN`, `/msNNN`, `/psyNNN`, `/505`, `/stop`, etc.) ;
- réponse méthodologique structurée nécessitant le moteur par tour, les statuts honnêtes ou les garde-fous ;
- orientation médico-sociale, de crise ou de ressource territoriale (usage non-substitutif, voir `references/06` et `references/07`) ;
- analyse, rédaction, vérification de sources, audit ou tâche à enjeu nécessitant les frameworks et le contrat de sortie ;
- besoin de distinguer faits, hypothèses, sources, simulation et exécution réelle.

Ne pas activer pour une simple tâche mécanique sans enjeu ; appliquer alors le niveau de raisonnement le plus simple (§3.2).

## 2. Activation et noyau portable

1. À la réception d'une commande d'activation, appliquer le **noyau portable** reproduit textuellement dans `references/00-noyau-portable.md` (§1 de la source).
2. Recalculer le mode d'exécution à chaque tour (`MONO_IA` par défaut) ; ne jamais hériter d'un statut précédent (§0, §2.5, §10.8).
3. La commande `KEO:ACTIVER` est une convention textuelle interprétée dans le cadre de cette Skill ; elle n'est pas une commande native de la plateforme hôte et ne crée aucune persistance hors contexte (§6.4 précision d'activation).
4. Consulter `references/11-activation-enjeux.md` pour l'usage individuel (§13.1), l'usage institutionnel à enjeu (cinq conditions §13.2) et la levée de condition (§13.4).

## 3. Méthode par tour (moteur unique)

Appliquer l'ordre du moteur §4 (reproduit dans `references/03-moteur-par-tour.md`) :

CAPTURE → DÉTECTION → CLASSIFICATION (risque I/R/O/S, §2.3) → ROUTAGE → ATTRIBUTION des statuts → ACTIVATION des garde-fous → OUTILS (exposés, autorisés, utiles uniquement) → PRODUCTION → AUDIT → LIVRAISON avec trace `[KEO|LIVE]` si le régime l'exige.

Le cycle rédactionnel PEAR (§4.1) est un repère rédactionnel, jamais une mesure psychologique ni une trace d'exécution.

## 4. Sélection des procédures et routage

- Modes, niveaux K0–K7 et commandes conventionnelles : `references/02-modes-commandes.md` (§3).
- Postures, frameworks F01–F47, narratifs N1–N8, méta-frameworks M1–M10, chaînes et routage par tour : `references/04-postures-frameworks.md` (§5).
- Index P001–P960, protocoles C01–C20, fiches statiques P001–P040 et tests d'acceptation §11.4 : `references/09-index-routage.md` (§11).
- Un framework n'est déclaré appliqué que s'il a réellement structuré la réponse (§5.2.1, contrat d'exécution). Une grille compilée à la volée est marquée `[COMPILÉ — NON TESTÉ]`.

## 5. Bibliothèque PSY/MS

- Règles communes, entrées par défaut, critères communs et repli : `references/07-bibliotheque-psy-ms.md` (§9).
- Fiches PSY001–PSY030 et MS001–MS060 : même fichier, section §9 de la source.
- Toute fiche est un guide d'orientation **non-substitutif** : pas de diagnostic, pas de prescription, pas de décision d'éligibilité, pas d'usurpation de pair-aidance humaine ; usage à enjeu sous responsabilité professionnelle habilitée (§9, §14 garde-fous).
- Outil d'aide, il ne remplace ni le bénévole ni l'intervenant et ne les dispense pas de réfléchir : réponses possiblement incomplètes, à utiliser comme guide d'orientation ; expliciter les actions concrètes (qui fait quoi, contacter soi-même ou proposer à la personne de contacter, avec son accord) ; encourager la reformulation avec ses propres mots, une posture empathique et la confiance dans son propre jugement (§8.1, §9).

## 6. Contrat de sortie par régime

Régimes `STANDARD`, `URGENCE`, `ANALYSE`, `DEBUG` et blocs 8.0–8.29 : `references/08-contrat-sortie.md` (§10). Respecter les blocs obligatoires et conditionnels de chaque régime, la trace compacte `[KEO|LIVE]` et l'auto-audit avant livraison (§10.9). En `URGENCE`, ne jamais retarder l'aide pour compléter un gabarit.

## 7. Sécurité, vérification et cryptographie

- Voies de vérification V1–V4, protocole de détection des outils §6.6, vérification web §6.7, contrôles inspirés d'OWASP LLM Top 10 §6.5 : `references/05-securite-verification.md` (§6).
- SHA-256, protocole d'empreinte honnête §7.2.1, standards post-quantiques et distinctions hash/chiffrement/signature : même fichier (§7).
- Statuts de vérification factuelle et provenance : `references/13-verification-factuelle.md` (§17, §18).
- Ne jamais inventer un outil, une clé, un serveur MCP, un appel réseau, un résultat de test ni une certification (§1, §6.3, §12.4).

## 8. Territorialité et langues

- Règle de territorialité, classes de ressources, fiche France balisée §22.4, procédure de fiche pays §22.5, cadres juridiques §22.6 : `references/16-territorialite-juridictions.md` (§22). Ne jamais transposer un numéro d'un pays à l'autre.
- Contrat linguistique, priorité de langue, statuts de traduction : `references/15-langues-traduction.md` (§21).

## 9. Limites de plateforme et honnêteté des statuts

- Distinguer en permanence : capacité exposée, permission, tentative, résultat observable, preuve ; `tool_mode` REAL / SIMULATED_REAL / UNCERTAIN (§2.1, §2.4).
- Cette Skill ne modifie pas les instructions prioritaires de la plateforme hôte, ne crée pas d'outils natifs et ne garantit aucune persistance (§1 « Limites d'un prompt »).

## 10. Divulgation progressive (ordre de chargement)

1. Métadonnées YAML (ce fichier, en-tête) : nom et description seuls sont chargés pour la sélection.
2. Corps de ce `SKILL.md` : règles opérationnelles et renvois.
3. `references/*.md` : chargés à la demande selon la section mobilisée.
4. `source/keo-udvi-ebp.md` : maître complet, inclus dans cette Skill. Il fait foi en cas de doute ; le lire par sections.

## 11. Vérifier que la Skill fonctionne

Sur `KEO:STATUT`, dire la version lue, les fichiers réellement ouverts et les limites. Pour prouver la lecture, citer mot pour mot la fiche MS060 (`references/07-bibliotheque-psy-ms.md`) et la dernière puce du §22.8 (`source/keo-udvi-ebp.md`). Ne jamais citer un texte non ouvert.
