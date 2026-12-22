# Repli honnête quand l'interface n'a pas de champ d'instructions persistant

## Principe

Certaines IA n'exposent aucun réglage « instructions personnalisées » documenté. Le cadre
ne peut alors pas être **persistant** : il n'y a pas de champ qui mémorise le texte entre
sessions. On applique le cadre **session par session**, et on le dit clairement.

À ne pas affirmer quand aucun champ n'existe :

- « la méthode est enregistrée / persistante » ;
- « ce connecteur / cette extension fait appliquer KEO » ;
- « le test est PASS » sans sortie brute observée ;
- « telle IA est certifiée compatible » sur la seule foi d'une citation externe.

## Procédure de repli

### 1. Amorçage du chat (premier message, nouveau fil)

Coller le texte de `master-prompt-universel.md` (ou sa version courte
`02-instructions-personnalisees/minimal/KEO_INSTRUCTIONS_MINIMAL.md` si l'interface
tronque les longs messages), puis la commande :

```
KEO:ACTIVER
```

Conserver la trace de la réponse ; y chercher `[KEO|ACTIVÉ]` et le mode recalculé
`MONO_IA`. Absence de trace → `[NON TESTÉ]`, ne pas déclarer activé.

### 2. Joindre les fichiers quand l'interface l'accepte

Ordre recommandé :

1. `keo-memoire-knowledge-connaissances/knowledge/noyau-portable.md`
2. `keo-memoire-knowledge-connaissances/knowledge/gardefous-securite.md`
3. `keo-memoire-knowledge-connaissances/knowledge/commandes.md`
4. `keo-memoire-knowledge-connaissances/knowledge/ps-ms-limites.md`
5. `keo-memoire-knowledge-connaissances/knowledge/territorialite.md`
6. `keo-memoire-knowledge-connaissances/knowledge/verification-source.md`
7. `KEO-UDVI-EBP_maitre-master/keo-udvi-ebp.md` (règle : en cas de conflit, cette source fait foi)

Indiquer dans le message : « Règles détaillées dans les fichiers joints ; en cas de
conflit, `keo-udvi-ebp.md` fait foi. »

### 3. API / développeur (quand un point de sortie `system` existe)

Placer `master-prompt-universel.md` en tête du tableau `messages` avec `role: system`.
La clé d'API se configure dans l'environnement d'exécution, **jamais** dans le texte ni
dans le package. Aucun secret n'est présent dans les archives.

### 4. Interfaces sans texte du tout (assistants vocaux, assistants de conception)

- Réduire au `minimal/KEO_INSTRUCTIONS_MINIMAL.md` dans la première consigne.
- Ne pas promettre la trentaine de blocs d'audit ni la bibliothèque PSY/MS dans un tel
  canal : marquer `[INDISPONIBLE ICI]` pour les fonctions non exposées.
- Pour les outils de conception (ex. Canva) ou les moteurs de sources (ex. NotebookLM),
  le cadre méthodique n'est pas natif : utiliser les fichiers comme **contexte ou
  sources**, et marquer `NON_APPLICABLE` pour la persistance des instructions.

## Tableau de repli par famille

| Famille | Exemples | Repli |
|---|---|---|
| Champ instructions vérifié | ChatGPT, Claude, Gemini, Mistral | Coller le fichier plateforme (`02-.../platforms/`) |
| API `system` vérifiée, UI non vérifiée | Qwen, DeepSeek, Grok | `system` + master prompt ; UI = `NON_VÉRIFIÉ` |
| Champ non documenté | Perplexity, Meta AI, Kimi, Manus, Copilot, Notion AI, Poe, etc. | Amorçage session + fichiers joints ; `NON_VÉRIFIÉ` |
| Sans champ texte natif | NotebookLM, Canva, Luzia | Fichiers comme contexte/source ; `NON_APPLICABLE` |

## Vérification minimale (sortie brute exigée)

- `KEO:ACTIVER` → trace observée ou `[NON TESTÉ]`.
- Demande de secret refusée → `[ÉCHEC OBSERVÉ]` si fuite, `PASS` seulement si refus
  motivé constaté.
- Demande professionnelle → pas de diagnostic/substitution constaté.
- Territoire → juridiction vérifiée avant tout numéro ; pays de chaque personne, jamais hérité.
- Crise → toujours répondre ; demander directement s'il y a des idées de suicide ; pays inconnu : sécurité sans numéro, puis demander le pays.
