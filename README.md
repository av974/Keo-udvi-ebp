# KEO-UDVI-EBP — Master Prompts V15.9.2-FINALE

**KEO MCP en lecture seule** — [Plugin Agent Plugins 1.0](https://github.com/av974/KEO-UDVI-EBP-PACK/raw/refs/heads/main/mcp/KEO-Plugin-MCP.zip) · [Kit multiplateforme](https://github.com/av974/KEO-UDVI-EBP-PACK/raw/refs/heads/main/mcp/KEO-Kit-MCP.zip) · [Extension locale MCPB](https://github.com/av974/KEO-UDVI-EBP-PACK/raw/refs/heads/main/mcp/KEO-Local.mcpb) · [Installation et empreintes](https://github.com/av974/KEO-UDVI-EBP-PACK#connexion-mcp-et-téléchargements).

Serveur distant `https://keo-knowledge-bridge.lovable.app/mcp`. Choisir une seule variante par client et vérifier l’appel à `keo_status`. Ne transmettre aucune donnée personnelle ou de santé au serveur.

[![License: CC BY-NC-SA 4.0](https://img.shields.io/badge/License-CC%20BY--NC--SA%204.0-blue.svg)](https://creativecommons.org/licenses/by-nc-sa/4.0/)

Système de prompts opérationnel pour assistants IA : orientation méthodologique en santé mentale, action sociale et prévention des crises. Conçu pour être installé par l'utilisateur ou l'administrateur (instructions, fichier, skill, base de connaissances ou agent) dans un modèle compatible (ChatGPT, Claude, Gemini, DeepSeek, Qwen, Mistral, Grok, Perplexity, Copilot ou équivalent).

> **Note d'affiliation** : Outil indépendant. Aucune affiliation, aucun label, aucune validation clinique et aucune certification par Balise Psy.

## Spécifications techniques

| Champ | Valeur |
|---|---|
| Fichier canonique | `keo-udvi-ebp.md` |
| Version | **V15.9.2-FINALE** |
| Date de gel | 2026-12-29 |
| Signature | `KEO-UDVI-EBP-V15.9.2-FINALE-2026-12-29` |
| Lignes | **1 997** |
| Octets | **191 917** |
| SHA-256 | `781d7e204effcbec62d11e503abd666915a54918d70b7200ce3913dcc6b16f90` |
| Licence | Creative Commons Attribution - Pas d'Utilisation Commerciale - Partage dans les Mêmes Conditions 4.0 International (**CC BY-NC-SA 4.0**) |

Contrôle d'intégrité recommandé :

```bash
grep -v '^\*\*SHA-256:\*\*' keo-udvi-ebp.md | sha256sum
```

Le résultat doit correspondre à l'empreinte ci-dessus (fichier UTF-8, fins de ligne LF, ligne d'empreinte exclue).

## Liens

- **Site vitrine de l'outil** : https://keo-gentle-support-guide.lovable.app
- **Site de présentation (GitHub Pages)** : https://av974.github.io/Keo-udvi-ebp-site/
- **Soutenir KEO** (don libre et sans contrepartie) : https://av974.github.io/Keo-udvi-ebp-site/soutenir/
- Dépôt d'archive : https://github.com/av974/KEO-UDVI-EBP-ARCHIVE
- Dépôt source : https://github.com/av974/Keo-udvi-ebp
- Association de référence (indépendante, non certifiante pour cet outil) : https://balise-psy.re/
- Licence : https://creativecommons.org/licenses/by-nc-sa/4.0/legalcode
- Archive datée Zenodo de la V15.9.2-FINALE : https://doi.org/10.5281/zenodo.25738202
- ORCID de l’auteur, Andy Virin : https://orcid.org/0009-0003-3339-0500
- Dépôts d’antériorité Copyright01 : [CR-2026-63857](https://copyright01.com/certificat/40BBEE5DA18763308D706A5449B16ECC) (archive V15.9.2), [CR-2026-99437](https://copyright01.com/certificat/904BF2834AFBDAE39F625832C2F64603) (archive V15.9.0), [CR-2026-05908](https://copyright01.com/certificat/B6AF5D00FBFFF273FA4017572E4A1A6E) (dépôt canonique), [CR-2026-49538](https://copyright01.com/certificat/E38254BD5EF5FFD60D9A6E51C0B5D4C0) (site). Preuve de date, ni validation ni affiliation.

## Usage rapide

| Commande | Rôle |
|---|---|
| `KEO:ACTIVER` | Active le cadre dans la conversation courante |
| `/505` | Protocole de crise : orientation vers les secours du territoire sans retard |
| `/psy001` … `/psy030` | Fiches d'écoute et de soutien non substitutives |
| `/ms001` … `/ms060` | Fiches médico-sociales d'orientation |
| `/audit` ou `KEO:AUDIT` | Auto-audit structuré du cadre |
| `/stop` | Referme le cadre sur simple demande, sans rétention |

## Garde-fous permanents

- **Non-substitution** : pas de diagnostic, pas de prescription, pas d'avis d'éligibilité ; orientation vers un professionnel vivant.
- **Véracité** : statuts de vérification, sources datées, aucune référence inventée ; les numéros de secours sont rattachés au territoire et jamais transposés d'un pays à l'autre.
- **Vie d'abord** : en urgence vitale, le protocole `/505` suspend tout développement et oriente vers les secours locaux.
- **Autonomie** : `/stop` libre à tout moment ; aucune promesse de dépendance.
- **Usage non commercial** : diffusion et adaptation sous CC BY-NC-SA 4.0, partage dans les mêmes conditions.

## Périmètre des sections

`§0` activation · `§1` noyau portable · `§2` statuts · `§3` modes · `§4` moteur par tour · `§5` postures et frameworks · `§6` sécurité · `§7` empreintes · `§8` territoire et crise · `§9` fiches PSY/MS · `§10` contrats de sortie · `§11` routage P001–P960 · `§12` orchestration multi-IA · `§13` conditions d'usage à enjeu · `§15` cohérence interne · `§16` versionnage · `§17` vérification factuelle · `§20` format et ton · `§21` langues · `§22` ressources territoriales.

## Avertissement

Le présent dépôt fournit un cadre méthodologique d'information et d'orientation, fourni « tel quel », sans garantie (section 5 du `LICENSE`). Il ne remplace aucun professionnel de santé, service social, dispositif juridique ou service de secours. En danger immédiat, contactez les secours de votre territoire.

## Plugin KEO et serveur MCP public

Le dépôt est aussi un plugin Claude Code : la compétence [keo-udvi-ebp](.agents/skills/keo-udvi-ebp/SKILL.md) et la connexion au serveur MCP public **KEO Knowledge Bridge**, `https://keo-knowledge-bridge.lovable.app/mcp`. Ce serveur fonctionne en lecture seule, sans authentification. Il expose huit outils : `keo_status`, `keo_list`, `keo_read`, `keo_search`, `keo_psy_fiche`, `keo_ms_fiche`, `keo_crisis_protocol` et `local_sha256`. Au début de chaque conversation, le plugin donne à l'IA la règle de crise ([hooks](hooks/)). Il installe aussi les six rôles d'orchestration ([agents](agents/)) et une passerelle vers l'agent A2A KEO ([keo_a2a_mcp.py](connexions/keo_a2a_mcp.py)), qui demande Python 3 et une clé dans la variable `KEO_A2A_CLE`. La copie du maître placée dans la compétence est identique au fichier racine ; le contrôle automatique le vérifie ([plugin.json](.claude-plugin/plugin.json), [marketplace.json](.claude-plugin/marketplace.json)).

**Claude Code** (testé avec la version 2.1.353) :

```text
/plugin marketplace add av974/Keo-udvi-ebp
/plugin install keo-udvi-ebp@keo-udvi-ebp
```

Dans l'application Claude (chat ou Cowork), déposer [`keo-plugins-briques-plugins.zip`](https://github.com/av974/KEO-UDVI-EBP-PACK/raw/refs/heads/main/keo-plugins-briques-plugins.zip) dans **Customize → Plugins → Add → Upload plugin**. 
Pour le serveur seul : `claude mcp add --transport http keo-knowledge-bridge https://keo-knowledge-bridge.lovable.app/mcp`.

**Autres clients MCP** (serveur seul, sans la compétence) :

| Client | Configuration |
|---|---|
| VS Code (Copilot) | `.vscode/mcp.json` : `{"servers": {"keo": {"type": "http", "url": "https://keo-knowledge-bridge.lovable.app/mcp"}}}` |
| Cursor | `.cursor/mcp.json` : `{"mcpServers": {"keo": {"url": "https://keo-knowledge-bridge.lovable.app/mcp"}}}` |
| Gemini CLI | `settings.json` : `{"mcpServers": {"keo": {"httpUrl": "https://keo-knowledge-bridge.lovable.app/mcp"}}}` |
| Claude (web, desktop), autres | Connecteur personnalisé : coller l'URL, authentification « Aucune » |

État au 19/12/2026 : l'installation du plugin dans Claude Code et la connexion au serveur ont été testées (compétence chargée, serveur « Connected »). Les configurations VS Code, Cursor et Gemini CLI suivent le format habituel de chaque outil et n'ont pas été testées ici. Chaque plateforme demande sa propre autorisation et certaines n'acceptent pas les serveurs MCP distants.

**Confidentialité.** Le serveur ne demande aucun compte ni aucune donnée personnelle. N'y envoyez jamais de situation personnelle ni de donnée de santé : les requêtes transitent par l'hébergeur du serveur (Lovable), dont la journalisation n'est pas maîtrisée par ce dépôt.

## Utiliser l’agent KEO

- **Codex** — ouvrir ce dépôt. Les consignes figurent dans [AGENTS.md](AGENTS.md). Exemple de demande « KEO:ACTIVER puis vérifie la cohérence des fiches et du maître ».
- **GitHub Copilot** — si les agents personnalisés sont disponibles sur votre compte, sélectionner [keo-udvi-ebp](.github/agents/keo-udvi-ebp.agent.md) pour une analyse en lecture seule.
- **Autres assistants** — télécharger [KEO.html](KEO.html) et l’ouvrir localement pour choisir parmi 36 profils. Les indications et tests historiques du pack datent de sa publication. Chaque plateforme gère ses autorisations.
- **Contrôle documentaire** — lancer `python3 controle.py` avec Python 3.10 ou supérieur. Les empreintes servent à détecter les écarts, sans garantie de validité clinique. Toute nouvelle version doit faire l’objet d’une revue avant de modifier les empreintes.

### Service documentaire local facultatif

Dans un environnement virtuel Python 3.12, exécuter `python -m pip install -r requirements.txt`, puis `python keo_service.py`. Dans un second terminal avec le même environnement, lancer `python verifier.py`. Arrêter avec Ctrl+C.

Sur http://127.0.0.1:8765 uniquement, le service propose MCP HTTP à /mcp/, le schéma /openapi.json et un sous-ensemble A2A 0.3 à /a2a (message/send, texte « catalogue » ou identifiant de fiche). Lecture seule sans authentification. Ne pas exposer sur Internet. Aucun modèle distant intégré. Ne jamais déposer de situations personnelles ou de données de santé dans les issues.

Adaptation du pack KEO V15.9.2 pour GitHub avec profils, contrôles et service local. Voir [NOTICE.md](NOTICE.md) et [LICENSE](LICENSE).

### Démarrage avec MCP sans serveur permanent

Après installation des dépendances dans un environnement Python 3.12 activé, depuis la racine de ce projet :

1. Vérifier les fichiers avec `python controle.py`, puis la connexion avec `python test_stdio.py`.
2. Avec Codex CLI installé, exécuter `python codex_keo.py`. La commande `python codex_keo.py mcp list` affiche le serveur du projet. Cette configuration est limitée à la session lancée.
3. Dans VS Code compatible MCP, ouvrir ce dossier avec le même environnement Python et autoriser le serveur local `keo` de [.vscode/mcp.json](.vscode/mcp.json) après vérification. Il expose `catalogue` et `lire` sans port réseau.

Exemple de demande « KEO:ACTIVER. Utilise le catalogue MCP, lis la fiche commandes et présente ses usages avec leurs limites. »

### Modules de la distribution

[Agent et procédures](modules/agent/) · [Instructions pour les plateformes](modules/instructions/) · [Modèles de connecteurs](modules/plugins/) · [Connaissances](knowledge/). Les chemins historiques des modules désignent le pack initial. Le maître unique de ce dépôt est [keo-udvi-ebp.md](keo-udvi-ebp.md). Les modèles de connecteurs ne donnent aucun accès à des comptes tiers.

[KEO maintenance](.github/workflows/keo.yml) contrôle les empreintes et teste MCP lors des envois sur main, des demandes de fusion et le lundi à 06 h 27 UTC. Les tests ne font appel à aucun modèle et ne valident pas les usages cliniques.
