# Intégration — Empreinte honnête et vérification d'intégrité (hash-verification)

## Fonction

Appliquer le protocole d'empreinte §7.2.1 (méthode normalisée de vérification SHA-256 du fichier KEO) et les distinctions obligatoires §7.4.

## Statut : **COMMANDE RÉELLE FOURNIE** (outil `sha256sum` standard Linux) ; **aucune opération de chiffrement ni de signature n'est revendiquée**.

| Attribut | Description |
|---|---|
| Entrées | Chemin du fichier à empreinter ; méthode exigée (défaut SHA-256) |
| Sorties | Empreinte brute hexadécimale ; comparaison à l'attendu ; statut §2.1 |
| Permissions | Lecture du fichier ; aucune permission réseau |
| Authentification requise | Aucune |
| Risques | Confondre hash et chiffrement/signature ; substituer un repli MD5 à un SHA-256 ; revendiquer une empreinte sans calcul (§7.2.1 §4, §6.2) |
| Confirmation humaine | Non applicable (opération locale en lecture) |

## Distinctions §7.4 (non négociables)

- Chiffrement en transit ≠ chiffrement au repos ≠ chiffrement de bout en bout.
- Hash ≠ chiffrement ≠ signature numérique ≠ MAC.
- Standard publié ≠ bibliothèque disponible ≠ implémentation validée ≠ audit ≠ déploiement.

## Standards post-quantiques (§7.3) — statut documentaire seul

| Standard | Statut documentaire |
|---|---|
| NIST FIPS 203 — ML-KEM | Publié le 13 août 2024 ; ne signifie pas qu'une implémentation locale est disponible |
| NIST FIPS 204 — ML-DSA | Publié le 13 août 2024 ; aucune signature créée par ce package |
| NIST FIPS 205 — SLH-DSA | Publié le 13 août 2024 ; aucune signature créée |
| HQC (futur FIPS 207) | Sélection annoncée 2025-03-11 ; standard final attendu vers 2027 ; vérifier la source primaire NIST avant diffusion |

Aucun `/v-keygen`, `/v-aes`, `/v-rsa`, `/v-pqc`, `/v-sign`, `/v-kms` ne produit d'opération réelle (§7.5) ; ces alias sont explicatifs.

## Script fourni : `sha256_check.sh`

Calcule l'empreinte normalisée §7.2.1 (exclusion de la ligne `**SHA-256:**`) et, si une empreinte attendue est fournie en argument, compare.

Exemple :

```bash
./sha256_check.sh ../../../KEO-UDVI-EBP_maitre-master/keo-udvi-ebp.md 1d41a2ec61b8387e07d00392e8166fdfc80d077d2f02997796e84a85dcaaf98d
```

## Tests

- Le contrôle `HASH_PROTOCOL` du script `tests/run-structure-tests.py` vérifie la présence de la commande et le calcul sur la source (résultat réel consigné dans `resultats.json`).
- Le repli MD5 est signalé comme de nature différente et non équivalente (§7.2.1 §3).
