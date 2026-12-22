# Verrous — 059_figure7_betaN_saisi

_A-05i12 (suite de 058). Diagnostic : dans PROCESS v3.4.2, i_beta_norm_max vaut 1 par defaut (Wesson, beta_norm_max = 4 x ind_plasma_internal_norm = 4 x 0,9 = 3,6) ; la valeur beta_norm_max 3,0 de large_tokamak_rr10_IN.DAT est ecrasee, d'ou l'effet nul de 058. Ici i_beta_norm_max 0 (valeur saisie). Controle : u_bn3_60 (saisie 3,6) doit redonner d_dn2_q2_00. Question : a densite x2 et q95 borne 2,0 (figure 7, capex), en relachant la limite de beta thermique 3,6 -> 3,8 -> 4,0 -> 4,25 -> 4,5 -> 5,0 (chaine b_, departs paralleles pb_), combien gagne le capex, q95 redescend-il vers 2,0, quel verrou prend le relais (bobine TF, divertor, tau_alpha/tau_E) ? Et que coute la limite 3,0 que la base croyait imposer (l_ : densite x2 avec et sans q95 2,0, densite x1) ? Controle k_c7_bn5_00 : gain nul attendu._

Configurations : 16 · faisables : 12 · saturée : marge normalisée < 0.001 · proche : < 0.02

| Contrainte | Saturée (nb configs) | Proche (nb configs) | Part saturée |
|---|---|---|---|
| TF coil superconductor critical current density upper limit | 12 | 0 | 100% |
| TF quench hotspot current density upper limit | 12 | 0 | 100% |
| (PₛₑₚBₜ / q₉₅AR₀) upper limit | 12 | 0 | 100% |
| Alpha to energy confinement ratio (τ α/τₑ) lower limit | 12 | 0 | 100% |
| CS Tresca yield criterion upper limit | 12 | 0 | 100% |
| Burn time lower limit | 12 | 0 | 100% |
| CS superconductor temperature margin lower limit | 12 | 0 | 100% |
| Net electric power lower limit | 12 | 0 | 100% |
| Electron density upper limit (nₑ<) | 10 | 0 | 83% |
| TF quench dump voltage upper limit | 10 | 0 | 83% |
| TF coil case stress upper limit | 9 | 0 | 75% |
| ⟨β⟩ upper limit | 5 | 1 | 42% |

## Variables bloquées contre leur borne (hypothèses limitantes)

| Variable (borne) | Nb configs |
|---|---|
| hfact (max) | 12 |
| dx_tf_turn_steel (min) | 12 |
| c_tf_turn (max) | 6 |
| q95 (min) | 5 |
| dr_tf_nose_case (min) | 3 |
| dr_tf_wp_with_insulation (min) | 3 |
| c_tf_turn (min) | 2 |

## Configurations sans solution faisable

- b_bn4_00
- b_bn4_25
- b_bn4_50
- b_bn5_00
