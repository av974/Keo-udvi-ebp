# Site GitHub `av974/Keo-udvi-ebp` — diagnostic des éléments manquants et correctifs

> **Document historique (diagnostic du 2026-12-06), remplacé.** Les correctifs ont été appliqués depuis : licence `LICENSE` (CC BY-NC-SA 4.0) déposée à la racine (GitHub l’affiche « NOASSERTION » : le texte n’est pas reconnu automatiquement, ce qui ne change pas la licence), `NOTICE.md` et `CITATION.cff` présents, Release [`v15.9.0-finale`](https://github.com/av974/keo-udvi-ebp/releases/tag/v15.9.0-finale) publiée le 2026-12-14. Les instructions ci-dessous (dont le tag `v15.7.4-finale`) ne sont plus à suivre.

## 1. Le manque principal : la licence

Vérification de l’API GitHub le 2026-12-06 :

| Champ API | Valeur observée | Conséquence sur la page |
|---|---|---|
| `license` | `null` | Le panneau **About** affiche **« No license »** ; aucun lien de licence sur la page d’accueil |
| Racine du dépôt | `README.md`, `keo-udvi-ebp.md` seulement | Aucun fichier `LICENSE` |
| `topics` | `[]` | Aucun mot-clé sous About |
| `homepage` | `null` | Pas de lien de site dans About |
| Tags / releases | aucun | La version gelée V15.7.4 n’est pas matérialisée par un tag |

**Correctif prioritaire** : déposer à la racine (branche `main`) le fichier **`LICENSE`** de ce lot (CC BY-NC-SA 4.0 canonique). GitHub détecte alors la licence et la mention apparaît dans About. `NOTICE.md` et `CITATION.cff` accompagnent le fichier.

## 2. Fichiers du lot (à copier à la racine du dépôt)

| Fichier | Rôle | Observation GitHub |
|---|---|---|
| `LICENSE` | Texte canonique CC BY-NC-SA 4.0 International | Détection automatique par GitHub → bloc « License » dans About |
| `NOTICE.md` | Attribution, métadonnées de version, garde-fous cumulatifs KEO, vérification d’empreinte | Complément recommandé par §3(a) de la CC |
| `CITATION.cff` | Métadonnées de citation (version, date, licence, auteur) | Bouton **Cite this repository** activé par GitHub |
| `GUIDE-MISE-LICENCE.md` | Ce diagnostic et la marche à suivre | Optionnel : archiver dans `/docs` ou ne pas pousser |

## 3. Mise en place — interface web GitHub (aucun outil local requis)

1. Ouvrir https://github.com/av974/Keo-udvi-ebp.
2. **Add file → Upload files**.
3. Glisser `LICENSE`, `NOTICE.md`, `CITATION.cff` (racine, sans sous-dossier).
4. Message de commit : `docs: ajout de la licence CC BY-NC-SA 4.0, du NOTICE d'attribution et de la citation` ; *Commit directly to the `main` branch* ; **Commit changes**.
5. Alternative : **Add file → Create new file** → **Choose a license template** → choisir `Creative Commons Attribution-NonCommercial-ShareAlike 4.0 International`, puis ajouter manuellement `NOTICE.md` et `CITATION.cff`.
6. Rafraîchir la page : le panneau About affiche alors `CC BY-NC-SA 4.0`.

### Alternative git

```bash
git clone https://github.com/av974/Keo-udvi-ebp.git
cd Keo-udvi-ebp
# copier ici LICENSE, NOTICE.md, CITATION.cff
git add LICENSE NOTICE.md CITATION.cff
git commit -m "docs: licence CC BY-NC-SA 4.0 + NOTICE + citation"
git push origin main
```

> `[INDISPONIBLE ICI]` : aucun accès authentifié GitHub (ni `gh` ni identifiant git) n’est disponible dans cet environnement ; le dépôt ne peut pas être poussé depuis ici. Ces fichiers sont prêts pour le téléversement depuis votre session connectée.

## 4. Correctifs secondaires (optionnels, à faire depuis About)

### 4.1 Badge de licence dans `README.md` (en haut du fichier)

```markdown
[![License: CC BY-NC-SA 4.0](https://img.shields.io/badge/License-CC%20BY--NC--SA%204.0-lightgrey.svg)](https://creativecommons.org/licenses/by-nc-sa/4.0/)
```

### 4.2 Mots-clés (About → ⚙️ → Topics)

`prompt-engineering` · `system-prompt` · `keo` · `mental-health` · `social-work` · `crisis-support` · `ai-safety` · `ethics-ai` · `french` · `llm-guardrails`

Équivalent en CLI après authentification :

```bash
gh repo edit av974/Keo-udvi-ebp --add-topic prompt-engineering,system-prompt,keo,mental-health,social-work,crisis-support,ai-safety,ethics-ai,french,llm-guardrails
```

### 4.3 Tag de version gelée ( Releases → Create a new release )

- Tag : `v15.7.4-finale` · branche `main` · titre `V15.7.4-FINALE — 2026-11-13` · note reprenant l’empreinte SHA-256 du maître.

### 4.4 Liens et pages recommandées selon le besoin

- `SECURITY.md` : adresse de signalement pour contenus sensibles/abus (contexte santé mentale).
- `CONTRIBUTING.md` : règles de versionnage §16 du maître (patch / mineur / majeur) avant toute modification.
- Homepage dans About : `https://balise-psy.re/` après vérification de la page officielle (§8.2 du maître).

## 5. Choix de licence (modifiable avant gel juridique)

Défaut : **CC BY-NC-SA 4.0** — partage et adaptation autorisés, gratuit et **non commercial**, attribution, partage à l’identique ; cohérent avec la mise à disposition bénévole du README et les garde-fous §13.2.

| Besoin | Remplacement du seul `LICENSE` |
|---|---|
| Commercial autorisé, attribution + partage identique | `CC BY-SA 4.0` |
| Commercial autorisé, sans partage obligatoire | `CC BY 4.0` |
| Code permissif (texte du maître à traiter à part) | `Apache-2.0` ou `MIT` |
| Domaine public total | `CC0 1.0` — déconseillé ici (contredit §13.2 et les marques) |

## 6. Rappels KEO

- Marques « Balise Psy », logo et identité visuelle **hors licence CC** (`NOTICE.md` §4.4) : pas de réutilisation sans accord écrit.
- Usage institutionnel ou à enjeu : cinq conditions §13.2 du maître, non levées par la licence.
- Empreinte `ced1b657…` : valeur déclarée dans le maître, `[À VÉRIFIER]` jusqu’au recalcul (`NOTICE.md` §5).
- Issues #1 et #2 ouvertes : sujets de contenu (cohérence des extraits, édition) ; elles ne remplacent pas le fichier de licence.
