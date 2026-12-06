# Verrous — 015_plafond_fusion

_A-05d2 (grand tokamak PROCESS, R0 libre, provisoire : chaîne non validée sur ITER, A-03). La campagne 013 est faisable de 400 à 900 MWe ; le seul échec informatif (f925, ifail 5, 358 s) est un quasi-succès (violations ≤ 0,2 %) avec Pfus = 2999,93 MW, c'est-à-dire au plafond `p_fusion_total_max_mw` = 3000 MW du fichier d'entrée (choix du cas, pas une limite physique) ; f950 à f1075 sont des non-informations (départ échoué rejeté). Questions : (1) en relevant ce plafond à 4000 MW (borne relâchée, pas une variable : pas de piège de 008), la chaîne montante de 900 à 1000 MWe par pas de 25 MWe, puis de 50 MWe jusqu'à 1500 MWe, reste-t-elle faisable ? (2) si elle perd la faisabilité, à quelle puissance, avec quelle contrainte la plus violée ? (3) g1000_q25 : à 1000 MWe, abaisser q95 min de 3,0 à 2,5 change-t-il quelque chose (question (4) de 013, non testée à cause de l'échec de f975) ? Contrôle : la chaîne p400 à p900 doit redonner 013 (R0 7,926 ; 8,159 ; 8,410 ; 8,664 ; 8,923 ; 9,427 m à 0,1 % près : le plafond relevé ne doit rien changer sous 900 MWe, sauf si la branche à faible Pinj de p800 change). Règle 4 : un échec n'est pas une infaisabilité ; ne conclure qu'après lecture des marges._

Configurations : 21 · faisables : 15 · saturée : marge normalisée < 0.001 · proche : < 0.02

| Contrainte | Saturée (nb configs) | Proche (nb configs) | Part saturée |
|---|---|---|---|
| CS Tresca yield criterion upper limit | 15 | 0 | 100% |
| (PₛₑₚBₜ / q₉₅AR₀) upper limit | 15 | 0 | 100% |
| TF quench hotspot current density upper limit | 15 | 0 | 100% |
| Electron density upper limit (nₑ<) | 15 | 0 | 100% |
| TF coil case stress upper limit | 15 | 0 | 100% |
| Net electric power lower limit | 15 | 0 | 100% |
| TF coil superconductor critical current density upper limit | 15 | 0 | 100% |
| Alpha to energy confinement ratio (τ α/τₑ) lower limit | 15 | 0 | 100% |
| TF quench dump voltage upper limit | 15 | 0 | 100% |
| Burn time lower limit | 13 | 0 | 87% |
| CS superconductor temperature margin lower limit | 8 | 2 | 53% |
| CS coil BOP current density limit | 7 | 2 | 47% |
| Plasma injected power (Pₐᵤₓ) upper limit | 5 | 0 | 33% |
| Pₛₑₚ > Pₗₕ consistency | 3 | 1 | 20% |

## Variables bloquées contre leur borne (hypothèses limitantes)

| Variable (borne) | Nb configs |
|---|---|
| q95 (min) | 15 |
| dx_tf_turn_steel (min) | 15 |
| c_tf_turn (max) | 12 |
| f_nd_alpha_thermal_electron (max) | 11 |
| hfact (max) | 5 |
| c_tf_turn (min) | 2 |
| f_a_tf_turn_cable_copper (max) | 1 |

## Configurations sans solution faisable

- g1250
- g1300
- g1350
- g1400
- g1450
- g1500
