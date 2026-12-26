# Verrous — 082_betatot_figure7_densite_q95

_A-05i16, recalcul apres bascule de references/large_tokamak_rr10_IN.DAT au beta total (i_beta_component = 0, limite 4 li = 3,6 sur le betaN total). Configurations copiees a l'identique de 056_figure7_densite_q95 (les 52 configurations). Question : que deviennent les conclusions de 056_figure7_densite_q95 (addition des leviers densite et q95, palier de q95) quand la limite porte sur le beta total ? Attendu : points a betaN total <= 3,6 dans 056_figure7_densite_q95 inchanges (bruit <= 0,04 %), points au-dessus plafonnes a 3,6 avec un R0 et un cout plus eleves (072 : densite x2 +1,39 % de capex, densite x2 + q95 2,0 +3,67 %). Comparaison point par point avec 056_figure7_densite_q95._

Configurations : 52 · faisables : 50 · saturée : marge normalisée < 0.001 · proche : < 0.02

| Contrainte | Saturée (nb configs) | Proche (nb configs) | Part saturée |
|---|---|---|---|
| TF coil superconductor critical current density upper limit | 50 | 0 | 100% |
| Alpha to energy confinement ratio (τ α/τₑ) lower limit | 50 | 0 | 100% |
| Electron density upper limit (nₑ<) | 50 | 0 | 100% |
| Net electric power lower limit | 50 | 0 | 100% |
| CS Tresca yield criterion upper limit | 50 | 0 | 100% |
| Burn time lower limit | 50 | 0 | 100% |
| CS superconductor temperature margin lower limit | 50 | 0 | 100% |
| TF quench hotspot current density upper limit | 50 | 0 | 100% |
| (PₛₑₚBₜ / q₉₅AR₀) upper limit | 50 | 0 | 100% |
| TF quench dump voltage upper limit | 48 | 0 | 96% |
| TF coil case stress upper limit | 43 | 1 | 86% |
| ⟨β⟩ upper limit | 34 | 1 | 68% |

## Variables bloquées contre leur borne (hypothèses limitantes)

| Variable (borne) | Nb configs |
|---|---|
| hfact (max) | 50 |
| dx_tf_turn_steel (min) | 46 |
| q95 (min) | 16 |
| c_tf_turn (max) | 11 |
| dr_tf_nose_case (min) | 7 |
| dr_tf_wp_with_insulation (min) | 7 |
| c_tf_turn (min) | 2 |

## Configurations sans solution faisable

- b_dn1_20
- b_dn1_30
