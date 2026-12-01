#!/usr/bin/env bash
# Liste les campagnes à calculer : un campagne.json sans resultats.csv.
# Pour relancer une campagne : supprimer son resultats.csv et pousser.
set -euo pipefail
cd "$(dirname "$0")/.."
for d in pistes/tokamak/campagnes/*/; do
  d="${d%/}"
  if [ -f "$d/campagne.json" ] && [ ! -f "$d/resultats.csv" ]; then
    echo "$d"
  fi
done
