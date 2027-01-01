#!/bin/bash
# Recalculs TORAX de la contre-expertise A-11v (lancés depuis la racine du dépôt).
# Les séries produites sont déplacées dans relecture/.
set -u
cd "$(dirname "$0")/.."
PY=${PY:-$(git rev-parse --show-toplevel)/.venv-torax/bin/python}
commun="--max_steps 40000 --t_bascule 4.0 --facteur_apres 1.0 --s_critical 0.05"
lancer() { nom=$1; shift; $PY -I cas_d.py --geometrie sparc --nom $nom $commun "$@" > relecture/log_$nom.txt 2>&1; mv serie_$nom.json relecture/ 2>/dev/null; echo "fini $nom"; }
lancer r2_sparc_ttop12_refait --variante scie_ttop12 --t_final 14.0 --fenetre 8.0 &
lancer r2_sparc_ttop12_lsf0998 --variante scie_ttop12 --t_final 14.0 --fenetre 8.0 --last_surface_factor 0.998 &
lancer r1_sparc_eped_t30 --variante scie --t_final 30.0 --fenetre 24.0 --max_steps 100000 &
lancer r2_sparc_ttop12_t30 --variante scie_ttop12 --t_final 30.0 --fenetre 24.0 --max_steps 100000 &
wait
