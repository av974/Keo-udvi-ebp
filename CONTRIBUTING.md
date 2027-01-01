# Contribuer à KEO

Commencez par le [guide principal](README.md) et le [code de conduite](CODE_OF_CONDUCT.md). Pour une faille, suivez la [procédure de signalement privé](SECURITY.md).

## Proposer une modification

1. Décrivez un seul besoin et le résultat attendu. Pour expliquer un problème, partez d’un [cas fictif](examples/00-lisez-moi.md).
2. Créez une branche depuis `main`. Limitez chaque commit à un changement cohérent.
3. À la racine, lancez `python3 controle.py` avec Python 3.10 ou une version ultérieure. En cas d’écart, cherchez sa cause avant de poursuivre. Ne modifiez jamais une empreinte pour faire passer le contrôle.
4. Vérifiez les liens et le rendu Markdown. Relisez le diff pour retirer les données personnelles, les secrets et les échanges réels.
5. Ouvrez une demande de fusion. Précisez les fichiers touchés, les contrôles effectués et les limites connues. Attendez une relecture humaine.

Respectez les [règles d’attribution](NOTICE.md) et la [licence](LICENSE). Le contrôle documentaire ne valide aucun usage clinique.

Toute personne peut proposer une correction en indiquant la version concernée et les tests reproductibles.

## Revue

Ne jamais modifier le maître sans revue préalable. Préserver la version publiée. Le mainteneur documente sa décision et les tests de non-régression avant intégration dans une nouvelle version. Pour les consignes sensibles, obtenir une revue professionnelle adaptée et documenter le §13.2. Actualiser les empreintes et le journal des changements.

## Incidents

Utiliser uniquement un canal privé confirmé du mainteneur pour la sécurité et la confidentialité. Suivre [SECURITY.md](SECURITY.md). Communiquer date, version, impact et reproduction fictive sans secret, donnée personnelle ni conversation réelle. Suspendre l’usage touché, saisir le responsable compétent et tracer la correction et sa vérification avant reprise. En cas de danger immédiat, contacter les secours locaux sans attendre une réponse au signalement.
