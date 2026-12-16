# Verrous — 043_hfact_branche_basse

_A-11h (provisoire). Question : sur la branche « Pinj 75 MW » de PROCESS (042 : m_c075, R0 10,4708 m, coût 791,81, meilleure que h_c075 de la branche Pinj 200 MW, R0 10,5876 m, coût 870,85), la passerelle TORAX donne encore +4,6 % de fusion à hfact 0,75 (+10,0 % à 0,73, +19,1 % à 0,70) : l'écart nul est extrapolé vers 0,77. Jusqu'où cette branche se prolonge-t-elle, et quels R0 et coût de 0,76 à 0,85 au pas de 0,01 (m_c076..m_c085 en chaîne depuis m_c075) ? Comparer à la branche Pinj 200 MW de 037/042 (h_c080 R0 10,1964 m, coût 816,54 ; h_c085 9,8536 m, 771,75). Contrôle : chaîne de 042 jusqu'à m_c075 inchangée, attendue au bit près (h_c070 R0 10,90975 m, m_c075 10,47083 m). Base large_tokamak_rr10_IN.DAT, R0 <= 12 m._

Configurations : 35 · faisables : 35 · saturée : marge normalisée < 0.001 · proche : < 0.02

| Contrainte | Saturée (nb configs) | Proche (nb configs) | Part saturée |
|---|---|---|---|
| Electron density upper limit (nₑ<) | 35 | 0 | 100% |
| TF quench dump voltage upper limit | 35 | 0 | 100% |
| Net electric power lower limit | 35 | 0 | 100% |
| Burn time lower limit | 35 | 0 | 100% |
| Alpha to energy confinement ratio (τ α/τₑ) lower limit | 35 | 0 | 100% |
| CS Tresca yield criterion upper limit | 35 | 0 | 100% |
| TF coil case stress upper limit | 35 | 0 | 100% |
| (PₛₑₚBₜ / q₉₅AR₀) upper limit | 35 | 0 | 100% |
| TF coil superconductor critical current density upper limit | 35 | 0 | 100% |
| TF quench hotspot current density upper limit | 35 | 0 | 100% |
| CS coil BOP current density limit | 20 | 2 | 57% |
| Plasma injected power (Pₐᵤₓ) upper limit | 17 | 1 | 49% |
| CS superconductor temperature margin lower limit | 15 | 0 | 43% |

## Variables bloquées contre leur borne (hypothèses limitantes)

| Variable (borne) | Nb configs |
|---|---|
| hfact (max) | 35 |
| q95 (min) | 35 |
| dx_tf_turn_steel (min) | 35 |
| c_tf_turn (max) | 35 |
