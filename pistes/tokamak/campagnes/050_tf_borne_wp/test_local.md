# Test local de la campagne 050 (2026-12-19, 5 configurations, `runs/` non versionné)

But : vérifier que la campagne est bien formée et que les nouvelles colonnes du moteur
(`B_pk_T`, `B_pk_sym_T`, `dr_tf_wp_m`, `c_tf_turn_A`, `dx_tf_turn_steel_m`) sont lues dans le MFILE.
PROCESS v3.4.2 installé par `scripts/setup.sh process`, 2 workers. Ces chiffres ne servent pas à
conclure : ils seront remplacés par `resultats.csv` calculé par GitHub Actions.

| config | R0 (m) | coût (m$/kWh) | B_pk_T | B_pk_sym_T | dr_tf_wp_m | marge contrainte 25 |
|---|---|---|---|---|---|---|
| ref | 8,347284 | 535,449 | 11,0578 | 10,6944 | 0,48242 | 0,2102 |
| r14 | 8,343682 | 534,870 | 11,0372 | 10,6755 | 0,48115 | 0,2116 |
| r15 | 8,343681 | 534,870 | 11,0372 | 10,6755 | 0,48115 | 0,2642 |
| r20 | 8,343681 | 534,870 | 11,0372 | 10,6755 | 0,48115 | 0,4481 |
| w35 | 8,343681 | 534,870 | 11,0372 | 10,6755 | 0,48115 | 0,4481 |

Contrôles :
- `B_pk_T` = plafond × (1 − marge de la contrainte 25) : 14 × (1 − 0,2102) = 11,057 (`ref`) ;
  20 × (1 − 0,4481) = 11,038 (`r20`). La colonne est bien le champ de la contrainte 25
  (`b_tf_inboard_peak_with_ripple`, `core/solver/constraints.py` de PROCESS v3.4.2).
- `ref` local 8,347284 m contre 8,347724 m sur GitHub Actions (035-043) : −0,005 %, dans la
  tolérance de 0,1 % de S-01 (écart de plate-forme, à surveiller sur le `ref` de 050).
- Sur la base rr 1,0 et à R0 libre, `dr_tf_wp` reste à 0,481 m, au-dessus de la borne 0,40 m :
  `w35` est un contrôle (borne non active) ; la question porte sur les séries `iw`, `iew`, `t`.
