# Verrous — 032_grand_tokamak_rr10_divertor_haute_puissance

_A-05f3 (provisoire). Question : avec rr = 1,0, le grand tokamak plafonne-t-il vers 1130-1140 MWe parce que la fenêtre de Psep se ferme (Psep > PLH en bas, divertor PsepBt/qAR <= 10 en haut, toutes deux actives à r1100 et f1130 de 030), et jusqu'où la puissance monte-t-elle quand on relâche le divertor ? En 030, dernier point faisable f1130 (R0 14,604 m) ; f1140 ifail 5 avec Psep > PLH et tau_alpha/tau_E violées de 0,34 % et 0,32 % (le solveur a bougé, R0 14,866 m) ; a1150 ifail 5 sans pas ; f1150 et au-delà démarrés à froid (non informatifs). Chaîne de 030 refaite à l'identique jusqu'à f1130 (contrôles R0 13,8717 m à r1100 et 14,604 m à f1130) ; pas de 5 MWe de 1135 à 1150 depuis f1130 ; divertor 12 et 14 à 1130 MWe ; chaînes divertor 12 (jusqu'à 1350) et 14 (jusqu'à 1400) depuis r1100_pd12 et r1100_pd14 par pas de 25 MWe. À l'analyse : dernière puissance faisable avec divertor 10, 12, 14 ; R0 et coût à 1200 et 1350 MWe comparés à 022 (rr 0,6) ; marge de Psep > PLH le long des chaînes divertor._

Configurations : 47 · faisables : 40 · saturée : marge normalisée < 0.001 · proche : < 0.02

| Contrainte | Saturée (nb configs) | Proche (nb configs) | Part saturée |
|---|---|---|---|
| TF quench hotspot current density upper limit | 40 | 0 | 100% |
| Alpha to energy confinement ratio (τ α/τₑ) lower limit | 40 | 0 | 100% |
| TF quench dump voltage upper limit | 40 | 0 | 100% |
| CS Tresca yield criterion upper limit | 40 | 0 | 100% |
| (PₛₑₚBₜ / q₉₅AR₀) upper limit | 40 | 0 | 100% |
| Electron density upper limit (nₑ<) | 40 | 0 | 100% |
| Net electric power lower limit | 40 | 0 | 100% |
| TF coil case stress upper limit | 40 | 0 | 100% |
| CS coil BOP current density limit | 34 | 1 | 85% |
| TF coil superconductor critical current density upper limit | 30 | 2 | 75% |
| Burn time lower limit | 28 | 2 | 70% |
| Pₛₑₚ > Pₗₕ consistency | 14 | 2 | 35% |
| CS superconductor temperature margin lower limit | 6 | 0 | 15% |
| Plasma injected power (Pₐᵤₓ) upper limit | 4 | 0 | 10% |

## Variables bloquées contre leur borne (hypothèses limitantes)

| Variable (borne) | Nb configs |
|---|---|
| q95 (min) | 40 |
| dx_tf_turn_steel (min) | 36 |
| f_nd_alpha_thermal_electron (max) | 35 |
| c_tf_turn (max) | 26 |
| f_a_tf_turn_cable_copper (max) | 16 |
| t_tf_superconductor_quench (max) | 8 |
| dr_cs (min) | 5 |
| hfact (max) | 5 |
| c_tf_turn (min) | 4 |
| dr_tf_nose_case (min) | 2 |

## Configurations sans solution faisable

- d12_1300
- d12_1325
- d12_1350
- d14_1400
- g1140
- g1145
- g1150
