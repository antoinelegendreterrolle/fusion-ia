# Verrous — 011_puissance_electrique

_A-05d (grand tokamak PROCESS, R0 libre, provisoire : chaîne non validée sur le grand tokamak, A-03). Prolonge la campagne 001 (400 à 700 MWe, R0 max 12 m) jusqu'à la perte de faisabilité. Trois chaînes par continuation depuis p400 : série p (500 à 2000 MWe par pas de 100, R0 max 12 m comme en 001), série L (mêmes puissances, R0 max 20 m, démarre de p400 : sépare la limite de taille imposée de la physique), série d (350 à 100 MWe par pas de 50, R0 min abaissé de 8 à 5 m). Question : à quelle puissance la faisabilité se perd-elle, quelle contrainte ou borne casse en premier, et le prix de la puissance (R0, coût de l'électricité) suit-il l'économie d'échelle vue en 001 ? Toutes les bornes sont modifiées en direction relâchée (leçon de la campagne 008)._

Configurations : 39 · faisables : 17 · saturée : marge normalisée < 0.001 · proche : < 0.02

| Contrainte | Saturée (nb configs) | Proche (nb configs) | Part saturée |
|---|---|---|---|
| Electron density upper limit (nₑ<) | 17 | 0 | 100% |
| CS superconductor temperature margin lower limit | 17 | 0 | 100% |
| Net electric power lower limit | 17 | 0 | 100% |
| TF quench hotspot current density upper limit | 17 | 0 | 100% |
| TF quench dump voltage upper limit | 17 | 0 | 100% |
| TF coil case stress upper limit | 17 | 0 | 100% |
| Burn time lower limit | 17 | 0 | 100% |
| TF coil superconductor critical current density upper limit | 17 | 0 | 100% |
| (PₛₑₚBₜ / q₉₅AR₀) upper limit | 17 | 0 | 100% |
| CS Tresca yield criterion upper limit | 17 | 0 | 100% |
| Alpha to energy confinement ratio (τ α/τₑ) lower limit | 15 | 1 | 88% |
| Plasma injected power (Pₐᵤₓ) upper limit | 13 | 0 | 76% |
| Fusion power upper limit | 0 | 2 | 0% |
| CS coil BOP current density limit | 0 | 2 | 0% |

## Variables bloquées contre leur borne (hypothèses limitantes)

| Variable (borne) | Nb configs |
|---|---|
| q95 (min) | 17 |
| dx_tf_turn_steel (min) | 17 |
| c_tf_turn (max) | 17 |
| hfact (max) | 15 |
| f_nd_alpha_thermal_electron (max) | 4 |
| f_nd_alpha_thermal_electron (min) | 2 |

## Configurations sans solution faisable

- L1000
- L1100
- L1200
- L1300
- L1400
- L1500
- L1600
- L1700
- L1800
- L1900
- L2000
- p1000
- p1100
- p1200
- p1300
- p1400
- p1500
- p1600
- p1700
- p1800
- p1900
- p2000
