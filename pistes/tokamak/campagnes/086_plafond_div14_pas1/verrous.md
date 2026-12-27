# Verrous — 086_plafond_div14_pas1

_A-05f7 (provisoire, grand tokamak non publié ; A-04 ARC à faire). Base references/large_tokamak_rr10_IN.DAT, divertor 14, c_tf_turn <= 150 kA. Question (règle 4) : le plafond de 1466 MWe trouvé en 085 (j14_1466 faisable ; j14_1468 et c14_1470 échouent en violant le divertor de 2,2 % et 4,8 %) tient-il par pas de 1 MWe depuis le dernier faisable ? Chaîne de 085 refaite jusqu'à j14_1466 (contrôle : R0 14,33615 m, coût 485,551), puis m14 : 1 MWe par 1 MWe jusqu'à 1476 ; n14 : +2 à +4 MWe depuis j14_1466 ; h14 : 1465 depuis j14_1464 puis 1466. À l'analyse : dernier faisable à 1 MWe près, contraintes à marge nulle (Psep > PLH, divertor), c_tf_turn et f_a_tf_turn_cable_copper au plafond._

Configurations : 47 · faisables : 34 · saturée : marge normalisée < 0.001 · proche : < 0.02

| Contrainte | Saturée (nb configs) | Proche (nb configs) | Part saturée |
|---|---|---|---|
| Net electric power lower limit | 34 | 0 | 100% |
| (PₛₑₚBₜ / q₉₅AR₀) upper limit | 34 | 0 | 100% |
| Alpha to energy confinement ratio (τ α/τₑ) lower limit | 34 | 0 | 100% |
| TF quench dump voltage upper limit | 34 | 0 | 100% |
| TF coil case stress upper limit | 34 | 0 | 100% |
| TF quench hotspot current density upper limit | 34 | 0 | 100% |
| CS Tresca yield criterion upper limit | 34 | 0 | 100% |
| Electron density upper limit (nₑ<) | 34 | 0 | 100% |
| TF coil superconductor critical current density upper limit | 32 | 1 | 94% |
| Burn time lower limit | 32 | 0 | 94% |
| CS coil BOP current density limit | 30 | 1 | 88% |
| Pₛₑₚ > Pₗₕ consistency | 6 | 7 | 18% |
| CS superconductor temperature margin lower limit | 4 | 0 | 12% |

## Variables bloquées contre leur borne (hypothèses limitantes)

| Variable (borne) | Nb configs |
|---|---|
| q95 (min) | 34 |
| dx_tf_turn_steel (min) | 34 |
| f_nd_alpha_thermal_electron (max) | 31 |
| c_tf_turn (max) | 26 |
| f_a_tf_turn_cable_copper (max) | 11 |
| dr_cs (min) | 6 |
| hfact (max) | 3 |
| t_tf_superconductor_quench (max) | 2 |
| c_tf_turn (min) | 1 |

## Configurations sans solution faisable

- m14_1467
- m14_1468
- m14_1469
- m14_1470
- m14_1471
- m14_1472
- m14_1473
- m14_1474
- m14_1475
- m14_1476
- n14_1468
- n14_1469
- n14_1470
