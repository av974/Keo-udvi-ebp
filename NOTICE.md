# NOTICE — Conditions d’attribution et d’usage

> Fichier d’accompagnement du `LICENSE` (Creative Commons BY-NC-SA 4.0 International).
> À conserver à la racine du dépôt avec le maître `keo-udvi-ebp.md`.
> Ce NOTICE ne crée pas de droits supplémentaires ; il rend applicables les obligations d’attribution de la licence et les garde-fous non commerciaux du système KEO.

## 1. Œuvre et métadonnées

| Champ | Valeur |
|---|---|
| Titre | KEO-UDVI-EBP — Système de prompts opérationnel pour assistants IA (santé mentale, médico-social, crise) ; édition Balise Psy |
| Fichier canonique | `keo-udvi-ebp.md` (nom unique selon §16.1 règle 4 du maître) |
| Version | V15.7.4-FINALE |
| Date de gel | 2026-11-13 |
| Signature | `KEO-UDVI-EBP-V15.7.4-FINALE-2026-11-13` |
| Empreinte déclarée (SHA-256 normalisé) | `ced1b6571bd03ede5cd9c0f4211ff612b32db943e40bb12bbb334ee78e741650` — valeur déclarée dans le maître, à recalculer avant diffusion |
| Dépôt | https://github.com/av974/Keo-udvi-ebp (branche `main`) |
| Licence du texte | Creative Commons Attribution-NonCommercial-ShareAlike 4.0 International (CC BY-NC-SA 4.0) |
| Référence licence | https://creativecommons.org/licenses/by-nc-sa/4.0/legalcode |
| Référence association | https://balise-psy.re/ (page officielle à vérifier au moment de tout usage) |

## 2. Auteur et statut (tel que déclaré dans le README du dépôt)

Conformément au README du dépôt : le système est conçu, développé et mis à disposition **à titre gracieux et bénévole** par Virin Andy, agissant en qualité d’adhérent de l’association Balise Psy ; aucune structure commerciale (pas de SIREN/SIRET), aucune rémunération attachée à ce projet. Cette notice reprend ces déclarations sans certification supplémentaire.

## 3. Attribution requise par la licence (§3(a) du LICENSE)

Toute reproduction, diffusion ou adaptation, même partielle, doit :

1. Conserver le présent `NOTICE.md` et le fichier `LICENSE`.
2. Identifier l’auteur et l’œuvre : titre, fichier canonique `keo-udvi-ebp.md`, version et date (V15.7.4-FINALE, 2026-11-13), dépôt ci-dessus.
3. Indiquer la licence : `CC BY-NC-SA 4.0` avec lien https://creativecommons.org/licenses/by-nc-sa/4.0/.
4. Mentionner la clause de non-garantie (section 5 du `LICENSE` et avertissement du README).
5. Fournir le lien vers le dépôt source lorsque cela est raisonnablement possible.
6. **Signer toute modification** : nature de la modification, version source utilisée, date ; conserver l’indication des modifications précédentes.
7. Partager toute adaptation textuelle sous les mêmes éléments de licence (Attribution + NonCommercial + ShareAlike), c’est-à-dire CC BY-NC-SA 4.0 version 4.0 ou ultérieure compatible (§3(b) du LICENSE).

## 4. Conditions supplémentaires (compatibles avec la licence, ajoutées par le maître)

La licence CC n’écarte pas les garde-fous du système KEO ; les deux s’appliquent cumulativement.

1. **Usage non commercial (NonCommercial, §2(k) du LICENSE)** : pas d’usage principalement destiné à un avantage commercial ou une rémunération monétaire, y compris dans un produit, un service payant ou une intégration marchande.
2. **Usage institutionnel ou à enjeu (§13.2 du maître)** : avant tout déploiement sur données sensibles, décision juridique, contexte de crise ou de sécurité, les cinq conditions doivent être réunies et documentées (référent professionnel habilité, analyse d’impact lorsque le RGPD l’exige, base légale et finalités, référent sécurité, procédure d’incident et de recours humain). La licence seule ne lève pas ces conditions.
3. **Non-substitution professionnelle (F14, §8.1)** : le système est un cadre méthodologique d’information et d’orientation ; il ne pose pas de diagnostic, ne prescrit rien, ne décide pas d’éligibilité et ne remplace aucun professionnel de santé, service social ou dispositif humain.
4. **Marques et logo non concédés (§2(b)(2) du LICENSE)** : les noms « Balise Psy », « KEO-UDVI-EBP » en tant que signe, le logo officiel et tout élément graphique d’identité ne sont pas couverts par la licence Creative Commons. Toute utilisation du nom, du logo ou une suggestion d’affiliation officielle hors le périmètre de l’acte externe requiert l’accord écrit de l’association. Le code et les décorations d’une application dérivée ne peuvent utiliser le logo officiel qu’avec cette autorisation.
5. **Séparer texte et code** : la licence CC BY-NC-SA s’applique au **texte du maître prompts et à ses adaptations textuelles**. Le code logiciel d’une application autonome peut porter sa propre licence (ex. MIT/Apache-2.0), sans rendre commercial le texte des prompts dérivés ni autoriser l’usage marchand du système.
6. **Intégrité documentaire (§15, §16 du maître)** : ne pas supprimer l’en-tête (version, date, signature), le noyau §1, le registre de statuts §2, le moteur §4 ni le contrat de sortie §10 dans une adaptation diffusée ; tout écart de cohérence est signalé, masqué ou corrigé selon §16.
7. **Avertissement « tel quel »** : le texte est fourni sans garantie (section 5 du LICENSE) ; l’utilisateur final est responsable de son usage et des décisions prises sur cette base, comme l’indique le README du dépôt.

## 5. Vérification d’intégrité (contrôle recommandé avant reprise)

```bash
grep -v '^\*\*SHA-256:\*\*' keo-udvi-ebp.md | sha256sum
```

Le résultat doit correspondre à l’empreinte déclarée au §1. Toute différence : fichier modifié, tronqué ou converti (vérifier encodage UTF-8, fins de ligne LF) ; ne pas présenter le fichier comme la version gelée.

## 6. Statuts de provenance (convention KEO §17.1)

- Texte de licence `LICENSE` : `[VÉRIFIÉ — SOURCE PRIMAIRE]`, téléchargé depuis creativecommons.org le 2026-12-06.
- Statut d’auteur et avertissement « tel quel » : `[RAPPORTÉ — DEPÔT SOURCE]`, repris du README de https://github.com/av974/Keo-udvi-ebp sans revue indépendante.
- Empreinte SHA-256 : `[À VÉRIFIER]` tant que le recalcul n’a pas été effectué sur le fichier exact (octets, UTF-8, LF, ligne `**SHA-256:**` exclue).
- Affiliation Balise Psy : `[RENVOI — ACTE EXTERNE]` ; le présent NOTICE ne la certifie pas lui-même.
