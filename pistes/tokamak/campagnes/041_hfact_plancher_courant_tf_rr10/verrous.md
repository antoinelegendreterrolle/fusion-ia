# Verrous — 041_hfact_plancher_courant_tf_rr10

_A-05i5 (provisoire). Question : à rr 1,0 (base large_tokamak_rr10_IN.DAT, R0 ≤ 25 m, 400 MWe), 040 montre que la falaise de coût de 039 à hfact 0,51 venait de la borne dr_cs ≥ 0,30 m (avec boundl(16) = 0,20 m : coût −15,1 % à 0,51) et trouve le grand tokamak faisable jusqu'à 0,49 (nd_c049, R0 15,4289 m) avec c_tf_turn sur sa borne max de 90 kA ; nd_c048 s'arrête sans aucun pas. (1) Que coûte la borne dr_cs aux points 0,55, 0,53 et 0,52 de 039 (e_, départs parallèles) ? (2) Avec c_tf_turn ≤ 150 kA (boundu(60), comme en 034), où est le plancher de hfact sous 0,49 (chaîne c_ par pas de 0,01 jusqu'à 0,40, chaîne q_ par pas de 0,02), et quelle contrainte prend le relais ? Contrôles : chaîne de 040 jusqu'à nd_c049._

Configurations : 53 · faisables : 50 · saturée : marge normalisée < 0.001 · proche : < 0.02

| Contrainte | Saturée (nb configs) | Proche (nb configs) | Part saturée |
|---|---|---|---|
| (PₛₑₚBₜ / q₉₅AR₀) upper limit | 50 | 0 | 100% |
| CS Tresca yield criterion upper limit | 50 | 0 | 100% |
| TF coil case stress upper limit | 50 | 0 | 100% |
| TF quench hotspot current density upper limit | 50 | 0 | 100% |
| TF quench dump voltage upper limit | 50 | 0 | 100% |
| Net electric power lower limit | 50 | 0 | 100% |
| CS coil BOP current density limit | 36 | 2 | 72% |
| Alpha to energy confinement ratio (τ α/τₑ) lower limit | 30 | 6 | 60% |
| Burn time lower limit | 27 | 0 | 54% |
| Electron density upper limit (nₑ<) | 26 | 2 | 52% |
| TF coil superconductor critical current density upper limit | 26 | 0 | 52% |
| Pₛₑₚ > Pₗₕ consistency | 25 | 1 | 50% |
| Plasma injected power (Pₐᵤₓ) upper limit | 17 | 1 | 34% |
| CS superconductor temperature margin lower limit | 14 | 0 | 28% |

## Variables bloquées contre leur borne (hypothèses limitantes)

| Variable (borne) | Nb configs |
|---|---|
| hfact (max) | 50 |
| q95 (min) | 50 |
| dx_tf_turn_steel (min) | 47 |
| c_tf_turn (max) | 26 |
| f_a_tf_turn_cable_copper (max) | 24 |
| t_tf_superconductor_quench (max) | 23 |
| f_nd_alpha_thermal_electron (min) | 23 |
| f_a_cs_turn_steel (max) | 4 |
| c_tf_turn (min) | 3 |
| dr_cs (min) | 3 |
| dr_tf_nose_case (min) | 1 |

## Configurations sans solution faisable

- c_c040
- c_c041
- q_c041
