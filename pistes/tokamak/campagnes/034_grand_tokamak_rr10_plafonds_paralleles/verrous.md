# Verrous — 034_grand_tokamak_rr10_plafonds_paralleles

_A-05f5 (provisoire). Question : les plafonds de puissance du grand tokamak à rr 1,0 à divertor 12 et 14 sont-ils réels ? En 033 : divertor 10 plafond 1138 MWe (h1139 ifail 5 près du point, τα/τE −0,1 %, Psep > PLH −0,027 %) ; divertor 12 dernier faisable e12_1295 (R0 14,1855 m), e12_1300 et d12_1300 (032) échouent loin du point ; divertor 14 dernier faisable e14_1385 (R0 13,7263 m, marge Psep > PLH 0,0661), e14_1390 diverge vers Pinj 111 MW (coin : 11 contraintes actives, 6 bornes atteintes dont c_tf_turn max et t_tf_superconductor_quench max). Chaînes de 033 refaites à l'identique (contrôles e12_1295 R0 14,1855 m, e14_1385 13,7263 m). Nouveaux pas EN PARALLÈLE (pas en chaîne, pour ne pas perdre les descendants d'un échec) : k12_1296 à k12_1300 depuis e12_1295 ; k14_1386 à k14_1390 depuis e14_1385. Divertor 14 : depuis e14_1385, à 1390 puis 1400 MWe, relâcher t_tf_superconductor_quench max (boundu(56) 200, q14), c_tf_turn max (boundu(60) 150 kA, c14) ou les deux (qc14). À l'analyse : plafond à 1 MWe près à divertor 12 ; à divertor 14, le coin vient-il des bornes du conducteur TF ou du solveur ; marge Psep > PLH._

Configurations : 56 · faisables : 48 · saturée : marge normalisée < 0.001 · proche : < 0.02

| Contrainte | Saturée (nb configs) | Proche (nb configs) | Part saturée |
|---|---|---|---|
| (PₛₑₚBₜ / q₉₅AR₀) upper limit | 48 | 0 | 100% |
| Net electric power lower limit | 48 | 0 | 100% |
| Alpha to energy confinement ratio (τ α/τₑ) lower limit | 48 | 0 | 100% |
| TF quench hotspot current density upper limit | 48 | 0 | 100% |
| TF quench dump voltage upper limit | 48 | 0 | 100% |
| Electron density upper limit (nₑ<) | 48 | 0 | 100% |
| TF coil case stress upper limit | 48 | 0 | 100% |
| CS Tresca yield criterion upper limit | 48 | 0 | 100% |
| CS coil BOP current density limit | 42 | 1 | 88% |
| TF coil superconductor critical current density upper limit | 37 | 2 | 77% |
| Burn time lower limit | 35 | 2 | 73% |
| Pₛₑₚ > Pₗₕ consistency | 15 | 2 | 31% |
| CS superconductor temperature margin lower limit | 6 | 0 | 12% |
| Plasma injected power (Pₐᵤₓ) upper limit | 4 | 0 | 8% |

## Variables bloquées contre leur borne (hypothèses limitantes)

| Variable (borne) | Nb configs |
|---|---|
| q95 (min) | 48 |
| dx_tf_turn_steel (min) | 47 |
| f_nd_alpha_thermal_electron (max) | 43 |
| c_tf_turn (max) | 35 |
| f_a_tf_turn_cable_copper (max) | 24 |
| t_tf_superconductor_quench (max) | 12 |
| hfact (max) | 5 |
| dr_cs (min) | 4 |
| c_tf_turn (min) | 4 |

## Configurations sans solution faisable

- k12_1297
- k12_1298
- k12_1299
- k12_1300
- k14_1388
- k14_1389
- k14_1390
- q14_1400
