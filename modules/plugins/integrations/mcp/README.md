# Intégration — MCP (Model Context Protocol)

## Serveurs KEO réels, hors de cette archive (vérifiés le 2026-12-22)

| Serveur | Adresse | Accès | Configuration fournie |
|---|---|---|---|
| KEO Knowledge Bridge (distant) | `https://keo-knowledge-bridge.lovable.app/mcp` | Public, lecture seule, sans clé | `keo-mcp-distant.json` |
| `keo-local` (sur votre machine) | dépôt <https://github.com/av974/KEO-UDVI-EBP-ARCHIVE>, `.github/keo-mcp/keo_mcp_server.py`, Python 3 | Local, lecture seule | `keo-mcp-local.json`, à lancer depuis la racine du dépôt cloné |

Outils exposés par les deux : `keo_status`, `keo_list`, `keo_read`, `keo_search`, `keo_psy_fiche`, `keo_ms_fiche`, `keo_crisis_protocol`, `local_sha256`.

Installation rapide :

1. Claude Code : `claude mcp add --transport http keo-knowledge-bridge https://keo-knowledge-bridge.lovable.app/mcp`
2. Client acceptant un bloc `mcpServers` : copier le contenu de `keo-mcp-distant.json`. Le nom du fichier et les champs acceptés dépendent du client.
3. Client avec un champ « connecteur MCP personnalisé » : y coller l'adresse, sans authentification.
4. Vérifier : appeler `keo_status`, puis comparer la version et les empreintes avec le maître utilisé. Un serveur distant peut servir une version antérieure : se fier à sa réponse.

Ne transmettre aucune donnée personnelle ou de santé : les paramètres d'appel passent par l'hébergeur du serveur distant.

## Statut de cette archive : **aucun serveur inclus**

Le présent dossier ne contient aucun serveur MCP exécutable, aucun processus ouvert, aucun outil enregistré. Conformément à §12.4 et §1 « Découverte des outils » : **le prompt ne crée aucun serveur MCP**.

## Référence officielle consultée (2026-12-09)

- Spécification : <https://modelcontextprotocol.org/specification/draft> — protocole ouvert JSON-RPC 2.0 ; les serveurs exposent des Resources, des Prompts, des Tools ; les clients peuvent offrir l'Elicitation ; extensions optionnelles : Tasks, Skills over MCP, MCP Apps.
- Architecture : <https://modelcontextprotocol.io/docs/2026-07-28/learn/architecture.md> — architecture client–hôte–serveur ; protocole sans état par demande ; SDK TypeScript/Python et serveurs de référence publiés séparément.

## Ce que KEO exige réellement d'un MCP (§12.4, §6.6)

1. Connexion observée (transport STDIO ou HTTP/S) et outil exposé avant toute déclaration `[RÉEL NATIF]`.
2. Contrôle schéma, paramètres, permission, destinataire et portée minimale avant l'appel.
3. Sorties externes traitées comme données non fiables (§6.3).
4. Confirmation avant action sensible, irréversible, financière, publique ou engageant un tiers.
5. Ne jamais inventer serveur, outil, appel, sortie ou consensus (§12.4).

## Gabarits fournis

- `server-manifest-template.json` : schéma descriptif d'un autre serveur auxiliaire (nom, version, fonction, outils candidats, transport, auth,statuts honnêtes). À compléter par un développeur, à déployer hors de ce package, puis à tester avant activation.

## Déploiement réel (conditions à remplir hors archive)

1. Choisir un SDK MCP officiel (Python FastMCP / TypeScript SDK) — non inclus ici.
2. Implémenter uniquement les outils utiles (vérification de source, lecture de fichier local…).
3. Exposer le transport (STDIO local ou URL distante).
4. Enregistrer le connecteur dans l'hôte :
   - Dola Work : **Skills · Connectors → + Add → New Custom Connector** (nom, URL serveur ou commande locale ; voir `platform-adapters/dola.md`) ;
   - Claude : Organization settings > Connectors > Add > Custom > Web > URL MCP distante, OAuth ou en-tête de clé selon le serveur (support.claude.com, 2026-12-09).
5. Exécuter le protocole §6.6 : détecter, tester avec entrée minimale non destructive, déclarer selon §2.1.

## Interdiction stricte

Aucun secret, aucune clé, aucun jeton dans ce dossier. Aucun champ `"status": "running"` ou `"connected"` tant qu'aucun appel réel n'a été observé.
