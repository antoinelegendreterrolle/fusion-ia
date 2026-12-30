#!/bin/bash
# A-11w : calculs TORAX (géométrie SPARC publiée, réglages de d1/d2 de A-11d).
# Lancer depuis la racine du dépôt : bash pistes/tokamak/torax/a11w_sensibilite_piedestal/lancer.sh [noms...]
cd "$(dirname "$0")"
PY=../../../../.venv-torax/bin/python
COMMUN="--t_final 14 --max_steps 40000 --t_bascule 4 --s_critical 0.05 --fenetre 8"
declare -A CAS=(
  [w0_controle_f050]="--frac 0.5"
  [w1_f090]="--frac 0.9"
  [w2_f0833]="--frac 0.8333333333333334"
  [w3_f0667]="--frac 0.6666666666666666"
  [w4_f060]="--frac 0.6"
  [w5_f0667_s01]="--frac 0.6666666666666666 --s_critical 0.1"
  [w6_f0667_lsf0998]="--frac 0.6666666666666666 --last_surface_factor 0.998"
  [w7_f0667_sans_scie]="--frac 0.6666666666666666 --sans_scie"
  [w8_f0667_ne090]="--frac 0.6666666666666666 --dens_bord 0.9"
  [w9_f0667_zeff02]="--frac 0.6666666666666666 --dO 0.0035714285714285713"
  [w10_f100_sans_scie]="--frac 1.0 --sans_scie"
  [w11_f050_sans_scie]="--frac 0.5 --sans_scie"
)
for nom in "${@:-${!CAS[@]}}"; do
  # Les options propres au cas viennent après COMMUN : un --s_critical du cas l'emporte (argparse garde le dernier).
  $PY -I cas_w.py --nom "$nom" $COMMUN ${CAS[$nom]} > "log_$nom.txt" 2>&1
  tail -1 "log_$nom.txt"
done
