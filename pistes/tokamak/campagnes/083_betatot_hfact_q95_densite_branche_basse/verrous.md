# Verrous — 083_betatot_hfact_q95_densite_branche_basse

_A-05i16, recalcul apres bascule de references/large_tokamak_rr10_IN.DAT au beta total (i_beta_component = 0, limite 4 li = 3,6 sur le betaN total). Configurations copiees a l'identique de 044_hfact_q95_densite_branche_basse (controles ref*, chaines l_dn et l_q ; chaines hfact omises (betaN total <= 2,90)). Question : que deviennent les conclusions de 044_hfact_q95_densite_branche_basse (figure R0, branche Pinj 75 MW, chaines densite et q95) quand la limite porte sur le beta total ? Attendu : points a betaN total <= 3,6 dans 044_hfact_q95_densite_branche_basse inchanges (bruit <= 0,04 %), points au-dessus plafonnes a 3,6 avec un R0 et un cout plus eleves (072 : densite x2 +1,39 % de capex, densite x2 + q95 2,0 +3,67 %). Comparaison point par point avec 044_hfact_q95_densite_branche_basse._

Configurations : 33 · faisables : 33 · saturée : marge normalisée < 0.001 · proche : < 0.02

| Contrainte | Saturée (nb configs) | Proche (nb configs) | Part saturée |
|---|---|---|---|
| CS superconductor temperature margin lower limit | 33 | 0 | 100% |
| Burn time lower limit | 33 | 0 | 100% |
| TF coil superconductor critical current density upper limit | 33 | 0 | 100% |
| (PₛₑₚBₜ / q₉₅AR₀) upper limit | 33 | 0 | 100% |
| TF quench dump voltage upper limit | 33 | 0 | 100% |
| TF quench hotspot current density upper limit | 33 | 0 | 100% |
| CS Tresca yield criterion upper limit | 33 | 0 | 100% |
| Alpha to energy confinement ratio (τ α/τₑ) lower limit | 33 | 0 | 100% |
| Net electric power lower limit | 33 | 0 | 100% |
| TF coil case stress upper limit | 33 | 0 | 100% |
| Electron density upper limit (nₑ<) | 33 | 0 | 100% |
| Plasma injected power (Pₐᵤₓ) upper limit | 24 | 0 | 73% |
| ⟨β⟩ upper limit | 13 | 3 | 39% |

## Variables bloquées contre leur borne (hypothèses limitantes)

| Variable (borne) | Nb configs |
|---|---|
| hfact (max) | 33 |
| dx_tf_turn_steel (min) | 33 |
| c_tf_turn (max) | 33 |
| q95 (min) | 21 |
| dr_tf_wp_with_insulation (min) | 1 |
