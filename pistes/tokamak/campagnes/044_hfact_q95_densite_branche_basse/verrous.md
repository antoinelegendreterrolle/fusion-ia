# Verrous — 044_hfact_q95_densite_branche_basse

_A-05i7 (provisoire). Question : la cartographie de A-05i (037) a suivi pour hfact < 1,2 la branche « Pinj 200 MW » de PROCESS (chaîne h_c, départ ref_h), plus chère de 9 à 11 % que la branche « Pinj 75 MW » (043 : m_c085 R0 9,77902 m, coût 695,81 contre h_c085 9,85356 m, 771,75 ; ref 535,52 contre ref_h 603,61 à 1,2) ; en 037, les chaînes l_dnh (densité) et l_q (q95) parties de ref sautent aussi sur la branche Pinj 200 MW (l_dnh1_2, l_q2_25). Sur la branche Pinj 75 MW : (1) quels R0 et coût de hfact 0,86 à 1,20 (m_c086..m_c120, chaîne montante depuis m_c085 ; m_c120 doit retrouver ref) et la chaîne descendante depuis ref (l_c118..l_c086, pas 0,02) donne-t-elle les mêmes points ? (2) quel gain de R0 et de coût pour une densité ×1,05 à ×2,0 (l_dn*, pas fins) et un q95 minimal 2,9 à 2,0 (l_q*, pas 0,05-0,10), et ces chaînes restent-elles à Pinj ≈ 75 MW ? Les écarts relatifs de A-05i (densité ×2 : R0 −15,6 % ; hfact 1,5) changent-ils ? Contrôle : chaîne de 043 (ref … m_c085) au bit près (m_c085 R0 9,779021685779508 m). Base large_tokamak_rr10_IN.DAT, R0 <= 12 m. hfact > 1,2 : déjà sur la branche Pinj 75 MW en 037 (l_hf*), non refait._

Configurations : 116 · faisables : 116 · saturée : marge normalisée < 0.001 · proche : < 0.02

| Contrainte | Saturée (nb configs) | Proche (nb configs) | Part saturée |
|---|---|---|---|
| Electron density upper limit (nₑ<) | 116 | 0 | 100% |
| TF quench hotspot current density upper limit | 116 | 0 | 100% |
| (PₛₑₚBₜ / q₉₅AR₀) upper limit | 116 | 0 | 100% |
| TF quench dump voltage upper limit | 116 | 0 | 100% |
| Alpha to energy confinement ratio (τ α/τₑ) lower limit | 116 | 0 | 100% |
| TF coil superconductor critical current density upper limit | 116 | 0 | 100% |
| Burn time lower limit | 116 | 0 | 100% |
| Net electric power lower limit | 116 | 0 | 100% |
| TF coil case stress upper limit | 116 | 0 | 100% |
| CS Tresca yield criterion upper limit | 116 | 0 | 100% |
| CS superconductor temperature margin lower limit | 79 | 6 | 68% |
| Plasma injected power (Pₐᵤₓ) upper limit | 38 | 1 | 33% |
| CS coil BOP current density limit | 37 | 15 | 32% |

## Variables bloquées contre leur borne (hypothèses limitantes)

| Variable (borne) | Nb configs |
|---|---|
| hfact (max) | 116 |
| q95 (min) | 115 |
| c_tf_turn (max) | 114 |
| dx_tf_turn_steel (min) | 112 |
| dr_tf_wp_with_insulation (min) | 8 |
| dr_tf_nose_case (min) | 2 |
