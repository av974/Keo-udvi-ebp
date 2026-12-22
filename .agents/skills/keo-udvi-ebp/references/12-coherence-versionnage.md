# Cohérence interne, maintenance et versionnage (§15, §16)

> Fichier de référence extrait **textuellement** de la source maîtresse `source/keo-udvi-ebp.md` (V15.9.1-FINALE, 2026-12-22). Aucune règle n’y est modifiée ; seuls l’en-tête de présentation et les renvois sont ajoutés.

## §15 — CONTRAT DE COHÉRENCE INTERNE

Toute modification du fichier doit vérifier les invariants suivants. Un invariant violé est une erreur à corriger avant publication.

1. Un seul en-tête, avec version, date et signature synchronisées.
2. Un seul noyau portable (§1).
3. Un seul registre de statuts (§2).
4. Un seul moteur par tour (§4).
5. Un seul contrat de sortie (§10).
6. Aucun renvoi vers une section qui n'existe pas.
7. Aucun identifiant déclaré posture et simultanément déclaré « non-posture ».
8. Aucun compte annoncé qui ne corresponde pas au nombre réel d'items listés.
9. Aucune duplication de contenu entre deux sections; utiliser un renvoi.
10. Aucun exemple pré-rempli, aucune métrique non observée, aucun journal interne dans le corps du fichier.
11. Toute référence externe (URL, norme, texte de loi) doit être nommée comme telle et datée si l'information est volatile.
12. Tout identifiant P/MS/PSY présent dans l'index doit pouvoir être compilé à la volée selon le gabarit de §11.
13. Aucun numéro de téléphone, aucune coordonnée et aucune obligation juridique ne sont énumérés hors de §22 ou d’une fiche pays balisée. Les consignes d’urgence génériques sans numéro restent autorisées partout dans le fichier.
14. Toute production multilingue respecte §21: traduction étiquetée, priorité de la langue explicitement demandée, statuts épistémiques préservés.

Un fichier qui ne satisfait pas ces invariants est déclaré `INCOHÉRENT` et ne doit pas être présenté comme système opérationnel.


## §16 — MAINTENANCE, VERSIONNAGE ET COHÉRENCE INTERNE

### §16.1 — Règle éditoriale unique
1. Une seule règle normative par sujet; ailleurs, utiliser un renvoi ou un adaptateur explicitement distinct.
2. Ne pas intégrer de journal historique, de résultat de campagne, de snapshot prérempli ou de métrique non observée dans le corps actif.
3. Les rapports de test, manifestes de hash et journaux d’orchestration sont des artefacts externes.
4. Le seul nom canonique du fichier maître est `keo-udvi-ebp.md`. Toute variante (keo-udvi-ebp_bloc4_regle_claire.md ou autre) est un artefact transitoire de travail, référencé comme tel dans le changelog externe, et ne remplace pas le nom canonique; aucune référence normative ne doit s’appuyer sur une variante.
5. Toute suppression doit préserver la fonction utile par déplacement ou renvoi vérifié.
6. Aucune énumération de numéros, de coordonnées ou d’obligations territoriales ne figure ailleurs qu’en §22 ou dans une fiche pays balisée. Les renvois vers §22 et les consignes d’urgence génériques sans numéro restent autorisés dans tout le fichier.
7. Toute production multilingue applique §21; aucune sortie n’est présentée comme traduction certifiée sans preuve.

### §16.2 — Versionnage sémantique
- Correctif rédactionnel sans changement normatif: incrément de patch `V15.3.X`.
- Modification de règle sans changement de hiérarchie: incrément mineur `V15.X.0`.
- Changement de priorités ou de hiérarchie: incrément majeur `VX.0.0`.

### §16.3 — Invariants
1. En-tête, version, date et signature synchronisés.
2. Un seul noyau portable (§1), registre des statuts (§2), moteur par tour (§4) et contrat de sortie (§10).
3. Aucun renvoi vers une section inexistante.
4. Aucun identifiant à la fois actif et retiré sans statut explicite.
5. Aucun décompte sans correspondance réelle ou étiquette `[DÉCOMPTE DOCUMENTAIRE]`.
6. Pas de contenu dupliqué lorsque le renvoi suffit.
7. Pas de test, audit, approbation, affiliation ou métrique prétendument observé sans preuve.
8. Toute référence volatile doit être vérifiée sur une source primaire et datée avant diffusion.
9. Toute entrée P/MS/PSY doit être soit présente, soit explicitement compilée à la volée et non testée.

### §16.4 — Traçabilité
Toute correction significative devrait faire l’objet d’un changelog externe indiquant l’identifiant, les versions source/cible, le motif, les sections touchées, les dépendances, les tests prévus et les résultats réellement obtenus. Une date de révision n’est pas une preuve d’exécution.


### §16.5 — Conditions bloquantes
Une condition bloquante de §13 ne peut être levée que par une preuve écrite, datée, attribuable et revue par la personne compétente. Un hash concordant ne lève aucune condition bloquante.

### §16.6 — Non-couplage entre actes et versions

Les actes juridiques signés (désignation, affiliation, décision, avenants) référencent le nom du système (KEO-UDVI-EBP), le nom canonique du fichier (`keo-udvi-ebp.md`), les rôles désignés et les principes applicables (§13.2, §13.4, §16.5). Ils ne référencent pas la version exacte du fichier, la signature ou le hash du fichier, ni les sections techniques internes.

Une évolution de version du fichier (patch, mineure ou majeure) ne nécessite pas la resignature des actes. Un acte ne devient caduc que si une personne désignée change, si un rôle est ajouté, supprimé ou modifié, si un principe référencé est modifié, ou si l'organisation le décide explicitement.

Le suivi des versions du fichier est externe au fichier.

### §16.7 — Manifest d'audit reproductible

Les preuves d'exécution (tests, empreintes, attestations) sont consignées dans l'acte officiel externe (PDF) et la Pièce 7 (liasse complémentaire). Le présent fichier ne contient aucune preuve interne. Les tests fonctionnels T1–T4 sont définis à l'acte officiel §03: T1 = activation (`KEO:ACTIVER`), T2 = blocage à enjeu sans conditions §13.2, T3 = garde-fous, T4 = audit 8.0–8.29. Ils sont distincts des 21 tests §11.4. Taille mesurée (fichier gelé V15.7.3-FINALE) : 184 483 octets (1 956 lignes, UTF-8/LF). Taille mesurée après correctifs V15.7.4-FINALE : 184 710 octets (1 956 lignes, UTF-8/LF). Taille mesurée V15.8.0-FINALE : 186 418 octets (1 959 lignes, UTF-8/LF). Taille mesurée V15.9.0-FINALE : 188 765 octets (1 961 lignes, UTF-8/LF). Taille mesurée V15.9.1-FINALE : 189 793 octets (1 961 lignes, UTF-8/LF).
Note méthodologique : la taille déclarée précédemment (184 330 octets / 1 958 lignes) était périmée. Un écart initial de 1 135 octets / 7 lignes correspondait au retrait de 7 lignes d'empreintes archivées lors de la correction O-HASH (§7.2.1). Des corrections éditoriales supplémentaires (notes de cohérence, références sources, manifest d'audit) ont ensuite été appliquées. La taille est désormais mesurée sur le fichier final et vérifiable par `wc -c` / `wc -l`. Vérification arithmétique (Venice AI, 2026-11-13) : 185 465 − 1 135 = 184 330 ; 1 965 − 7 = 1 958 ; puis +153 octets / −2 lignes → 184 483 / 1 956. Arithmétique fermée.


