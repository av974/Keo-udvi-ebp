# KEO_SKILL — Compétence KEO-UDVI-EBP (V15.9.0-FINALE)

## Objet

Package autonome transformant le système de prompts normatif `keo-udvi-ebp.md` en **compétence (Skill) modulaire et réutilisable**, au format `SKILL.md` avec divulgation progressive, références découpées, tests et manifestes de traçabilité.

Ce package est l'un des quatre livrables de la conversion intégrale KEO :

| Package | Rôle réel |
|---|---|
| `KEO_SKILL.zip` | Compétence réutilisable et modulaire (Skill) |
| `KEO_PLUGINS.zip` | Intégrations, connecteurs et schémas techniques (aucun outil inventé) |
| `KEO_AGENT.zip` | Agent : instructions système, politiques, workflows, commandes, orchestration |
| `KEO_CUSTOM_INSTRUCTIONS.zip` | Textes adaptés aux champs d'instructions personnalisées des plateformes |

## Source normative

- Fichier : `source/keo-udvi-ebp.md` (copie **byte-identique** de la source maîtresse, intacte)
- Version : V15.9.0-FINALE — Date : 2026-12-14
- Signature : `KEO-UDVI-EBP-V15.9.0-FINALE-2026-12-14`
- SHA-256 normalisé (méthode §7.2.1, ligne `**SHA-256:**` exclue) : `250e3e10c945d9c9746d29c6327b8c3d42859094745657e9cf4c69b040119a36`
- SHA-256 brut du fichier complet : voir `MANIFEST.md` (calculé lors du build)
- Taille : 188 765 octets, 1 961 lignes (UTF-8/LF), conforme à §16.7.

## Architecture

```
KEO_SKILL/
├── SKILL.md                 # Métadonnées YAML + instructions opérationnelles (entrée de la Skill)
├── README.md                # Ce fichier
├── CHANGELOG.md             # Journal de conversion
├── MANIFEST.md              # Inventaire des fichiers, tailles et empreintes
├── INSTALL.md               # Guide d'installation par plateforme
├── source/
│   └── keo-udvi-ebp.md      # Source maîtresse intacte
├── references/               # Extraits textuels conformes, un fichier par groupe de sections
├── tests/                    # Spécifications de tests + script de tests structurels exécutable
└── manifests/
    ├── coverage-matrix.csv          # Section source → fichier généré (couverture documentaire)
    ├── correspondence-matrix.csv    # Type d'adaptation par section
    └── limitations.csv              # Limites, non-prises en charge et adaptations
```

## Fidélité

- Les fichiers `references/*.md` sont des **copies textuelles** des sections de la source ; seul un en-tête de présentation et des renvois y sont ajoutés.
- Aucune section normative n'est supprimée ; la matrice `coverage-matrix.csv` couvre les 25 entrées (§S, §S.1, §0 à §22).
- Les adaptations de format (YAML, arborescence, tests) sont déclarées dans `correspondence-matrix.csv` et `limitations.csv` ; aucune modification de sens normatif n'est réalisée.

## Installation rapide

Voir `INSTALL.md`. En synthèse :

- **Dola Work** : Skills · Connectors → `+ Add` → `Upload Skill` → sélectionner le dossier ou le `SKILL.md` (fonctionnalité en bêta ; disponibilité selon compte, d'après la documentation officielle).
- **Claude** : dossier de Skill contenant `SKILL.md` (frontmatter YAML `name` / `description`) ; ressources et scripts chargés à la demande.
- **Gemini** : Customize → Skills → Create ; import du `SKILL.md` ; nom de dossier en minuscules avec tirets ; fichiers ≤ 100 Mo ; archives non acceptées comme fichiers de compétence.

## Statut de vérification

- Tests structurels : exécutés par `tests/run-structure-tests.py` ; résultats dans `tests/rapport-tests.md`.
- Tests comportementaux d'hôte (réponses réelles du modèle sur scénarios) : `NON TESTÉS` dans ce package de build, conformément à §6.2 (un plan de test ne vaut pas résultat). Ils sont à exécuter sur l'hôte cible après installation.
