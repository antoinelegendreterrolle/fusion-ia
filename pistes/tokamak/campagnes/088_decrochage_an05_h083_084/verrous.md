# Verrous — 088_decrochage_an05_h083_084

_A-11r (provisoire). Question : à αn 0,5, TORAX (passerelle A-11q, lissage ρ_a 0,75) suit PROCESS à H 0,82 (écart −7,05 %, H98 0,702) mais décroche dans l'« état bas » à H 0,85 (−37,49 %, H98 0,658 ; campagne 087) : où se situe le seuil en H ? Optima PROCESS de la branche Pinj 75 MW à αn 0,5 pour H 0,825, 0,83, 0,835, 0,84, 0,845, par continuation en H depuis an05_c082 (chaîne de 087 reprise telle quelle jusqu'à an05_c082, contrôle contre 087). Les points sont ensuite passés dans TORAX (cas_q.py). Base large_tokamak_rr10_IN.DAT, R0 <= 12 m._

Configurations : 41 · faisables : 41 · saturée : marge normalisée < 0.001 · proche : < 0.02

| Contrainte | Saturée (nb configs) | Proche (nb configs) | Part saturée |
|---|---|---|---|
| Burn time lower limit | 41 | 0 | 100% |
| TF coil superconductor critical current density upper limit | 41 | 0 | 100% |
| Alpha to energy confinement ratio (τ α/τₑ) lower limit | 41 | 0 | 100% |
| TF quench dump voltage upper limit | 41 | 0 | 100% |
| CS Tresca yield criterion upper limit | 41 | 0 | 100% |
| TF coil case stress upper limit | 41 | 0 | 100% |
| Electron density upper limit (nₑ<) | 41 | 0 | 100% |
| TF quench hotspot current density upper limit | 41 | 0 | 100% |
| Net electric power lower limit | 41 | 0 | 100% |
| (PₛₑₚBₜ / q₉₅AR₀) upper limit | 41 | 0 | 100% |
| CS coil BOP current density limit | 27 | 2 | 66% |
| Plasma injected power (Pₐᵤₓ) upper limit | 17 | 1 | 41% |
| CS superconductor temperature margin lower limit | 14 | 0 | 34% |

## Variables bloquées contre leur borne (hypothèses limitantes)

| Variable (borne) | Nb configs |
|---|---|
| hfact (max) | 41 |
| q95 (min) | 41 |
| dx_tf_turn_steel (min) | 41 |
| c_tf_turn (max) | 41 |
