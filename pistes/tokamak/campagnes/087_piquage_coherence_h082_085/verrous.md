# Verrous — 087_piquage_coherence_h082_085

_A-11q (provisoire). Question : avec la diffusion du courant physique par défaut dans la passerelle (A-11q), le H de cohérence 0D/1,5D de la machine de 400 MWe vaut ≈ 0,816 à αn 1,0 mais, extrapolé depuis H 0,77-0,80 (campagne 062), ≈ 0,80 à αn 0,5 et ≈ 0,84 à αn 1,5 : quels sont les optima PROCESS de la branche Pinj 75 MW à H 0,82 et 0,85 pour αn 0,5 à 1,5, afin d'interpoler au lieu d'extrapoler ? Chaînes 043 reprises telles quelles (contrôle : m_c082 et m_c085 au bit près contre 043), puis continuation par pas de 0,1 en αn depuis m_c082 et m_c085, comme 062. Base large_tokamak_rr10_IN.DAT, R0 <= 12 m._

Configurations : 55 · faisables : 55 · saturée : marge normalisée < 0.001 · proche : < 0.02

| Contrainte | Saturée (nb configs) | Proche (nb configs) | Part saturée |
|---|---|---|---|
| (PₛₑₚBₜ / q₉₅AR₀) upper limit | 55 | 0 | 100% |
| Net electric power lower limit | 55 | 0 | 100% |
| TF coil superconductor critical current density upper limit | 55 | 0 | 100% |
| Burn time lower limit | 55 | 0 | 100% |
| CS Tresca yield criterion upper limit | 55 | 0 | 100% |
| TF quench dump voltage upper limit | 55 | 0 | 100% |
| TF coil case stress upper limit | 55 | 0 | 100% |
| Alpha to energy confinement ratio (τ α/τₑ) lower limit | 55 | 0 | 100% |
| Electron density upper limit (nₑ<) | 55 | 0 | 100% |
| TF quench hotspot current density upper limit | 55 | 0 | 100% |
| CS coil BOP current density limit | 40 | 2 | 73% |
| Plasma injected power (Pₐᵤₓ) upper limit | 17 | 1 | 31% |
| CS superconductor temperature margin lower limit | 15 | 0 | 27% |

## Variables bloquées contre leur borne (hypothèses limitantes)

| Variable (borne) | Nb configs |
|---|---|
| hfact (max) | 55 |
| q95 (min) | 55 |
| dx_tf_turn_steel (min) | 55 |
| c_tf_turn (max) | 55 |
