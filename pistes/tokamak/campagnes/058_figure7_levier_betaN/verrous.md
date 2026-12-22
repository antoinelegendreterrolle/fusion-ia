# Verrous — 058_figure7_levier_betaN

_A-05i11. Figure de merite 7 (capex), base large_tokamak_rr10_IN.DAT. Campagne 056 : a densite x2,0 (f_nd_plasma_electron_limit_max) et q95 borne 2,0, la limite de beta (beta_norm_max 3,0, i_beta_component 1 : beta thermique) sature et arrete le levier q95 (q95 effectif 2,739, capex 8339,34 contre 7760,12 attendus par addition). Question : en relachant beta_norm_max 3,0 -> 3,25 -> 3,5 -> 3,75 -> 4,0 (chaine b_ depuis d_dn2_q2_00, departs paralleles pb_), combien gagne le capex, le q95 effectif redescend-il vers 2,0, et quel verrou prend le relais (bobine TF, divertor, tau_alpha/tau_E, puissance L-H) ? Decomposition : densite x2 sans borne q95 (n_dn2_bn*) et controle a densite x1 (k_c7_bn*, beta non saturee en 056 : gain attendu nul). Chaine de depart ref -> c7 -> p7_dn2_00 -> d_dn2_q2_00 = configurations de 056._

Configurations : 14 · faisables : 14 · saturée : marge normalisée < 0.001 · proche : < 0.02

| Contrainte | Saturée (nb configs) | Proche (nb configs) | Part saturée |
|---|---|---|---|
| TF coil case stress upper limit | 14 | 0 | 100% |
| CS Tresca yield criterion upper limit | 14 | 0 | 100% |
| TF quench dump voltage upper limit | 14 | 0 | 100% |
| Net electric power lower limit | 14 | 0 | 100% |
| TF quench hotspot current density upper limit | 14 | 0 | 100% |
| (PₛₑₚBₜ / q₉₅AR₀) upper limit | 14 | 0 | 100% |
| CS superconductor temperature margin lower limit | 14 | 0 | 100% |
| Electron density upper limit (nₑ<) | 14 | 0 | 100% |
| Alpha to energy confinement ratio (τ α/τₑ) lower limit | 14 | 0 | 100% |
| TF coil superconductor critical current density upper limit | 14 | 0 | 100% |
| Burn time lower limit | 14 | 0 | 100% |
| ⟨β⟩ upper limit | 7 | 0 | 50% |

## Variables bloquées contre leur borne (hypothèses limitantes)

| Variable (borne) | Nb configs |
|---|---|
| hfact (max) | 14 |
| dx_tf_turn_steel (min) | 14 |
| q95 (min) | 7 |
| c_tf_turn (max) | 4 |
