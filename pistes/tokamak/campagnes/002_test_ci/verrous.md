# Verrous — 002_test_ci

_Test de la chaîne GitHub Actions : la référence (400 MWe) puis 450 MWe par continuation. Doit donner 2 configurations faisables._

Configurations : 2 · faisables : 2 · saturée : marge normalisée < 0.001 · proche : < 0.02

| Contrainte | Saturée (nb configs) | Proche (nb configs) | Part saturée |
|---|---|---|---|
| Electron density upper limit (nₑ<) | 2 | 0 | 100% |
| Alpha to energy confinement ratio (τ α/τₑ) lower limit | 2 | 0 | 100% |
| TF coil case stress upper limit | 2 | 0 | 100% |
| TF quench dump voltage upper limit | 2 | 0 | 100% |
| Net electric power lower limit | 2 | 0 | 100% |
| TF quench hotspot current density upper limit | 2 | 0 | 100% |
| TF coil superconductor critical current density upper limit | 2 | 0 | 100% |
| (PₛₑₚBₜ / q₉₅AR₀) upper limit | 1 | 1 | 50% |
| CS Tresca yield criterion upper limit | 1 | 1 | 50% |
| CS superconductor temperature margin lower limit | 1 | 1 | 50% |
| Plasma injected power (Pₐᵤₓ) upper limit | 1 | 0 | 50% |
| Burn time lower limit | 1 | 0 | 50% |

## Variables bloquées contre leur borne (hypothèses limitantes)

| Variable (borne) | Nb configs |
|---|---|
| rmajor (min) | 2 |
| hfact (max) | 2 |
| q95 (min) | 2 |
| dx_tf_turn_steel (min) | 2 |
| c_tf_turn (max) | 2 |
