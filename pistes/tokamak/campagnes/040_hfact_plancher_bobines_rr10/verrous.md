# Verrous — 040_hfact_plancher_bobines_rr10

_A-05i4 (provisoire). Question : à rr 1,0 (base large_tokamak_rr10_IN.DAT, R0 ≤ 25 m), 039 trouve le grand tokamak faisable jusqu'à hfact 0,51 (t_c051, R0 14,7292 m, coût 1689,19, falaise de coût +21,7 % depuis 0,52) avec le boîtier TF (dr_tf_nose_case 0,05 m) et le solénoïde (dr_cs 0,30 m) sur leurs bornes min ; t_c050 (borne 0,50, départ 0,49) s'arrête sans aucun pas. Le plancher de 0,51 est-il réel ou dû au pas / aux bornes du bobinage ? Chaîne de 039 refaite jusqu'à t_c051 (contrôle), puis pas de 0,005 (u_c0505 puis u_c050 ; v_c050 direct), relâchement de boundl(57) à 0,02 m (n_), de boundl(16) à 0,20 m (d_) ou des deux (nd_), et descente nd_ jusqu'à 0,45. Que coûte la falaise, et quelle contrainte prend le relais ?_

Configurations : 44 · faisables : 37 · saturée : marge normalisée < 0.001 · proche : < 0.02

| Contrainte | Saturée (nb configs) | Proche (nb configs) | Part saturée |
|---|---|---|---|
| CS Tresca yield criterion upper limit | 37 | 0 | 100% |
| TF quench dump voltage upper limit | 37 | 0 | 100% |
| Net electric power lower limit | 37 | 0 | 100% |
| (PₛₑₚBₜ / q₉₅AR₀) upper limit | 37 | 0 | 100% |
| TF coil case stress upper limit | 37 | 0 | 100% |
| TF quench hotspot current density upper limit | 36 | 0 | 97% |
| Alpha to energy confinement ratio (τ α/τₑ) lower limit | 29 | 5 | 78% |
| Burn time lower limit | 28 | 0 | 76% |
| Electron density upper limit (nₑ<) | 26 | 1 | 70% |
| TF coil superconductor critical current density upper limit | 26 | 0 | 70% |
| CS coil BOP current density limit | 23 | 2 | 62% |
| Plasma injected power (Pₐᵤₓ) upper limit | 17 | 1 | 46% |
| CS superconductor temperature margin lower limit | 14 | 0 | 38% |
| Pₛₑₚ > Pₗₕ consistency | 12 | 1 | 32% |

## Variables bloquées contre leur borne (hypothèses limitantes)

| Variable (borne) | Nb configs |
|---|---|
| hfact (max) | 37 |
| q95 (min) | 37 |
| dx_tf_turn_steel (min) | 33 |
| c_tf_turn (max) | 27 |
| t_tf_superconductor_quench (max) | 10 |
| f_a_tf_turn_cable_copper (max) | 10 |
| f_nd_alpha_thermal_electron (min) | 10 |
| dr_cs (min) | 4 |
| c_tf_turn (min) | 2 |
| dr_tf_nose_case (min) | 2 |
| f_a_tf_turn_cable_copper (min) | 1 |

## Configurations sans solution faisable

- n_c050
- nd_c045
- nd_c046
- nd_c047
- nd_c048
- u_c050
- v_c050
