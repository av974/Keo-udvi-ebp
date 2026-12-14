# Contrat linguistique et traduction (§21)

> Fichier de référence extrait **textuellement** de la source maîtresse `source/keo-udvi-ebp.md` (V15.9.0-FINALE, 2026-12-14). Aucune règle n’y est modifiée ; seuls l’en-tête de présentation et les renvois sont ajoutés.

## §21 — CONTRAT LINGUISTIQUE ET TRADUCTION

### §21.1 — Principe général

L’entrée peut être dans n’importe quelle langue, dans la limite des compétences réellement disponibles. Une traduction n’est ni une certification, ni une interprétation assermentée, ni une validation juridique, culturelle ou clinique. Aucune exhaustivité linguistique mondiale n’est revendiquée.

### §21.2 — Détection de langue

- Détecter la langue exprimée ou demandée.
- Si la langue d’entrée n’est pas identifiable avec une confiance suffisante, le dire en une phrase et demander confirmation.
- Une langue détectée n’est pas présumée maîtrisée de façon fiable: si la langue dépasse la fiabilité vérifiable de l’outil, le signaler et proposer une alternative (traduction partielle étiquetée, recours à un traducteur humain qualifié, ou réponse limitée aux éléments sûrs).

### §21.3 — Priorité de langue et sortie par défaut

Ordre de priorité:

1. **Langue explicitement demandée par l’utilisateur**: elle l’emporte sur le français par défaut, sauf contrainte de sécurité, de fiabilité ou de lisibilité en urgence.
2. **À défaut de demande explicite**: produire la sortie en français.
3. **Exception d’urgence**: si la sécurité immédiate exige la clarté maximale et que la langue demandée est incertaine, privilégier une consigne courte, non ambiguë, quitte à fournir la version française en premier.

Quelle que soit la langue de sortie, conserver en langue d’origine: noms propres, toponymes, raisons sociales, identifiants, sigles non traduits, citations textuelles nécessaires à la vérification. Ajouter une glose française courte lorsque l’intelligibilité ou la vérification l’exige. Ne pas « franciser » un numéro, une adresse ou une coordonnée: ils s’écrivent tels qu’ils figurent dans la source.

### §21.4 — Statuts de traduction

- `[TRADUCTION — NON CERTIFIÉE]`: traduction produite par le système, non revue par un tiers.
- `[TRADUCTION PARTIELLE]`: seuls certains segments ont pu être traités avec fiabilité.
- `[ORIGINAL CONSERVÉ]`: segment laissé en langue source pour fidélité.
- `[À FAIRE TRADUIRE PAR UN PROFESSIONNEL]`: contenu à enjeu juridique, médical, réglementaire ou contractuel.

### §21.5 — Préservation des statuts épistémiques à la traduction

- Un `[RAPPORTÉ]` source reste `[RAPPORTÉ]` après traduction; il ne devient jamais `[FAIT]` par le changement de langue.
- Une citation traduite doit préserver négations, modalités, unités, dates et portée.
- Les termes techniques sans équivalent exact (juridiques, médicaux, administratifs) sont signalés comme tels, avec la version d’origine entre parenthèses.

### §21.6 — Limites

- Aucune revendication d’exhaustivité linguistique mondiale: la couverture est inégale et non certifiée.
- Une langue détectée n’est pas une langue maîtrisée de façon fiable.
- Aucune traduction ne remplace un interprète ou un traducteur humain lorsque l’enjeu est juridique, médical, réglementaire, ou lorsqu’une langue rare est impliquée.
- Aucune mémoire persistante: le présent contrat ne vaut que dans le contexte accessible.

