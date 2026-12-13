# Verrous — 039_hfact_plancher_rr10

_A-05i3 (provisoire). Question : à rr 1,0 (base large_tokamak_rr10_IN.DAT, R0 ≤ 25 m), 038 trouve le grand tokamak faisable jusqu'à hfact 0,55 (r_c055, R0 13,3447 m, coût 1256,38) mais r_c050 (pas de 0,05) échoue (ifail 5, R0 15,12 m, Pnet −27 %, divertor −24 %). Où est le vrai plancher de hfact ? Chaîne de 038 refaite jusqu'à r_c055 (contrôle), puis pas de 0,01 de 0,54 à 0,50 (t_c*), et deux pas parallèles depuis r_c055 (p_c053, p_c051). Quelle contrainte casse en premier ?_

Configurations : 35 · faisables : 34 · saturée : marge normalisée < 0.001 · proche : < 0.02

| Contrainte | Saturée (nb configs) | Proche (nb configs) | Part saturée |
|---|---|---|---|
| (PₛₑₚBₜ / q₉₅AR₀) upper limit | 34 | 0 | 100% |
| Net electric power lower limit | 34 | 0 | 100% |
| CS Tresca yield criterion upper limit | 34 | 0 | 100% |
| TF quench hotspot current density upper limit | 34 | 0 | 100% |
| TF coil case stress upper limit | 34 | 0 | 100% |
| TF quench dump voltage upper limit | 34 | 0 | 100% |
| Alpha to energy confinement ratio (τ α/τₑ) lower limit | 29 | 5 | 85% |
| Burn time lower limit | 27 | 0 | 79% |
| TF coil superconductor critical current density upper limit | 26 | 0 | 76% |
| Electron density upper limit (nₑ<) | 26 | 0 | 76% |
| CS coil BOP current density limit | 20 | 2 | 59% |
| Plasma injected power (Pₐᵤₓ) upper limit | 17 | 1 | 50% |
| CS superconductor temperature margin lower limit | 14 | 0 | 41% |
| Pₛₑₚ > Pₗₕ consistency | 9 | 1 | 26% |

## Variables bloquées contre leur borne (hypothèses limitantes)

| Variable (borne) | Nb configs |
|---|---|
| hfact (max) | 34 |
| q95 (min) | 34 |
| dx_tf_turn_steel (min) | 29 |
| c_tf_turn (max) | 25 |
| t_tf_superconductor_quench (max) | 7 |
| f_nd_alpha_thermal_electron (min) | 7 |
| f_a_tf_turn_cable_copper (max) | 7 |
| dr_cs (min) | 5 |
| dr_tf_nose_case (min) | 2 |
| c_tf_turn (min) | 2 |

## Configurations sans solution faisable

- t_c050
