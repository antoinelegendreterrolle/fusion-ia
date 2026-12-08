# Verrous — 022_prix_divertor

_A-05d6 + A-05c6 (grand tokamak PROCESS, R0 libre, provisoire : chaine non validee sur ITER, A-03). (1) Prix de la limite de divertor PsepBt/(q95 A R0) (p_div_bt_q_aspect_rmajor_max_mw, 10 dans le cas) selon la puissance : en 021, la relever a 12 donne a 1400 MWe R0 11,934 m contre 14,627 m au mieux en relachant une borne d'ingenierie (-18,4 %) et un cout -13,6 %. Quel est ce prix a 400, 900, 1200 et 1350 MWe ? Branches paralleles depuis p400, p900, g1200, h1350 (chaine de 021) avec la limite a 9,5 / 11 / 12 / 14 (pas 9,5 a 1350). A lire : R0 et cout vs le point de depart, contrainte qui prend le relais (actives, bornes). Une limite abaissee (9,5) part d'un point qui la viole : un echec sans deplacement du solveur n'est pas une infaisabilite (regle 4). (2) Limite de densite sous x0,84 : 016-021 echouent sans aucun pas du solveur, depuis dnb084 comme depuis dnb086 ; le redemarrage n'est pas en cause (rep084 faisable en 021). Idee nouvelle : relacher en meme temps une autre contrainte active pour donner un degre de liberte : PsepBt/qAR 12 (c082_pd12), puissance nette visee 390 MWe au lieu de 400 (c082_p390), q95 min 2,9 (c082_q29), ou les trois (c082_all), tous a x0,82 depuis dnb084. Controles : la chaine p400-h1350 doit redonner 021 (R0 7,9261 / 9,4268 / 11,7429 / 13,8392 m) ; ref-dnb084 doit redonner 021 (R0 8,5643 m)._

Configurations : 42 · faisables : 38 · saturée : marge normalisée < 0.001 · proche : < 0.02

| Contrainte | Saturée (nb configs) | Proche (nb configs) | Part saturée |
|---|---|---|---|
| CS Tresca yield criterion upper limit | 38 | 0 | 100% |
| TF quench hotspot current density upper limit | 38 | 0 | 100% |
| TF quench dump voltage upper limit | 38 | 0 | 100% |
| Electron density upper limit (nₑ<) | 38 | 0 | 100% |
| (PₛₑₚBₜ / q₉₅AR₀) upper limit | 38 | 0 | 100% |
| Alpha to energy confinement ratio (τ α/τₑ) lower limit | 38 | 0 | 100% |
| Net electric power lower limit | 38 | 0 | 100% |
| TF coil case stress upper limit | 38 | 0 | 100% |
| TF coil superconductor critical current density upper limit | 34 | 0 | 89% |
| Burn time lower limit | 31 | 0 | 82% |
| CS superconductor temperature margin lower limit | 21 | 2 | 55% |
| CS coil BOP current density limit | 17 | 4 | 45% |
| Plasma injected power (Pₐᵤₓ) upper limit | 13 | 0 | 34% |
| Pₛₑₚ > Pₗₕ consistency | 8 | 2 | 21% |
| nₑ₀ > nₑ pedestal constraint | 1 | 0 | 3% |

## Variables bloquées contre leur borne (hypothèses limitantes)

| Variable (borne) | Nb configs |
|---|---|
| q95 (min) | 38 |
| dx_tf_turn_steel (min) | 38 |
| c_tf_turn (max) | 30 |
| f_nd_alpha_thermal_electron (max) | 24 |
| hfact (max) | 15 |
| c_tf_turn (min) | 6 |
| f_a_tf_turn_cable_copper (max) | 6 |
| t_tf_superconductor_quench (max) | 1 |

## Configurations sans solution faisable

- c082_all
- c082_p390
- c082_pd12
- c082_q29
