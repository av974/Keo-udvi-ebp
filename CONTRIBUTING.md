# Contribuer à KEO

Commencez par le [guide principal](README.md) et le [code de conduite](CODE_OF_CONDUCT.md). Pour une faille, suivez la [procédure de signalement privé](SECURITY.md).

## Proposer une modification

1. Décrivez un seul besoin et le résultat attendu. Pour expliquer un problème, partez d’un [cas fictif](examples/00-lisez-moi.md).
2. Créez une branche depuis `main`. Limitez chaque commit à un changement cohérent.
3. À la racine, lancez `python3 controle.py` avec Python 3.10 ou une version ultérieure. En cas d’écart, cherchez sa cause avant de poursuivre. Ne modifiez jamais une empreinte pour faire passer le contrôle.
4. Vérifiez les liens et le rendu Markdown. Relisez le diff pour retirer les données personnelles, les secrets et les échanges réels.
5. Ouvrez une demande de fusion. Précisez les fichiers touchés, les contrôles effectués et les limites connues. Attendez une relecture humaine.

Respectez les [règles d’attribution](NOTICE.md) et la [licence](LICENSE). Le contrôle documentaire ne valide aucun usage clinique.
