# Verrous — 025_piedestal_r0_libre

_A-05c9 (grand tokamak PROCESS, 400 MWe, provisoire : chaine non validee sur ITER, A-03). 024 a confirme le seuil de piedestal a f_ped 0,75 (zero de la marge con081 = 0,74250, fp75_075 faisable, fp75_074 infaisable) mais n'a pas pu tester f_ped 0,65 : sous f_lim 0,80 la chaine bute sur la borne R0 <= 9 m (boundu(3) de la base ; fp65_072_de84 R0 = 9,000 m, Pnet -5,8 %, PsepBt/qAR -10,9 %), et deux timeouts (ref_fp65, fp65_076). Question : en relevant la borne R0 a 12 m, la chaine f_ped 0,65 descend-elle jusqu'au seuil predit 0,6455 (fp65_066 et fp65_065 faisables, fp65_064 infaisable) ? Quel R0 et quel cout pour une limite de densite a 0,66 n_GW ? Controles : dnb084 R0 8,56428 m et fp75_075 R0 8,9239 m (024, borne non atteinte). fp75_074 doit rester infaisable (seuil 0,7425 : analytique). Continuation ref -> ref_fp65 par pas de 0,05 en f_ped (regle 4)._

Configurations : 30 · faisables : 27 · saturée : marge normalisée < 0.001 · proche : < 0.02

| Contrainte | Saturée (nb configs) | Proche (nb configs) | Part saturée |
|---|---|---|---|
| CS Tresca yield criterion upper limit | 27 | 0 | 100% |
| TF quench hotspot current density upper limit | 27 | 0 | 100% |
| (PₛₑₚBₜ / q₉₅AR₀) upper limit | 27 | 0 | 100% |
| Electron density upper limit (nₑ<) | 27 | 0 | 100% |
| Alpha to energy confinement ratio (τ α/τₑ) lower limit | 27 | 0 | 100% |
| TF coil superconductor critical current density upper limit | 27 | 0 | 100% |
| Burn time lower limit | 27 | 0 | 100% |
| Net electric power lower limit | 27 | 0 | 100% |
| TF coil case stress upper limit | 27 | 0 | 100% |
| TF quench dump voltage upper limit | 27 | 0 | 100% |
| CS superconductor temperature margin lower limit | 25 | 0 | 93% |
| Plasma injected power (Pₐᵤₓ) upper limit | 9 | 0 | 33% |
| CS coil BOP current density limit | 3 | 1 | 11% |
| nₑ₀ > nₑ pedestal constraint | 1 | 3 | 4% |
| TF coil superconductor temperature margin lower limit | 0 | 2 | 0% |

## Variables bloquées contre leur borne (hypothèses limitantes)

| Variable (borne) | Nb configs |
|---|---|
| q95 (min) | 27 |
| dx_tf_turn_steel (min) | 27 |
| c_tf_turn (max) | 27 |
| hfact (max) | 22 |
| f_nd_alpha_thermal_electron (max) | 5 |

## Configurations sans solution faisable

- fp65_064
- fp65_076
- fp75_074
