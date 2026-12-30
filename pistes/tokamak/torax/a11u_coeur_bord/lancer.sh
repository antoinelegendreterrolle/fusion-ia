#!/bin/bash
# A-11u : calculs TORAX (géométrie SPARC publiée, réglages de d1/d2 de A-11d et de A-11w).
# Lancer depuis la racine du dépôt : bash pistes/tokamak/torax/a11u_coeur_bord/lancer.sh [noms...]
cd "$(dirname "$0")"
PY=../../../../.venv-torax/bin/python
COMMUN="--t_final 14 --max_steps 40000 --t_bascule 4 --s_critical 0.05 --fenetre 8"
MB=${MB:-1.0}
declare -A CAS=(
  [u1_qlknn_f100]="--frac 1.0"
  [u2_qlknn_f050]="--frac 0.5"
  [u3_qlknn_f0667]="--frac 0.6666666666666666"
  [u4_sansetg_f100]="--frac 1.0 --transport sans_etg"
  [u5_sansetg_f050]="--frac 0.5 --transport sans_etg"
  [u6_bgb_f100]="--frac 1.0 --transport bgb --mult_bgb $MB"
  [u7_bgb_f050]="--frac 0.5 --transport bgb --mult_bgb $MB"
  [u8_bgb_f100_sans_scie]="--frac 1.0 --transport bgb --mult_bgb $MB --sans_scie"
  [u9_bgb_f050_sans_scie]="--frac 0.5 --transport bgb --mult_bgb $MB --sans_scie"
  [u10_qlknn_f100_sans_scie]="--frac 1.0 --sans_scie"
  [u11_qlknn_f050_sans_scie]="--frac 0.5 --sans_scie"
  [u12_tglfnn_f100]="--frac 1.0 --transport tglfnn"
  [u13_tglfnn_f050]="--frac 0.5 --transport tglfnn"
)
for nom in "${@:-${!CAS[@]}}"; do
  $PY -I cas_u.py --nom "$nom" $COMMUN ${CAS[$nom]} > "log_$nom.txt" 2>&1
  tail -1 "log_$nom.txt"
done
