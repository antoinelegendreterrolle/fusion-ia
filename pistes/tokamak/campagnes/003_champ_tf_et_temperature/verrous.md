# Verrous — 003_champ_tf_et_temperature

_A-05a (version Nb3Sn). Question : à 400 MWe, quel champ crête sur les bobines TF la référence exploite-t-elle vraiment, et que se passe-t-il quand on abaisse le plafond b_tf_inboard_max de 14 à 9 T (série b*), quand on le relâche à 16 et 20 T (témoins), et quand on change la température de l'hélium des TF de 3,5 à 6,5 K (série t*, levier de performance du supraconducteur Nb3Sn ITER) ? Quelle contrainte prend le relais, comment évoluent R0, Pfus et le coût ? NB : le conducteur reste du Nb3Sn (i_tf_sc_mat = 1) : le pari HTS exige une autre formulation (REBCO), donc une nouvelle référence, voir A-05a2. Toutes les configs partent par continuation de la référence (R0 libre jusqu'à 12 m)._

Configurations : 23 · faisables : 19 · saturée : marge normalisée < 0.001 · proche : < 0.02

| Contrainte | Saturée (nb configs) | Proche (nb configs) | Part saturée |
|---|---|---|---|
| Electron density upper limit (nₑ<) | 19 | 0 | 100% |
| Net electric power lower limit | 19 | 0 | 100% |
| Alpha to energy confinement ratio (τ α/τₑ) lower limit | 19 | 0 | 100% |
| (PₛₑₚBₜ / q₉₅AR₀) upper limit | 18 | 1 | 95% |
| TF coil case stress upper limit | 18 | 1 | 95% |
| TF quench dump voltage upper limit | 17 | 2 | 89% |
| CS Tresca yield criterion upper limit | 14 | 5 | 74% |
| TF quench hotspot current density upper limit | 11 | 8 | 58% |
| CS superconductor temperature margin lower limit | 11 | 4 | 58% |
| TF coil superconductor critical current density upper limit | 9 | 5 | 47% |
| TF peak toroidal field upper limit | 6 | 1 | 32% |
| Burn time lower limit | 4 | 2 | 21% |
| TF coil superconductor temperature margin lower limit | 2 | 3 | 11% |

## Variables bloquées contre leur borne (hypothèses limitantes)

| Variable (borne) | Nb configs |
|---|---|
| hfact (max) | 19 |
| q95 (min) | 19 |
| dx_tf_turn_steel (min) | 19 |
| c_tf_turn (max) | 15 |
| rmajor (min) | 14 |
| c_tf_turn (min) | 4 |
| dr_cs (min) | 1 |
| f_a_tf_turn_cable_copper (max) | 1 |

## Configurations sans solution faisable

- t3_5
- t3_75
- t4_0
- t4_25
