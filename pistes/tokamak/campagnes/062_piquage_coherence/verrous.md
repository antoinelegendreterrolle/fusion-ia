# Verrous — 062_piquage_coherence

_A-11i (provisoire). Question : quand le piquage de densité de PROCESS passe de αn 1,0 (base) à 0,5 ou 1,5, comment changent Pfus, R0 et coût des optima de la branche Pinj 75 MW (043 : m_c075, m_c077, m_c080, H 0,75 / 0,77 / 0,80) ? Sert à réestimer le H de cohérence 0D/1,5D (A-11h, H ≈ 0,769) : TORAX seul (passerelle, αn prescrit) donne Pfus ×0,486 à αn 0,5 et ×1,078 à αn 1,5 sur m_c077 (`torax/a11i_piquage/tableau.md`) ; proxy PROCESS à ⟨T⟩ et machine fixés ×0,954 / ×1,038. Chaînes de continuation par pas de 0,1 en αn depuis chaque m_c0xx. Contrôle : chaîne de 043 jusqu'à m_c080 au bit près. Base large_tokamak_rr10_IN.DAT, R0 <= 12 m._

Configurations : 60 · faisables : 60 · saturée : marge normalisée < 0.001 · proche : < 0.02

| Contrainte | Saturée (nb configs) | Proche (nb configs) | Part saturée |
|---|---|---|---|
| Net electric power lower limit | 60 | 0 | 100% |
| TF quench hotspot current density upper limit | 60 | 0 | 100% |
| Alpha to energy confinement ratio (τ α/τₑ) lower limit | 60 | 0 | 100% |
| (PₛₑₚBₜ / q₉₅AR₀) upper limit | 60 | 0 | 100% |
| CS Tresca yield criterion upper limit | 60 | 0 | 100% |
| Electron density upper limit (nₑ<) | 60 | 0 | 100% |
| TF coil superconductor critical current density upper limit | 60 | 0 | 100% |
| TF coil case stress upper limit | 60 | 0 | 100% |
| TF quench dump voltage upper limit | 60 | 0 | 100% |
| Burn time lower limit | 60 | 0 | 100% |
| CS coil BOP current density limit | 45 | 2 | 75% |
| Plasma injected power (Pₐᵤₓ) upper limit | 17 | 1 | 28% |
| CS superconductor temperature margin lower limit | 15 | 0 | 25% |

## Variables bloquées contre leur borne (hypothèses limitantes)

| Variable (borne) | Nb configs |
|---|---|
| hfact (max) | 60 |
| q95 (min) | 60 |
| dx_tf_turn_steel (min) | 60 |
| c_tf_turn (max) | 60 |
