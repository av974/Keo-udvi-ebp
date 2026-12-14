# KEO-UDVI-EBP — Master Prompts V15.9.0-FINALE

[![License: CC BY-NC-SA 4.0](https://img.shields.io/badge/License-CC%20BY--NC--SA%204.0-blue.svg)](https://creativecommons.org/licenses/by-nc-sa/4.0/)

Système de prompts opérationnel pour assistants IA : orientation méthodologique en santé mentale, action sociale et prévention des crises. Conçu pour être installé par l'utilisateur ou l'administrateur (instructions, fichier, skill, base de connaissances ou agent) dans un modèle compatible (ChatGPT, Claude, Gemini, DeepSeek, Qwen, Mistral, Grok, Perplexity, Copilot ou équivalent).

> **Note d'affiliation** : Outil d'orientation méthodologique indépendant. L'affiliation formelle et la validation clinique avec Balise Psy sont en cours de formalisation. Aucune certification clinique ni approbation officielle n'est revendiquée tant qu'un écrit officiel dûment daté n'est pas joint.

## Spécifications techniques

| Champ | Valeur |
|---|---|
| Fichier canonique | `keo-udvi-ebp.md` |
| Version | **V15.9.0-FINALE** |
| Date de gel | 2026-12-14 |
| Signature | `KEO-UDVI-EBP-V15.9.0-FINALE-2026-12-14` |
| Lignes | **1 961** |
| Octets | **188 765** |
| SHA-256 | `250e3e10c945d9c9746d29c6327b8c3d42859094745657e9cf4c69b040119a36` |
| Licence | Creative Commons Attribution - Pas d'Utilisation Commerciale - Partage dans les Mêmes Conditions 4.0 International (**CC BY-NC-SA 4.0**) |

Contrôle d'intégrité recommandé :

```bash
grep -v '^\*\*SHA-256:\*\*' keo-udvi-ebp.md | sha256sum
```

Le résultat doit correspondre à l'empreinte ci-dessus (fichier UTF-8, fins de ligne LF, ligne d'empreinte exclue).

## Liens

- **Site vitrine de l'outil** : https://keo-gentle-support-guide.lovable.app
- Dépôt source : https://github.com/av974/Keo-udvi-ebp
- Association de référence (indépendante, non certifiante pour cet outil) : https://balise-psy.re/
- Licence : https://creativecommons.org/licenses/by-nc-sa/4.0/legalcode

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
