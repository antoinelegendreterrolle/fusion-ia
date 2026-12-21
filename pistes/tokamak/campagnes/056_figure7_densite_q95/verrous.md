# Verrous — 056_figure7_densite_q95

_A-05i10 (provisoire). Base large_tokamak_rr10, figure de mérite 7 (coût d'investissement), R0 5-12 m, Pnet 400 MWe. Question : les leviers densité (x2,0 : capex -19,20 % vs c7 en 048) et q95 minimal (2,0 : -9,02 %, palier dès 2,30) s'additionnent-ils ? Chaîne a_ : densité x2,0 fixe, q95 2,9 -> 2,0 depuis p7_dn2_00 ; chaîne b_ : q95 2,30 fixe, densité x1,1 -> x2,0 depuis f7_q2_30 ; départs parallèles d_. Addition stricte attendue : capex 10552,59 x 0,808 x 0,910 = 7759 environ. Le palier de q95 (bobine TF à ses dimensions minimales en 048 : dr_tf_wp_with_insulation, dr_tf_nose_case, c_tf_turn min) reste-t-il à 2,30 à densité x2,0 ? Lecture « encombrement TF » : boundl(140) 0,40 -> 0,30 -> 0,20 m puis c_tf_turn min 65 -> 40 kA (w_), et q95 1,9 ; contrôle w_c7_w20 (effet attendu nul)._

Configurations : 52 · faisables : 52 · saturée : marge normalisée < 0.001 · proche : < 0.02

| Contrainte | Saturée (nb configs) | Proche (nb configs) | Part saturée |
|---|---|---|---|
| Burn time lower limit | 52 | 0 | 100% |
| CS Tresca yield criterion upper limit | 52 | 0 | 100% |
| (PₛₑₚBₜ / q₉₅AR₀) upper limit | 52 | 0 | 100% |
| TF coil superconductor critical current density upper limit | 52 | 0 | 100% |
| Net electric power lower limit | 52 | 0 | 100% |
| Electron density upper limit (nₑ<) | 52 | 0 | 100% |
| TF quench hotspot current density upper limit | 52 | 0 | 100% |
| CS superconductor temperature margin lower limit | 52 | 0 | 100% |
| Alpha to energy confinement ratio (τ α/τₑ) lower limit | 51 | 1 | 98% |
| TF quench dump voltage upper limit | 44 | 1 | 85% |
| TF coil case stress upper limit | 38 | 1 | 73% |
| ⟨β⟩ upper limit | 25 | 1 | 48% |

## Variables bloquées contre leur borne (hypothèses limitantes)

| Variable (borne) | Nb configs |
|---|---|
| hfact (max) | 52 |
| dx_tf_turn_steel (min) | 44 |
| q95 (min) | 28 |
| dr_tf_wp_with_insulation (min) | 15 |
| dr_tf_nose_case (min) | 14 |
| c_tf_turn (min) | 8 |
| c_tf_turn (max) | 7 |
| f_a_tf_turn_cable_copper (max) | 1 |
