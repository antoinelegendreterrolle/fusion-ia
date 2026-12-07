# Verrous — 019_puissance_1250_plus

_A-05d4 (grand tokamak PROCESS, R0 libre, provisoire : chaîne non validée sur ITER, A-03). Analyse de 017 : la perte de faisabilité de 015 à 1250 MWe venait de la borne R0 max = 12 m du cas (R0 à 1250 MWe = 12,406 m) ; sans elle, 1200 à 1250 MWe sont faisables (e1250 : Pfus 3948,7 MW, marge de la limite de fusion 1,3 % du plafond de 4000 MW). Questions : (1) au-delà de 1250 MWe, avec R0 max = 25 m et plafond de fusion = 8000 MW (bornes relâchées, départ à l'intérieur), où commence réellement la perte de faisabilité et quelle contrainte casse ? (2) trois branches parallèles depuis e1250 (f1300, f1350, f1400 : pas de 50 à 150 MWe) et une chaîne par pas de 50 MWe (h1300 à h1600, à lire seulement jusqu'au premier échec). Contrôle : la chaîne p400 à e1250 (bornes de 017) doit redonner 017 à 0,1 % près (R0 11,743 m à g1200 ; 12,406 m à e1250). Un échec n'est pas une infaisabilité tant que le déplacement du solveur et les marges ne sont pas lus (règle 4)._

Configurations : 29 · faisables : 23 · saturée : marge normalisée < 0.001 · proche : < 0.02

| Contrainte | Saturée (nb configs) | Proche (nb configs) | Part saturée |
|---|---|---|---|
| TF quench dump voltage upper limit | 23 | 0 | 100% |
| Net electric power lower limit | 23 | 0 | 100% |
| TF quench hotspot current density upper limit | 23 | 0 | 100% |
| Alpha to energy confinement ratio (τ α/τₑ) lower limit | 23 | 0 | 100% |
| TF coil case stress upper limit | 23 | 0 | 100% |
| Electron density upper limit (nₑ<) | 23 | 0 | 100% |
| (PₛₑₚBₜ / q₉₅AR₀) upper limit | 23 | 0 | 100% |
| CS Tresca yield criterion upper limit | 23 | 0 | 100% |
| CS coil BOP current density limit | 16 | 2 | 70% |
| TF coil superconductor critical current density upper limit | 16 | 1 | 70% |
| Pₛₑₚ > Pₗₕ consistency | 12 | 1 | 52% |
| Burn time lower limit | 12 | 0 | 52% |
| CS superconductor temperature margin lower limit | 7 | 2 | 30% |
| Plasma injected power (Pₐᵤₓ) upper limit | 4 | 0 | 17% |
| Fusion power upper limit | 0 | 1 | 0% |

## Variables bloquées contre leur borne (hypothèses limitantes)

| Variable (borne) | Nb configs |
|---|---|
| q95 (min) | 23 |
| dx_tf_turn_steel (min) | 23 |
| f_nd_alpha_thermal_electron (max) | 19 |
| c_tf_turn (max) | 11 |
| f_a_tf_turn_cable_copper (max) | 10 |
| c_tf_turn (min) | 9 |
| hfact (max) | 5 |
| t_tf_superconductor_quench (max) | 2 |

## Configurations sans solution faisable

- f1400
- h1400
- h1450
- h1500
- h1550
- h1600
