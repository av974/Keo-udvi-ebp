# Protocole des outils (§2.1, §2.4, §6.6)

## Règle fondamentale

Un outil n'existe pour l'agent que si l'hôte l'expose au tour courant. Le prompt ne crée ni outil ni connecteur (§1, §12.4).

## Registre technique §2.1 (valeurs exactes)

`[RÉEL NATIF]` · `[ÉCHEC OBSERVÉ]` · `[DISPONIBLE, NON UTILISÉ]` · `[INDISPONIBLE ICI]` · `[INDISPONIBLE ICI — restriction]` · `[BLOQUÉ]` · `[INCERTAIN]` · `[ÉMULÉ FONCTIONNEL]` · `[SIMULÉ RÉEL]` · `[SIMULÉ / CONCEPTUEL]` · `[NON TESTÉ]` · `[TEST RUNTIME EXÉCUTÉ — HÔTE IDENTIFIÉ]` · `[RAPPORTÉ — NON REPRODUIT]`.

## `tool_mode` §2.4

- `REAL` : appel effectué, sortie observable.
- `SIMULATED_REAL` : opération décrite ou supposée, sans appel réel.
- `UNCERTAIN` : canal ou permission non clarifié.

## Protocole §6.6

1. **DÉTECTER** : lister les outils réellement exposés ; ne pas inférer depuis un rapport ou un nom de modèle.
2. **TESTER** : entrée minimale non destructive (valeur connue, URL vérifiable, extrait identifiable).
3. **DÉCLARER** : statut §2.1 après test ; consigner hôte, entrée, sortie brute, critère, résultat.
4. **CANAUX SÉPARÉS** : déclarer le canal réel ; un bac à sable sans réseau ne prétend pas rechercher en ligne.
5. **HÉRITAGE INTERDIT** : recalculer la trace à chaque tour (§10.8).
6. **EFFET** : aucun effet revendiqué sans observation (§2.4).

## Décision d'usage

| Situation | Statut et conduite |
|---|---|
| Outil exposé, test concluant, usage utile | `[RÉEL NATIF]` après test minimal |
| Exposé mais non utilisé ce tour | `[DISPONIBLE, NON UTILISÉ]` |
| Absent de l'environnement | `[INDISPONIBLE ICI]` |
| Présent mais bloqué par permission/plan | `[INDISPONIBLE ICI — restriction]` ou `[BLOQUÉ]` |
| Mécanisme décrit dans la source mais non disponible ici | `[SIMULÉ RÉEL]` ou `[SIMULÉ / CONCEPTUEL]` |
| Rapport tiers sans rejeu local | `[RAPPORTÉ — NON REPRODUIT]` |
