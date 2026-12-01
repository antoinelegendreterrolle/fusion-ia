#!/usr/bin/env bash
# Campagnes revenues de GitHub Actions et pas encore analysées, ou en échec.
set -euo pipefail
cd "$(dirname "$0")/.."
for d in pistes/tokamak/campagnes/*/; do
  d="${d%/}"
  [ -f "$d/ECHEC_CI.md" ] && echo "ECHEC     $d (voir $d/ECHEC_CI.md)"
  if [ -f "$d/resultats.csv" ] && [ ! -f "$d/analyse.md" ]; then
    echo "A_ANALYSER $d"
  fi
done
exit 0
