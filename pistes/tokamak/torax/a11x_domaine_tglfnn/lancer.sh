#!/bin/bash
# A-11x : refait u12/u13 de A-11u (TGLFNN-UKAEA, géométrie SPARC publiée) en enregistrant les entrées du réseau.
# Prérequis tant que la PR #9 n'est pas fusionnée :
#   git checkout origin/claude/a11d-geometrie-sparc -- pistes/tokamak/torax/a11d_geometrie_sparc
cd "$(dirname "$0")"
PY=../../../../.venv-torax/bin/python
COMMUN="--t_final 14 --max_steps 40000 --t_bascule 4 --s_critical 0.05 --fenetre 8 --transport tglfnn"
declare -A CAS=( [x12_tglfnn_f100]="--frac 1.0" [x13_tglfnn_f050]="--frac 0.5" [x14_tglfnn_f100_borne]="--frac 1.0" [x15_tglfnn_f050_borne]="--frac 0.5" )
for nom in "${@:-${!CAS[@]}}"; do
  B=0; [[ $nom == *_borne ]] && B=1
  A11X_BORNER=$B $PY -I cas_x.py --nom "$nom" $COMMUN ${CAS[$nom]} > "log_$nom.txt" 2>&1
  tail -1 "log_$nom.txt"
done
