# Verrous — 023_densite_autres_branches

_A-05c7 (grand tokamak PROCESS, R0 libre, provisoire : chaine non validee sur ITER, A-03). Limite de densite (f_nd_plasma_electron_limit_max) sous x0,84 : de 016 a 022, toute descente sous x0,84 depuis dnb084 ou dnb086 (400 MWe, PsepBt/qAR 10) laisse le solveur immobile, meme en relachant hfact, c_tf_turn, PsepBt/qAR, Pnet ou q95 (022). Idee nouvelle : changer de branche AVANT de descendre en densite, depuis un point ou la fenetre de puissance au separatrice est large. Branche a : 400 MWe avec PsepBt/qAR 12 (p400_pd12, Psep>PLH marge 0,848 en 022). Branche b : 900 MWe (p900, Pinj 84 MW, PsepBt/qAR 10). Chaque branche : chaine x0,95 -> x0,84, puis x0,82 et x0,80 en parallele depuis x0,84, et x0,82 depuis x0,86 (pas de chaine derriere un pas qui peut echouer). A lire : la chaine passe-t-elle sous x0,84 ? R0, cout, Pinj, contrainte qui prend le relais ; un echec sans deplacement du solveur n'est pas une infaisabilite (regle 4). Controles : p400/p900 doivent redonner 022 (R0 7,92605 / 9,42683 m), p400_pd12 = 7,82845 m._

Configurations : 23 · faisables : 17 · saturée : marge normalisée < 0.001 · proche : < 0.02

| Contrainte | Saturée (nb configs) | Proche (nb configs) | Part saturée |
|---|---|---|---|
| TF coil superconductor critical current density upper limit | 17 | 0 | 100% |
| Alpha to energy confinement ratio (τ α/τₑ) lower limit | 17 | 0 | 100% |
| CS Tresca yield criterion upper limit | 17 | 0 | 100% |
| TF coil case stress upper limit | 17 | 0 | 100% |
| (PₛₑₚBₜ / q₉₅AR₀) upper limit | 17 | 0 | 100% |
| Electron density upper limit (nₑ<) | 17 | 0 | 100% |
| TF quench dump voltage upper limit | 17 | 0 | 100% |
| Net electric power lower limit | 17 | 0 | 100% |
| TF quench hotspot current density upper limit | 17 | 0 | 100% |
| Burn time lower limit | 16 | 0 | 94% |
| CS superconductor temperature margin lower limit | 12 | 0 | 71% |
| Plasma injected power (Pₐᵤₓ) upper limit | 6 | 0 | 35% |
| CS coil BOP current density limit | 5 | 1 | 29% |
| Pₛₑₚ > Pₗₕ consistency | 2 | 1 | 12% |
| nₑ₀ > nₑ pedestal constraint | 2 | 0 | 12% |

## Variables bloquées contre leur borne (hypothèses limitantes)

| Variable (borne) | Nb configs |
|---|---|
| q95 (min) | 17 |
| dx_tf_turn_steel (min) | 17 |
| c_tf_turn (max) | 15 |
| hfact (max) | 11 |
| f_nd_alpha_thermal_electron (max) | 7 |
| f_a_tf_turn_cable_copper (max) | 1 |
| c_tf_turn (min) | 1 |

## Configurations sans solution faisable

- a80_de84
- a82_de84
- a82_de86
- b80_de84
- b82_de84
- b82_de86
