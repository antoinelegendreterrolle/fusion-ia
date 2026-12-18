# Verrous — 045_figure_merite_cout

_A-05e et A-05i8 (provisoire). Question : PROCESS peut-il minimiser le coût au lieu de R0 sur la machine de 400 MWe (large_tokamak_rr10_IN.DAT, i_figure_merit = 1) ? Test local du 2026-12-18 : avec i_figure_merit = 6 (coût de l'électricité, coe/100 dans process/core/solver/objectives.py v3.4.2), départ ref : ifail 2 après 200 itérations (889,7 s ; R0 9,8037 m, coe 397,90, PsepBt/qAR violée) ; démarrage à froid : contrainte 60 = NaN. On teste : (1) bascule directe en figure 6 et 7 (coût d'investissement, défaut de PROCESS) depuis ref (branche Pinj 75 MW) et ref_h (Pinj 200 MW) ; (2) epsvmc 1e-6 à 1e-4 ; (3) continuation sur la borne haute de R0 (8,5 -> 12 m) en figure 6 et 7 ; (4) coût lu le long d'un R0 imposé (figure R0, boundl(3) 8,5 -> 10,5 m), en sachant que l'optimiseur ne choisit alors plus rien d'autre que R0. Si une méthode converge (ifail 1), elle servira à refaire les leviers densité et q95 de 044 (A-05i8). Contrôles : ref R0 8,347724027 m et coe 535,52 (044), ref_h coe 603,61._

Configurations : 26 · faisables : 16 · saturée : marge normalisée < 0.001 · proche : < 0.02

| Contrainte | Saturée (nb configs) | Proche (nb configs) | Part saturée |
|---|---|---|---|
| Alpha to energy confinement ratio (τ α/τₑ) lower limit | 16 | 0 | 100% |
| TF quench hotspot current density upper limit | 16 | 0 | 100% |
| (PₛₑₚBₜ / q₉₅AR₀) upper limit | 16 | 0 | 100% |
| TF quench dump voltage upper limit | 16 | 0 | 100% |
| CS Tresca yield criterion upper limit | 16 | 0 | 100% |
| TF coil case stress upper limit | 16 | 0 | 100% |
| Electron density upper limit (nₑ<) | 16 | 0 | 100% |
| TF coil superconductor critical current density upper limit | 16 | 0 | 100% |
| CS superconductor temperature margin lower limit | 12 | 0 | 75% |
| Burn time lower limit | 11 | 0 | 69% |
| Net electric power lower limit | 10 | 0 | 62% |
| CS coil BOP current density limit | 4 | 0 | 25% |
| Plasma injected power (Pₐᵤₓ) upper limit | 3 | 0 | 19% |

## Variables bloquées contre leur borne (hypothèses limitantes)

| Variable (borne) | Nb configs |
|---|---|
| hfact (max) | 16 |
| q95 (min) | 16 |
| dx_tf_turn_steel (min) | 16 |
| c_tf_turn (max) | 12 |
| f_nd_alpha_thermal_electron (max) | 5 |
| rmajor (max) | 3 |

## Configurations sans solution faisable

- c6
- c6_eps4
- c6_eps5
- c6_eps6
- c6_h
- r_min085
- r_min090
- r_min095
- r_min100
- r_min105
