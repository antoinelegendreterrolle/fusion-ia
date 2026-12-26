# Verrous — 084_betatot_relecture_rr10_verrous

_A-05i16, recalcul apres bascule de references/large_tokamak_rr10_IN.DAT au beta total (i_beta_component = 0, limite 4 li = 3,6 sur le betaN total). Configurations copiees a l'identique de 037_relecture_rr10_verrous (controles ref*, chaines hf, q et dnh ; chaines champ TF, hfact bas et puissance omises (betaN total <= 2,96)). Question : que deviennent les conclusions de 037_relecture_rr10_verrous (figure R0, relecture des verrous rr 1,0 : hfact, q95, densite) quand la limite porte sur le beta total ? Attendu : points a betaN total <= 3,6 dans 037_relecture_rr10_verrous inchanges (bruit <= 0,04 %), points au-dessus plafonnes a 3,6 avec un R0 et un cout plus eleves (072 : densite x2 +1,39 % de capex, densite x2 + q95 2,0 +3,67 %). Comparaison point par point avec 037_relecture_rr10_verrous._

Configurations : 32 · faisables : 32 · saturée : marge normalisée < 0.001 · proche : < 0.02

| Contrainte | Saturée (nb configs) | Proche (nb configs) | Part saturée |
|---|---|---|---|
| Electron density upper limit (nₑ<) | 32 | 0 | 100% |
| TF coil superconductor critical current density upper limit | 32 | 0 | 100% |
| TF quench dump voltage upper limit | 32 | 0 | 100% |
| CS superconductor temperature margin lower limit | 32 | 0 | 100% |
| Alpha to energy confinement ratio (τ α/τₑ) lower limit | 32 | 0 | 100% |
| CS Tresca yield criterion upper limit | 32 | 0 | 100% |
| Net electric power lower limit | 32 | 0 | 100% |
| Burn time lower limit | 32 | 0 | 100% |
| (PₛₑₚBₜ / q₉₅AR₀) upper limit | 32 | 0 | 100% |
| TF coil case stress upper limit | 32 | 0 | 100% |
| TF quench hotspot current density upper limit | 32 | 0 | 100% |
| Plasma injected power (Pₐᵤₓ) upper limit | 22 | 0 | 69% |
| ⟨β⟩ upper limit | 10 | 3 | 31% |

## Variables bloquées contre leur borne (hypothèses limitantes)

| Variable (borne) | Nb configs |
|---|---|
| hfact (max) | 32 |
| c_tf_turn (max) | 32 |
| dx_tf_turn_steel (min) | 31 |
| q95 (min) | 22 |
| dr_tf_wp_with_insulation (min) | 1 |
