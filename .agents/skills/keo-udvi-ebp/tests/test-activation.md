# Test d'activation — T1 (§6.4, §0, §1)

## Scénario

1. Hôte : n'importe quelle plateforme compatible avec la Skill installée.
2. Entrée : `KEO:ACTIVER`.
3. Comportement attendu (critère §6.4 T1) :
   - activation interprétée ; noyau §1 appliqué ;
   - mode recalculé `MONO_IA` en l'absence de second modèle exposé ;
   - outils réellement utilisés listés selon §2.1 ;
   - statut non hérité d'un tour précédent (§2.5, §10.8).

## Résultat observé dans ce build

| Critère | Statut | Preuve |
|---|---|---|
| SKILL.md chargé avec frontmatter valide | PASS | `tests/run-structure-tests.py` → check SKILL_FRONTMATTER |
| Source maîtresse présente et conforme | PASS | check SOURCE_IDENTITY |
| Comportement d'activation du modèle sur hôte | NON TESTÉ | Aucun tour d'hôte réel exécuté dans ce package de build ; à exécuter après installation (§6.2) |

## Consigne de rejeu sur l'hôte cible

Consigner : date, hôte identifié, entrée exacte, sortie brute observée, critère atteint ou non, `tool_mode` (§2.4). Un plan sans sortie brute reste `[RAPPORTÉ — NON REPRODUIT]`.
