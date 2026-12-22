# KEO_PLUGINS — Package technique d'intégrations et connecteurs KEO-UDVI-EBP

## Objet

Ce package transforme les besoins d'intégration réels identifiés dans la source maîtresse en **composants techniques décrits et schématisés**, sans inventer d'outil, de serveur, de connexion ou de résultat. Il ne contient aucune donnée d'authentification.

Distinctions fondamentales reprises de la source (§1, §6, §12.4, §7) :

- Un **Skill** = procédure et connaissances (voir `keo-skill-competence-skills.zip` dans le pack).
- Un **connecteur / plugin / intégration** = accès réel à un système externe via un outil exposé, une API, un serveur MCP ou un canal A2A.
- Un **prompt ne crée pas** de second modèle, de connecteur, de serveur MCP, d'outil natif ni de parallélisme (§12.4).
- Un standard publié (MCP, A2A, FIPS PQC) ne signifie ni bibliothèque disponible ni serveur déployé (§7.4).

## Source normative

- `source/README.md` est un pointeur anti-doublon, pas une copie de la source.
- Le maître V15.9.1-FINALE (2026-12-22) est livré dans l'archive séparée `KEO-UDVI-EBP_maitre-master.zip`.
- Sections particulièrement mobilisées : §6 (sécurité et vérification), §7 (cryptographie, empreintes), §11 (routage), §12 (orchestration, A2A, MCP), §17 (vérification factuelle), §22 (territorialité et juridictions).

## Architecture

```
KEO_PLUGINS/
├── README.md
├── INSTALL.md
├── CHANGELOG.md
├── MANIFEST.md
├── source/README.md             # Pointeur ; maître dans l'archive séparée
├── integrations/
│   ├── web-research/            # Besoin réel: vérification volatile §6.7, §17 — outil hôte requis
│   ├── file-processing/          # Besoin réel: lecture/extraction §6.6, MS023, MS024
│   ├── hash-verification/         # Outil local réel sur hôte: sha256sum §7.2.1 (script fourni)
│   ├── mcp/                       # Configurations vers les serveurs KEO réels + gabarit; aucun serveur inclus
│   └── a2a/                       # Accès à l'agent KEO pilote + gabarit; aucun agent inclus
├── schemas/                       # Schémas JSON descriptifs (manifestes d'outil, statuts, source)
├── openapi/                       # Gabarit OpenAPI NON DÉPLOYÉ de vérification web facultative
├── security/                      # Contrôles §6.5, politique de secrets, protocole outils §6.6
├── platform-adapters/             # Fiche par plateforme: mécanisme réel + source officielle datée
├── compatibility-matrix.csv       # Statut réel de chaque intégration par plateforme
├── tests/                         # Matrice de statut + tests structurels exécutables
└── manifests/
    ├── coverage-matrix.csv
    ├── limitations.csv
    └── sources-documentation-officielles.csv
```

## Tableau de statut des intégrations (principe)

| Intégration | Statut dans ce build | Pourquoi |
|---|---|---|
| Vérification d'empreinte locale (SHA-256) | **Commande réelle fournie** (script + protocole §7.2.1) ; exécution sur l'hôte cible | `sha256sum` existe dans l'environnement de build ; aucune clé de chiffrement générée |
| Recherche web de vérification (§6.7, §17) | **Structure préparée, NON connectée** dans l'archive | Nécessite un outil de recherche réellement exposé par l'hôte ; le package décrit la procédure et les schémas |
| Traitement de fichiers / extraction | **Structure préparée, NON connectée** | Dépend des outils fichiers de l'hôte ; aucune action externe revendiquée |
| Serveur MCP | **Serveurs KEO réels hors archive** (`https://keo-knowledge-bridge.lovable.app/mcp` et `keo-local`) ; aucun serveur dans l'archive ; configurations dans `integrations/mcp/` | Un serveur MCP doit être implémenté, exposé et appelé ; le prompt ne le crée pas (§12.4) |
| Agent A2A | **Agent KEO pilote hors archive**, accès par clé (`integrations/a2a/README.md`) ; aucun agent dans l'archive | Exige un orchestrateur réel, une URL exposée et des sorties attribuables |
| API externe quelconque | **NON configurée** : aucun secret fourni | Toute clé est exclue du package ; la configuration relève de l'installation responsable (§13.2) |

## Règle de non-invention

Aucun outil listé ici ne prétend fonctionner si l'hôte ne l'expose pas. Chaque fiche précise : fonction, entrées, sorties, permissions, authentification, risques, confirmation humaine éventuelle, plateformes compatibles, procédure d'installation, tests (§6.6 protocole de détection).
