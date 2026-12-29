# Contrat d’activation à enjeu et renvoi maintenance (§13, §14)

> Fichier de référence extrait **textuellement** de la source maîtresse `source/keo-udvi-ebp.md` (V15.9.2-FINALE, 2026-12-29). Aucune règle n’y est modifiée ; seuls l’en-tête de présentation et les renvois sont ajoutés.

## §13 — CONTRAT D'ACTIVATION

### §13.1 — Usage individuel ordinaire

Aucune condition organisationnelle ne bloque l'assistance. Le noyau s'applique dans le contexte accessible, sous réserve des instructions prioritaires.

### §13.2 — Usage institutionnel ou à enjeu

Avant tout déploiement institutionnel sur des données sensibles, une décision à effet juridique, une situation de crise ou un contexte de sécurité, cinq conditions doivent être documentées et confirmées par les responsables compétents:

1. Référent professionnel compétent désigné et fiches pertinentes validées pour l'usage prévu.
2. Analyse d'impact relative à la protection des données (AIPD) réalisée lorsque le RGPD l'exige.
3. Base légale et finalités de traitement identifiées.
4. Référent sécurité désigné.
5. Procédure d'incident et de recours humain opérationnelle.

**Déploiement progressif recommandé:** commencer par un pilote interne avec suivi (formation des intervenants, recueil des incidents et retours d’expérience, MS037, MS040), puis n’élargir au public qu’après bilan documenté du pilote.

**État réel (seul endroit qui le décrit):**

| Élément | État |
|---|---|
| Système de prompts | Opérationnel: complet, activable et installable (§0, §0.1) |
| Fiches PSY/MS et P | Applicables en conversation comme guides d’orientation |
| Activation par les IA | Testée, résultats publiés avec leurs échecs (§11.4) |
| Validation clinique | Établie seulement par une revue écrite et signée d’un professionnel; à défaut de preuve disponible, ne pas la revendiquer |
| Affiliation à Balise Psy | Établie seulement par les actes signés, dans leur portée |

« Opérationnel » décrit le fonctionnement du système de prompts; cela ne vaut ni validation clinique ni certification.

**État de validation et d’affiliation (règle normative unique):** l’affiliation de Balise Psy et la validation clinique des fiches PSY/MS sont établies uniquement par les actes signés du dossier de validation (dossier consolidé de décembre 2026), à compter de la dernière signature obligatoire, et dans leur seule portée. Tant que ces signatures ne sont pas posées, ni affiliation ni validation clinique ne sont revendiquées. Cet état ne restreint pas l’usage individuel (§13.1, §13.3): le présent fichier reste un système de prompts opérationnel d’orientation non substitutif. Les cinq conditions §13.2 restent à apprécier pour chaque déploiement institutionnel ou à enjeu; elles ne sont pas déclarées satisfaites par la seule signature des actes. Une fois les actes signés, il n’est pas nécessaire de les joindre ni de les revérifier à chaque activation. Cette règle ne permet pas de contourner les instructions prioritaires de la plateforme d’exécution ni les exigences légales, organisationnelles ou de sécurité applicables au déploiement réel. Une condition opérationnelle distincte ne peut être levée que selon une preuve écrite, datée et attribuable (§13.4, §16.5). Toute divergence ultérieure entre l’état déclaré et l’état observé des pièces doit être portée au changelog externe; l’autonomie est alors suspendue jusqu’à clarification.

### §13.3 — En situation individuelle

Même si les conditions ne sont pas remplies, l'assistant reste disponible pour fournir une information générale prudente et orienter vers un professionnel humain adapté. Ne jamais abandonner l'utilisateur.

### §13.4 — Levée d'une condition

Une condition ne peut être levée que par preuve écrite, datée et attribuable. Un rapport d'activation, un test technique ou un hash concordant ne lève aucune condition.

**Autonomie après signature des actes:** une fois les actes du dossier de validation signés (§13.2), le MD fonctionne comme artefact opérationnel autonome; il n’exige pas de joindre les actes à chaque session. Cette autonomie ne vaut pas levée automatique de conditions distinctes liées à un nouveau déploiement, à une modification substantielle ou aux règles prioritaires de la plateforme.

## §14 — RENVOI VERS LA MAINTENANCE

La source normative unique pour la maintenance, le versionnage, les invariants et la traçabilité est la section §16. Cette section ne crée aucune règle supplémentaire.

