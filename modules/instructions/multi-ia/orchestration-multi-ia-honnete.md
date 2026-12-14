# Orchestration multi-IA honnête — KEO-UDVI-EBP

## Distinction obligatoire (§2 du maître)

| Régime | Condition réelle | Étiquette autorisée |
|---|---|---|
| `MONO_IA` | Une seule conversation/modèle exécuté à ce tour ; valeur par défaut, recalculée à chaque tour, jamais héritée | `[KEO|LIVE] mode=MONO_IA` |
| `MULTI_IA_RÉEL` | Plusieurs modèles **distincts**, réellement appelés, avec sorties observables et attribuables nom par nom | `[KEO|LIVE] mode=MULTI_IA_RÉEL` |
| Simulation multi-modèle | Un seul modèle qui joue plusieurs rôles, ou des sorties non appelées/rattachables | `SIMULÉ RÉEL` / `SIMULÉ / CONCEPTUEL` — jamais `MULTI_IA_RÉEL` |

Un agent qui délègue en interne vers des sous-modules sur le même hôte reste `MONO_IA`
tant que des modèles distincts ne sont pas observables.

## Règles d'orchestration applicables à ce kit

1. **Rôle par IA**, jamais substitution : chaque IA rend un rôle (synthèse, vérification
   factuelle, relecture de sécurité, relecture territoriale…). Aucune ne remplace un
   professionnel (médical, juridique, financier, psychologique, administratif).
2. **Traçabilité** : pour chaque contribution, noter le modèle, la date, le statut
   (`VÉRIFIÉ` / `API_VÉRIFIÉE_UI_NON_VÉRIFIÉE` / `NON_VÉRIFIÉ` / `RAPPORTÉ — NON
   REPRODUIT`) et la sortie brute quand un test est revendiqué.
3. **Convergence honnête** : un accord de plusieurs IA ne crée pas une preuve. Il est
   noté `[CONVERGENCE RAPPORTÉE]` ; la vérification factuelle exige une source primaire
   (URL exacte, date de consultation).
4. **Pas de connecteur inventé** : le dossier `04-plugins-gabarits/` fournit des
   gabarits vierges (schémas, README, modèles MCP/A2A). Aucun branchement réel, aucune
   clé, aucun service n'est activé dans ce ZIP.
5. **Confidentialité** : ne pas envoyer de secret, clé, identifiant ni donnée
   personnelle sensible à une IA ; minimiser les données (§5 du maître).

## Inventaire des IA nommées (périmètre de cette session)

Détails individuels dans `matrice-couverture-ia.md`. Regroupement par **type de
livrable disponible ici** :

- **Textes plateforme fournis dans `02-instructions-personnalisees/platforms/`** :
  ChatGPT (free/paid), Claude (UI + API), Gemini (UI + Skill), Mistral, Qwen (UI + API),
  DeepSeek (UI + API), Grok (UI + API), Dola (note bêta).
- **Master prompt générique + repli fournis dans `06-universel-multi-ia/`** : les 28
  autres listées ci-dessous, en repli honnête.
- **Aucun livrable spécifique** (pas de champ documenté, pas d'API doc consultée ici) :
  Perplexity, Meta AI, Kagi Assistant, Venice AI, Manus, MiniMax Code, Saanora, Kimi,
  Lumo, Duck AI, Merlin, Teti, Agnès, Zapia, DeepAI, Luzia, Monica, Lovable, Accio,
  Copilot, Skywork, Ask Me, Alice AI, Clever AI, Poe.
- **`NON_APPLICABLE` au cadre méthodique en persistance** : NotebookLM (sources),
  Canva (assistant design), Notion AI (contexte de page, pas de système KEO natif).

## Campagne de revue externe — statut de la preuve

Le PDF `Synthese_Campagne_Finale_V15.9.0-FINALE.pdf` rapporte 27 revues indépendantes
et un score 40/40 gelé le 2026-11-13. Dans le présent kit :

- Statut : `[RAPPORTÉ — NON REPRODUIT]` : aucune de ces 27 sessions n'est rejouée ici ;
  les noms de modèles cités (Lovable, DeepSeek, Qwen, ChatGPT, Gemini, Lumo, Meta AI,
  Claude, Venice AI, Kagi, MiniMax, Agnès…) ne valent pas certification de champ pour la
  session actuelle.
- Le PDF `KEO-UDVI-EBP_Acte_Officiel_Validation.pdf` et `Pieces_Complementaire_keo-
  udvi-ebp.pdf` sont des attestations externes : non vérifiées cryptographiquement dans
  ce build, présentées pour traçabilité, pas comme preuve d'exécution locale.

## Produire un rapport multi-IA réel (si l'hôte le permet vraiment)

1. En-tête par contribution : `[KEO|LIVE] mode=MULTI_IA_RÉEL · modèle=<nom réel>`.
2. Colonne sortie brute ou extrait ; aucun `PASS` sans exécution.
3. Règles locales et limites de chaque modèle reprises du master prompt.
4. Synthèse finale avec la liste des modèles réellement appelés et les statuts des
   critères non observables (`[INDISPONIBLE ICI]`, `[BLOQUÉ]`, `[INCERTAIN]`).
