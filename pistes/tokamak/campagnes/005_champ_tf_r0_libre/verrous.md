# Verrous — 005_champ_tf_r0_libre

_A-05a, 2e campagne (Nb3Sn). La campagne 003 a montré que la référence n'utilise que 11,9 T de champ crête et que R0 y est bloqué sur la borne basse boundl(3) = 8 m : relâcher le plafond de champ ne pouvait donc rien changer. Question : quand la borne basse de R0 est abaissée à 5 m (R0 libre, objectif i_figure_merit = 1 : minimiser R0), de combien la machine à 400 MWe rétrécit-elle si on relâche le plafond b_tf_inboard_max de 14 à 20 T (série montante), et quelle contrainte l'arrête ? Série descendante (12 → 10 T) pour comparer à 003 avec R0 libre. Le conducteur reste du Nb3Sn (i_tf_sc_mat = 1), donc le résultat à champ élevé est un test du modèle Nb3Sn, pas du HTS (voir A-05a2)._

Configurations : 11 · faisables : 11 · saturée : marge normalisée < 0.001 · proche : < 0.02

| Contrainte | Saturée (nb configs) | Proche (nb configs) | Part saturée |
|---|---|---|---|
| TF coil superconductor critical current density upper limit | 11 | 0 | 100% |
| Electron density upper limit (nₑ<) | 11 | 0 | 100% |
| TF quench dump voltage upper limit | 11 | 0 | 100% |
| CS Tresca yield criterion upper limit | 11 | 0 | 100% |
| TF coil case stress upper limit | 11 | 0 | 100% |
| TF quench hotspot current density upper limit | 11 | 0 | 100% |
| Alpha to energy confinement ratio (τ α/τₑ) lower limit | 11 | 0 | 100% |
| (PₛₑₚBₜ / q₉₅AR₀) upper limit | 11 | 0 | 100% |
| Net electric power lower limit | 11 | 0 | 100% |
| Burn time lower limit | 10 | 0 | 91% |
| CS superconductor temperature margin lower limit | 9 | 0 | 82% |
| Plasma injected power (Pₐᵤₓ) upper limit | 6 | 0 | 55% |
| TF peak toroidal field upper limit | 5 | 0 | 45% |

## Variables bloquées contre leur borne (hypothèses limitantes)

| Variable (borne) | Nb configs |
|---|---|
| hfact (max) | 11 |
| q95 (min) | 11 |
| dx_tf_turn_steel (min) | 11 |
| c_tf_turn (max) | 9 |
| c_tf_turn (min) | 2 |
