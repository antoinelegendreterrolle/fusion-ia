# Verrous — 048_figure7_leviers

_A-05i9 et A-05e (provisoire). Question : avec la figure de mérite 7 (coût d'investissement, i_figure_merit = 7, qui converge en 045 : c7 R0 8,343870 m, capex 10552,59, et c7_h ramène ref_h de la branche Pinj 200 MW à la branche Pinj 75 MW), que valent les leviers densité (x1,05 -> x2,0), q95 minimal (2,9 -> 2,0) et hfact (1,18 -> 0,86) en coût d'investissement à Pnet = 400 MWe ? Comparaison à 044 (figure R0) : l_dn1_20 capex 9727,77, l_dn2_00 9292,40, l_q2_60 9980,50, l_q2_00 10188,79. L'optimiseur évite-t-il les sauts de branche de 044 (x1,25 et q95 2,5) ? Chaînes depuis c7 et départs parallèles (p7_*). La figure 6 (coût de l'électricité) n'est pas utilisée : avec Pnet >= 400 MWe, elle agrandit la centrale (045 : Pnet 626 MWe)._

Configurations : 54 · faisables : 51 · saturée : marge normalisée < 0.001 · proche : < 0.02

| Contrainte | Saturée (nb configs) | Proche (nb configs) | Part saturée |
|---|---|---|---|
| Burn time lower limit | 51 | 0 | 100% |
| TF quench hotspot current density upper limit | 51 | 0 | 100% |
| CS Tresca yield criterion upper limit | 51 | 0 | 100% |
| (PₛₑₚBₜ / q₉₅AR₀) upper limit | 51 | 0 | 100% |
| Electron density upper limit (nₑ<) | 51 | 0 | 100% |
| TF coil superconductor critical current density upper limit | 51 | 0 | 100% |
| Net electric power lower limit | 51 | 0 | 100% |
| Alpha to energy confinement ratio (τ α/τₑ) lower limit | 50 | 1 | 98% |
| CS superconductor temperature margin lower limit | 46 | 1 | 90% |
| TF quench dump voltage upper limit | 45 | 0 | 88% |
| TF coil case stress upper limit | 44 | 1 | 86% |
| CS coil BOP current density limit | 6 | 4 | 12% |

## Variables bloquées contre leur borne (hypothèses limitantes)

| Variable (borne) | Nb configs |
|---|---|
| hfact (max) | 51 |
| q95 (min) | 51 |
| dx_tf_turn_steel (min) | 33 |
| c_tf_turn (max) | 22 |
| dr_tf_wp_with_insulation (min) | 10 |
| dr_tf_nose_case (min) | 7 |
| c_tf_turn (min) | 6 |
| f_a_tf_turn_cable_copper (max) | 3 |

## Configurations sans solution faisable

- f7_dn2_00
- f7_q2_10
- f7_q2_20
