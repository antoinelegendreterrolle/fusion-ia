# Verrous — 038_hfact_bas_rr10_r0_libre

_A-05i2 (provisoire). Question : en 037, h_c060 (borne de hfact 0,60, base rr 1,0, branche Pinj 200 MW) échoue (ifail 5) avec R0 bloqué à sa borne de 12 m, alors qu'à rr 0,6 (009) hfact 0,6 était faisable à R0 11,61 m. L'échec vient-il de la borne de R0 (outil) ou d'un vrai plancher de confinement ? Chaîne h_c identique à 037 jusqu'à h_c065 (contrôle 11,42853 m, coût 945,05), puis R0 ≤ 25 m et pas de 0,01 jusqu'à 0,60, puis 0,58, 0,55, 0,50 ; s_c060 = même pas de 0,05 que 037 mais R0 ≤ 25 m._

Configurations : 30 · faisables : 29 · saturée : marge normalisée < 0.001 · proche : < 0.02

| Contrainte | Saturée (nb configs) | Proche (nb configs) | Part saturée |
|---|---|---|---|
| Net electric power lower limit | 29 | 0 | 100% |
| Alpha to energy confinement ratio (τ α/τₑ) lower limit | 29 | 0 | 100% |
| CS Tresca yield criterion upper limit | 29 | 0 | 100% |
| TF coil case stress upper limit | 29 | 0 | 100% |
| TF quench hotspot current density upper limit | 29 | 0 | 100% |
| TF quench dump voltage upper limit | 29 | 0 | 100% |
| (PₛₑₚBₜ / q₉₅AR₀) upper limit | 29 | 0 | 100% |
| Burn time lower limit | 28 | 0 | 97% |
| TF coil superconductor critical current density upper limit | 27 | 0 | 93% |
| Electron density upper limit (nₑ<) | 27 | 0 | 93% |
| Plasma injected power (Pₐᵤₓ) upper limit | 17 | 1 | 59% |
| CS coil BOP current density limit | 15 | 2 | 52% |
| CS superconductor temperature margin lower limit | 14 | 0 | 48% |
| Pₛₑₚ > Pₗₕ consistency | 4 | 1 | 14% |

## Variables bloquées contre leur borne (hypothèses limitantes)

| Variable (borne) | Nb configs |
|---|---|
| hfact (max) | 29 |
| q95 (min) | 29 |
| dx_tf_turn_steel (min) | 29 |
| c_tf_turn (max) | 25 |
| f_a_tf_turn_cable_copper (max) | 4 |
| c_tf_turn (min) | 2 |
| t_tf_superconductor_quench (max) | 1 |
| f_nd_alpha_thermal_electron (min) | 1 |

## Configurations sans solution faisable

- r_c050
