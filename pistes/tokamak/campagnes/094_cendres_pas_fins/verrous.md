# Verrous — 094_cendres_pas_fins

_A-06d, suite de 093 (règle 4, provisoire). Base large_tokamak_rr10_IN.DAT, figure de mérite R0. Questions : (1) les cendres d'hélium rendent-elles infaisables 400 MWe à f_He max 0,05 et 700 MWe sous f_He max 0,075, ou ce sont des échecs de continuation ? Descente de boundu(109) par pas de 0,005 (400 MWe) et 0,0025 (700 MWe), boundl(109) abaissée à 0,01 et départ de la variable 109 mis sous la borne (093 : départ 0,049 sous la borne basse 0,05 -> erreur d'entrée). (2) Jusqu'où monte tau_alpha/tau_E min par pas de 0,5 (093 : échecs 7 -> 8,5 à f_He 0,075 et 8,5 -> 10 à 0,10 pour 400 MWe ; 5 -> 6 à 0,075 et 6 -> 7 à 0,10 pour 700 MWe) ? (3) À f_He max 0,075, à quelle puissance est le minimum du coût (chaîne 300-650 MWe depuis g400_f0750) ? Contrôle : r700 R0 9,42005951762 m, g400_f0750 R0 8,3437 m, g700_f0750 R0 11,4696 m (093)._

Configurations : 53 · faisables : 34 · saturée : marge normalisée < 0.001 · proche : < 0.02

| Contrainte | Saturée (nb configs) | Proche (nb configs) | Part saturée |
|---|---|---|---|
| CS Tresca yield criterion upper limit | 34 | 0 | 100% |
| TF quench hotspot current density upper limit | 34 | 0 | 100% |
| TF coil case stress upper limit | 34 | 0 | 100% |
| TF quench dump voltage upper limit | 34 | 0 | 100% |
| Alpha to energy confinement ratio (τ α/τₑ) lower limit | 34 | 0 | 100% |
| Electron density upper limit (nₑ<) | 34 | 0 | 100% |
| Net electric power lower limit | 34 | 0 | 100% |
| (PₛₑₚBₜ / q₉₅AR₀) upper limit | 34 | 0 | 100% |
| TF coil superconductor critical current density upper limit | 28 | 0 | 82% |
| Burn time lower limit | 27 | 1 | 79% |
| CS coil BOP current density limit | 23 | 2 | 68% |
| CS superconductor temperature margin lower limit | 11 | 1 | 32% |
| Pₛₑₚ > Pₗₕ consistency | 8 | 1 | 24% |

## Variables bloquées contre leur borne (hypothèses limitantes)

| Variable (borne) | Nb configs |
|---|---|
| q95 (min) | 34 |
| dx_tf_turn_steel (min) | 34 |
| f_nd_alpha_thermal_electron (max) | 27 |
| c_tf_turn (max) | 19 |
| f_a_tf_turn_cable_copper (max) | 10 |
| hfact (max) | 8 |
| c_tf_turn (min) | 7 |
| t_tf_superconductor_quench (max) | 4 |
| dr_cs (min) | 1 |

## Configurations sans solution faisable

- g400_f0750_t075
- g400_f0750_t080
- g400_f0750_t085
- g400_f0750_t090
- g400_f0750_t095
- g400_f0750_t100
- g400_f1000_t100
- g700_f0500
- g700_f0525
- g700_f0550
- g700_f0575
- g700_f0600
- g700_f0625
- g700_f0650
- g700_f0750_t060
- g700_f0750_t065
- g700_f0750_t070
- g700_f1000_t075
- g700_f1000_t080
