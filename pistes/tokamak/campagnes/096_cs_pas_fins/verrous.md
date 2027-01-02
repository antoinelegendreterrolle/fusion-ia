# Verrous — 096_cs_pas_fins

_A-06b2 (provisoire), suite de 095. Questions : (1) la Tresca du solenoide a 375 MPa (fatigue, limite/2, Auclair et al. arXiv:2606.07201 p. 10) est-elle faisable par continuation a petits pas (regle 4 ; 095 : ifail 5 au pas 450->375) ? (2) le saut de R0 de 095 entre 500 MPa (8,940 m) et 450 MPa (9,493 m, q95 quitte sa borne, dr_cs a sa borne basse) est-il un changement de branche ou la pente reelle ? chaine par pas de 12,5 MPa depuis 500, chemins directs et a froid a 500 et 450. (3) divertor : la branche Pinj 200 MW trouvee a froid en 095 (R0 8,386 m sous 9 MW T/m) donne-t-elle, ramenee a 10 MW T/m, un R0 inferieur a ref (8,347724 m) ? Base large_tokamak_rr10_IN.DAT, R0 libre 5-12 m, ref identique a 089/091/095._

Configurations : 25 · faisables : 19 · saturée : marge normalisée < 0.001 · proche : < 0.02

| Contrainte | Saturée (nb configs) | Proche (nb configs) | Part saturée |
|---|---|---|---|
| Alpha to energy confinement ratio (τ α/τₑ) lower limit | 19 | 0 | 100% |
| TF coil case stress upper limit | 19 | 0 | 100% |
| CS Tresca yield criterion upper limit | 19 | 0 | 100% |
| Burn time lower limit | 19 | 0 | 100% |
| TF quench dump voltage upper limit | 19 | 0 | 100% |
| TF quench hotspot current density upper limit | 19 | 0 | 100% |
| (PₛₑₚBₜ / q₉₅AR₀) upper limit | 19 | 0 | 100% |
| Electron density upper limit (nₑ<) | 19 | 0 | 100% |
| Net electric power lower limit | 19 | 0 | 100% |
| TF coil superconductor critical current density upper limit | 16 | 3 | 84% |
| CS coil BOP current density limit | 15 | 0 | 79% |
| CS superconductor temperature margin lower limit | 4 | 1 | 21% |
| TF coil superconductor temperature margin lower limit | 3 | 0 | 16% |
| Plasma injected power (Pₐᵤₓ) upper limit | 3 | 0 | 16% |
| TF peak toroidal field upper limit | 2 | 0 | 11% |

## Variables bloquées contre leur borne (hypothèses limitantes)

| Variable (borne) | Nb configs |
|---|---|
| hfact (max) | 19 |
| dx_tf_turn_steel (min) | 17 |
| c_tf_turn (max) | 17 |
| q95 (min) | 11 |
| dr_cs (min) | 8 |
| c_tf_turn (min) | 2 |

## Configurations sans solution faisable

- p_cs375
- p_cs387_5
- p_cs400
- p_cs412_5
- q_cs375
- q_cs400
