# Verrous — 033_grand_tokamak_rr10_plafonds_divertor

_A-05f4 (provisoire). Question : où sont exactement les plafonds de puissance du grand tokamak à rr 1,0 selon la limite de divertor ? En 032 : divertor 10 dernier faisable g1135 (R0 14,7605 m), g1140 ifail 5 (Psep > PLH -0,34 %, tau_alpha/tau_E -0,32 %) comme f1140 de 030 ; divertor 12 dernier faisable d12_1275 (R0 13,8729 m), d12_1300 divergé (pas de 25 MWe) ; divertor 14 dernier faisable d14_1375 (R0 13,6369 m, marge Psep > PLH 0,0714), d14_1400 divergé. Chaînes de 032 refaites à l'identique (contrôles g1135 R0 14,7605 m, d12_1275 13,8729 m, d14_1375 13,6369 m) ; pas de 1 MWe de 1136 à 1140 depuis g1135 ; pas de 5 MWe de 1280 à 1325 depuis d12_1275 (divertor 12) et de 1380 à 1500 depuis d14_1375 (divertor 14). À l'analyse : plafond à 1 MWe près (div 10) et 5 MWe près (div 12, 14), contrainte qui casse, marge Psep > PLH le long de la chaîne divertor 14 (extrapolation de 032 : fermeture vers 1475-1500 MWe)._

Configurations : 78 · faisables : 47 · saturée : marge normalisée < 0.001 · proche : < 0.02

| Contrainte | Saturée (nb configs) | Proche (nb configs) | Part saturée |
|---|---|---|---|
| CS Tresca yield criterion upper limit | 47 | 0 | 100% |
| TF quench dump voltage upper limit | 47 | 0 | 100% |
| Net electric power lower limit | 47 | 0 | 100% |
| TF quench hotspot current density upper limit | 47 | 0 | 100% |
| TF coil case stress upper limit | 47 | 0 | 100% |
| Electron density upper limit (nₑ<) | 47 | 0 | 100% |
| (PₛₑₚBₜ / q₉₅AR₀) upper limit | 47 | 0 | 100% |
| Alpha to energy confinement ratio (τ α/τₑ) lower limit | 47 | 0 | 100% |
| CS coil BOP current density limit | 41 | 1 | 87% |
| TF coil superconductor critical current density upper limit | 30 | 2 | 64% |
| Burn time lower limit | 28 | 2 | 60% |
| Pₛₑₚ > Pₗₕ consistency | 21 | 2 | 45% |
| CS superconductor temperature margin lower limit | 6 | 0 | 13% |
| Plasma injected power (Pₐᵤₓ) upper limit | 4 | 0 | 9% |

## Variables bloquées contre leur borne (hypothèses limitantes)

| Variable (borne) | Nb configs |
|---|---|
| q95 (min) | 47 |
| f_nd_alpha_thermal_electron (max) | 42 |
| dx_tf_turn_steel (min) | 40 |
| c_tf_turn (max) | 28 |
| f_a_tf_turn_cable_copper (max) | 22 |
| t_tf_superconductor_quench (max) | 16 |
| dr_cs (min) | 10 |
| dr_tf_nose_case (min) | 5 |
| hfact (max) | 5 |
| c_tf_turn (min) | 4 |
| f_a_tf_turn_cable_copper (min) | 1 |

## Configurations sans solution faisable

- e12_1300
- e12_1305
- e12_1310
- e12_1315
- e12_1320
- e12_1325
- e14_1390
- e14_1395
- e14_1400
- e14_1405
- e14_1410
- e14_1415
- e14_1420
- e14_1425
- e14_1430
- e14_1435
- e14_1440
- e14_1445
- e14_1450
- e14_1455
- e14_1460
- e14_1465
- e14_1470
- e14_1475
- e14_1480
- e14_1485
- e14_1490
- e14_1495
- e14_1500
- h1139
- h1140
