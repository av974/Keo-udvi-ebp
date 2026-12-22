# KEO_SKILL — Compétence KEO-UDVI-EBP (V15.9.1-FINALE)

## Objet

Package autonome transformant le système de prompts normatif `keo-udvi-ebp.md` en **compétence (Skill) modulaire et réutilisable**, au format `SKILL.md` avec divulgation progressive, références découpées, tests et manifestes de traçabilité.

Ce package est l'un des quatre livrables de la conversion intégrale KEO :

| Package | Rôle réel |
|---|---|
| `keo-skill-competence-skills.zip` | Compétence réutilisable et modulaire (Skill) |
| `keo-plugins-briques-plugins.zip` | Intégrations, connecteurs et schémas techniques (aucun outil inventé) |
| `keo-agent-orchestration-workflows-agents.zip` | Agent : instructions système, politiques, workflows, commandes, orchestration |
| `keo-custom-instructions-instructions-personnalisees.zip` | Textes adaptés aux champs d'instructions personnalisées des plateformes |

## Source normative

- Le fichier `source/README.md` est un pointeur anti-doublon, pas une copie du maître.
- Le maître complet est livré séparément dans l'archive `KEO-UDVI-EBP_maitre-master.zip` du pack ; extraire cette archive à côté du dossier Skill pour disposer du fichier source.
- Version : V15.9.1-FINALE — Date : 2026-12-22
- Signature : `KEO-UDVI-EBP-V15.9.1-FINALE-2026-12-22`
- SHA-256 normalisé (méthode §7.2.1, ligne `**SHA-256:**` exclue) : `1d41a2ec61b8387e07d00392e8166fdfc80d077d2f02997796e84a85dcaaf98d`
- SHA-256 brut du maître : `6ba1368f089900a0b29c188a6ed81290a316c1a5baf641646c2c7215fd822f46`
- Taille : 189 793 octets, 1 961 lignes (UTF-8/LF), conforme à §16.7.

## Architecture

```
keo-skill-competence-skills/
├── SKILL.md                 # Métadonnées YAML + instructions opérationnelles (entrée de la Skill)
├── README.md                # Ce fichier
├── CHANGELOG.md             # Journal de conversion
├── MANIFEST.md              # Inventaire des fichiers, tailles et empreintes
├── INSTALL.md               # Guide d'installation par plateforme
├── source/
│   └── README.md            # Pointeur vers l'archive du maître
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
