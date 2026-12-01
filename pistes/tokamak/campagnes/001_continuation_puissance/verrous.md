# Verrous — 001_continuation_puissance

_Montée de la puissance électrique nette de 400 à 700 MWe, R0 libre jusqu'à 12 m, par continuation (chaque pas démarre de la solution du précédent). Question : quelles limites saturent quand on demande plus de puissance, et comment la taille suit-elle ?_

Configurations : 5 · faisables : 4 · saturée : marge normalisée < 0.001 · proche : < 0.02

| Contrainte | Saturée (nb configs) | Proche (nb configs) | Part saturée |
|---|---|---|---|
| TF coil case stress upper limit | 4 | 0 | 100% |
| Net electric power lower limit | 4 | 0 | 100% |
| TF quench hotspot current density upper limit | 4 | 0 | 100% |
| Alpha to energy confinement ratio (τ α/τₑ) lower limit | 4 | 0 | 100% |
| TF quench dump voltage upper limit | 4 | 0 | 100% |
| Electron density upper limit (nₑ<) | 4 | 0 | 100% |
| TF coil superconductor critical current density upper limit | 4 | 0 | 100% |
| CS Tresca yield criterion upper limit | 3 | 1 | 75% |
| CS superconductor temperature margin lower limit | 3 | 1 | 75% |
| (PₛₑₚBₜ / q₉₅AR₀) upper limit | 3 | 1 | 75% |
| Plasma injected power (Pₐᵤₓ) upper limit | 3 | 0 | 75% |
| Burn time lower limit | 3 | 0 | 75% |

## Variables bloquées contre leur borne (hypothèses limitantes)

| Variable (borne) | Nb configs |
|---|---|
| hfact (max) | 4 |
| q95 (min) | 4 |
| dx_tf_turn_steel (min) | 4 |
| c_tf_turn (max) | 4 |
| rmajor (min) | 1 |

## Configurations sans solution faisable

- p600_froid
