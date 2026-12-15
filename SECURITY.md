# Politique de sécurité — KEO-UDVI-EBP

## Signaler une faille

Ne publiez pas de faille dans une issue publique. Utilisez le signalement privé de GitHub : onglet **Security**, puis **Report a vulnerability**. Indiquez la version concernée (V15.9.0-FINALE ou autre), les étapes pour reproduire et l'effet observé.

Ne joignez aucune donnée personnelle ni aucun échange réel avec une personne en détresse.

## Ce qui est couvert

- Les scripts du dépôt : `controle.py`, `verifier.py`, `keo_service.py`, `codex_keo.py`, `test_stdio.py`.
- L'intégrité du maître `keo-udvi-ebp.md` et des documents listés dans `documents.sha256`.

Les sites et services hébergés ailleurs (Lovable, GitHub Pages) sont signalés par le même canal.

## Ce qui n'est pas une faille de sécurité

Une erreur de contenu clinique, ou un numéro d'urgence faux ou périmé, n'est pas une faille de sécurité, mais c'est une urgence de contenu : signalez-la par le même canal privé. Elle est transmise à la référente clinique.

## Règles du dépôt

- Aucun secret, aucune clé ni aucune donnée personnelle dans le dépôt. La détection de secrets et le blocage des envois contenant un secret sont activés.
- Les empreintes ne sont jamais changées pour masquer un échec ; les documents signés ne sont jamais réécrits.
- Aucune annonce d'affiliation ni de validation clinique.

Ce dépôt ne remplace ni un professionnel de santé, ni les secours. En cas de danger immédiat, appelez les secours du territoire où se trouve la personne : en France, y compris à La Réunion, le 15 ou le 112, et le 3114 pour la prévention du suicide.
