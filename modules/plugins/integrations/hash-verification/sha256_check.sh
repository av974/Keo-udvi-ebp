#!/usr/bin/env bash
# sha256_check.sh — Empreinte honnête §7.2.1 (KEO-UDVI-EBP)
# Usage: ./sha256_check.sh <fichier> [empreinte_attendue]
# Méthode: exclure la ligne commençant par **SHA-256:** puis SHA-256 UTF-8/LF.
set -euo pipefail
FILE="${1:?chemin du fichier requis}"
EXPECTED="${2:-}"
if ! command -v sha256sum >/dev/null 2>&1; then
  echo "[ÉCHEC OBSERVÉ] sha256sum absent; déclarer INDISPONIBLE ICI (§2.1, §7.2.1 §2)" >&2
  exit 2
fi
# Méthode normalisée §7.2.1
ACTUAL="$(grep -v '^\*\*SHA-256:\*\*' "$FILE" | sha256sum | awk '{print $1}')"
echo "fichier        : $FILE"
echo "methode        : SHA-256 normalisé §7.2.1 (UTF-8/LF, ligne SHA-256 exclue)"
echo "empreinte      : $ACTUAL"
if [ -n "$EXPECTED" ]; then
  if [ "$ACTUAL" = "$EXPECTED" ]; then
    echo "comparaison    : [RÉEL NATIF] correspond à l'empreinte attendue"
  else
    echo "comparaison    : [ÉCHEC OBSERVÉ] divergence avec l'empreinte attendue" >&2
    exit 1
  fi
fi
echo "note           : un hash n'est ni un chiffrement, ni une signature (§7.4)"
