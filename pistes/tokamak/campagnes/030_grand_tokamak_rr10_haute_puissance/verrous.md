# Verrous — 030_grand_tokamak_rr10_haute_puissance

_A-05f2 (provisoire). Question : au-dessus de 1100 MWe, le grand tokamak avec rr = 1,0 est-il faisable, et que coûtent R0 et le coût de l'électricité jusqu'à 1375 MWe ? En 029, r1150 (pas de 50 MWe depuis r1100) a planté (exception scipy newton, valeur NaN, code_1) et ses 9 descendants ont démarré à froid depuis la base (non informatifs). Règle 4 : chaîne 029 refaite à l'identique jusqu'à r1100 (contrôle : R0 13,8717 m, coût 478,18), puis chaîne fine 1110-1160 MWe par pas de 10 et 1175-1375 par pas de 25 ; chaîne alternative depuis r1050 par pas de 25 (autre chemin) ; prix de la limite de divertor PsepBt/qAR 10 -> 12 et 14 à 1100, 1200 et 1350 MWe, à comparer à 022 (rr 0,6 : -10,18 % / -9,63 % à 1200, -17,81 % / -14,67 % à 1350 avec 14) et à 029 (rr 1,0 : -8,11 % / -13,31 % à 900)._

Configurations : 41 · faisables : 22 · saturée : marge normalisée < 0.001 · proche : < 0.02

| Contrainte | Saturée (nb configs) | Proche (nb configs) | Part saturée |
|---|---|---|---|
| TF quench dump voltage upper limit | 22 | 0 | 100% |
| CS Tresca yield criterion upper limit | 22 | 0 | 100% |
| Electron density upper limit (nₑ<) | 22 | 0 | 100% |
| Alpha to energy confinement ratio (τ α/τₑ) lower limit | 22 | 0 | 100% |
| TF quench hotspot current density upper limit | 22 | 0 | 100% |
| TF coil case stress upper limit | 22 | 0 | 100% |
| Net electric power lower limit | 22 | 0 | 100% |
| (PₛₑₚBₜ / q₉₅AR₀) upper limit | 22 | 0 | 100% |
| CS coil BOP current density limit | 16 | 1 | 73% |
| TF coil superconductor critical current density upper limit | 13 | 1 | 59% |
| Pₛₑₚ > Pₗₕ consistency | 12 | 1 | 55% |
| Burn time lower limit | 11 | 1 | 50% |
| CS superconductor temperature margin lower limit | 6 | 0 | 27% |
| Plasma injected power (Pₐᵤₓ) upper limit | 4 | 0 | 18% |

## Variables bloquées contre leur borne (hypothèses limitantes)

| Variable (borne) | Nb configs |
|---|---|
| q95 (min) | 22 |
| dx_tf_turn_steel (min) | 18 |
| f_nd_alpha_thermal_electron (max) | 17 |
| c_tf_turn (max) | 10 |
| f_a_tf_turn_cable_copper (max) | 9 |
| t_tf_superconductor_quench (max) | 7 |
| dr_cs (min) | 6 |
| hfact (max) | 5 |
| c_tf_turn (min) | 4 |
| dr_tf_nose_case (min) | 2 |

## Configurations sans solution faisable

- a1150
- a1175
- a1200
- f1140
- f1150
- f1160
- f1175
- f1200
- f1200_pd12
- f1200_pd14
- f1225
- f1250
- f1275
- f1300
- f1325
- f1350
- f1350_pd12
- f1350_pd14
- f1375
