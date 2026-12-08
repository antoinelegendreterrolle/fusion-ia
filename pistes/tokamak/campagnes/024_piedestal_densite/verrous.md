# Verrous — 024_piedestal_densite

_A-05c8 (grand tokamak PROCESS, 400 MWe, R0 libre, provisoire : chaine non validee sur ITER, A-03). 023 a explique le mur a x0,84 de la limite de densite (f_nd_plasma_electron_limit_max) : avec i_density_limit=7 la contrainte 5 porte sur la densite lineique, et la densite de pedestal est fixee a f_nd_plasma_pedestal_greenwald (defaut PROCESS 0,85, non fixe dans la base) x n_GW, separatrice 0,5 x n_GW, pedestal a rho=0,94 ; avec n0 >= n_ped (contrainte 81), n_line/n_GW >= 0,94 f_ped + 0,06 (f_ped+0,5)/2 = 0,8395 (verif_mur_piedestal.py). Question : quel est le prix de cette hypothese de pedestal, et le seuil se deplace-t-il comme predit ? Predictions : f_ped 0,75 -> seuil 0,7425 (fp75_075 faisable, fp75_074 infaisable) ; f_ped 0,65 -> seuil 0,6455 (fp65_066 faisable, fp65_064 infaisable). Aussi : f_ped 0,95 / 0,75 / 0,65 a la limite de densite de la base (ref_fp*), et R0, cout, Pinj le long des chaines descendantes. Controle : chaine ref -> dnb084 doit redonner 022 (R0 dnb084 8,56428 m). fp*_de84 = sauts directs (si la chaine casse)._

Configurations : 24 · faisables : 16 · saturée : marge normalisée < 0.001 · proche : < 0.02

| Contrainte | Saturée (nb configs) | Proche (nb configs) | Part saturée |
|---|---|---|---|
| Alpha to energy confinement ratio (τ α/τₑ) lower limit | 16 | 0 | 100% |
| Net electric power lower limit | 16 | 0 | 100% |
| TF quench hotspot current density upper limit | 16 | 0 | 100% |
| Burn time lower limit | 16 | 0 | 100% |
| TF coil superconductor critical current density upper limit | 16 | 0 | 100% |
| (PₛₑₚBₜ / q₉₅AR₀) upper limit | 16 | 0 | 100% |
| TF coil case stress upper limit | 16 | 0 | 100% |
| CS Tresca yield criterion upper limit | 16 | 0 | 100% |
| CS superconductor temperature margin lower limit | 16 | 0 | 100% |
| Electron density upper limit (nₑ<) | 16 | 0 | 100% |
| TF quench dump voltage upper limit | 16 | 0 | 100% |
| Plasma injected power (Pₐᵤₓ) upper limit | 7 | 0 | 44% |
| nₑ₀ > nₑ pedestal constraint | 1 | 1 | 6% |

## Variables bloquées contre leur borne (hypothèses limitantes)

| Variable (borne) | Nb configs |
|---|---|
| hfact (max) | 16 |
| q95 (min) | 16 |
| dx_tf_turn_steel (min) | 16 |
| c_tf_turn (max) | 16 |
| rmajor (max) | 1 |

## Configurations sans solution faisable

- fp65_064
- fp65_066
- fp65_068
- fp65_072
- fp65_072_de84
- fp65_076
- fp75_074
- ref_fp65
