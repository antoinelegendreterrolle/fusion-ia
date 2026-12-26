# Verrous — 081_betatot_figure7_leviers

_A-05i16, recalcul apres bascule de references/large_tokamak_rr10_IN.DAT au beta total (i_beta_component = 0, limite 4 li = 3,6 sur le betaN total). Configurations copiees a l'identique de 048_figure7_leviers (les 54 configurations). Question : que deviennent les conclusions de 048_figure7_leviers (figure 7, leviers densite, q95 et hfact a 400 MWe) quand la limite porte sur le beta total ? Attendu : points a betaN total <= 3,6 dans 048_figure7_leviers inchanges (bruit <= 0,04 %), points au-dessus plafonnes a 3,6 avec un R0 et un cout plus eleves (072 : densite x2 +1,39 % de capex, densite x2 + q95 2,0 +3,67 %). Comparaison point par point avec 048_figure7_leviers._

Configurations : 54 · faisables : 53 · saturée : marge normalisée < 0.001 · proche : < 0.02

| Contrainte | Saturée (nb configs) | Proche (nb configs) | Part saturée |
|---|---|---|---|
| Net electric power lower limit | 53 | 0 | 100% |
| TF coil superconductor critical current density upper limit | 53 | 0 | 100% |
| TF quench hotspot current density upper limit | 53 | 0 | 100% |
| CS Tresca yield criterion upper limit | 53 | 0 | 100% |
| Burn time lower limit | 53 | 0 | 100% |
| Alpha to energy confinement ratio (τ α/τₑ) lower limit | 53 | 0 | 100% |
| (PₛₑₚBₜ / q₉₅AR₀) upper limit | 53 | 0 | 100% |
| Electron density upper limit (nₑ<) | 53 | 0 | 100% |
| CS superconductor temperature margin lower limit | 48 | 1 | 91% |
| TF quench dump voltage upper limit | 46 | 0 | 87% |
| TF coil case stress upper limit | 45 | 1 | 85% |
| ⟨β⟩ upper limit | 8 | 2 | 15% |
| CS coil BOP current density limit | 6 | 4 | 11% |

## Variables bloquées contre leur borne (hypothèses limitantes)

| Variable (borne) | Nb configs |
|---|---|
| hfact (max) | 53 |
| q95 (min) | 47 |
| dx_tf_turn_steel (min) | 34 |
| c_tf_turn (max) | 23 |
| dr_tf_wp_with_insulation (min) | 11 |
| dr_tf_nose_case (min) | 8 |
| c_tf_turn (min) | 7 |

## Configurations sans solution faisable

- f7_q2_20
