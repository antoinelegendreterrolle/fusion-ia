# Verrous — 042_hfact_coherence_torax

_A-11h (provisoire). Question : la passerelle TORAX (A-11g, dents de scie, rayonnement piloté) donne une fusion supérieure à PROCESS au point 400 MWe de hfact 0,70 (h_c070 de 037 : +19,8 %) et inférieure à 0,75 (h_c075 : -8,3 %), entre lesquels PROCESS change de branche (Pinj 75 -> 199 MW, R0 10,9098 -> 10,5876 m). Où se fait le changement de branche, et quels R0 et coût entre 0,70 et 0,75 au pas de 0,01, sur chacune des deux branches ? Chaîne de contrôle identique à 037 jusqu'à h_c070 (attendu au bit près : h_c075 R0 10,58759 m, h_c070 10,90975 m) ; d_c074..d_c070 descendent depuis h_c075 (branche Pinj 200 MW), m_c071..m_c075 montent depuis h_c070 (branche Pinj 75 MW). Base large_tokamak_rr10_IN.DAT, R0 <= 12 m._

Configurations : 30 · faisables : 30 · saturée : marge normalisée < 0.001 · proche : < 0.02

| Contrainte | Saturée (nb configs) | Proche (nb configs) | Part saturée |
|---|---|---|---|
| TF quench dump voltage upper limit | 30 | 0 | 100% |
| Net electric power lower limit | 30 | 0 | 100% |
| TF quench hotspot current density upper limit | 30 | 0 | 100% |
| Burn time lower limit | 30 | 0 | 100% |
| (PₛₑₚBₜ / q₉₅AR₀) upper limit | 30 | 0 | 100% |
| CS Tresca yield criterion upper limit | 30 | 0 | 100% |
| TF coil superconductor critical current density upper limit | 30 | 0 | 100% |
| TF coil case stress upper limit | 30 | 0 | 100% |
| Alpha to energy confinement ratio (τ α/τₑ) lower limit | 30 | 0 | 100% |
| Electron density upper limit (nₑ<) | 30 | 0 | 100% |
| Plasma injected power (Pₐᵤₓ) upper limit | 17 | 1 | 57% |
| CS coil BOP current density limit | 15 | 2 | 50% |
| CS superconductor temperature margin lower limit | 15 | 0 | 50% |

## Variables bloquées contre leur borne (hypothèses limitantes)

| Variable (borne) | Nb configs |
|---|---|
| hfact (max) | 30 |
| q95 (min) | 30 |
| dx_tf_turn_steel (min) | 30 |
| c_tf_turn (max) | 30 |
