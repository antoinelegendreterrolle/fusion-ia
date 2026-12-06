# Verrous — 016_densite_bas_fin

_A-05c2 (grand tokamak PROCESS, R0 libre, provisoire : chaîne non validée sur ITER, A-03). La campagne 014 est faisable à un facteur de limite de densité de 0,9 (R0 8,341 m, +5,2 %, nₑ 7,67e19) ; à 0,8, un seul pas de -0,1 donne ifail 5 en 10,6 s avec le point de départ inchangé et la densité violée de -0,125 (le solveur n'a pas bougé) ; 0,7 et 0,6 sont des non-informations. Questions : (1) en descendant par pas de 0,02 depuis 0,9 (dnb088 à dnb070), où commence réellement l'infaisabilité et quelle contrainte casse en premier ? (2) un échec à 0,8 vient-il du point de départ ? dnb080_ne repart de dnb0_90 avec la densité de départ `nd_plasma_electrons_vol_avg` abaissée sous la nouvelle limite (6,5e19 ; la valeur de départ des params prime sur la solution de continuation, leçon de 008), puis dnb070_ne (5,6e19) et dnb060_ne (4,8e19). Contrôle : ref et dnb0_90 doivent redonner 014 (R0 7,926 m et 8,341 m à 0,1 % près). Règle 4 : pas de conclusion d'infaisabilité sans les pas fins ni l'essai à densité de départ abaissée._

Configurations : 16 · faisables : 6 · saturée : marge normalisée < 0.001 · proche : < 0.02

| Contrainte | Saturée (nb configs) | Proche (nb configs) | Part saturée |
|---|---|---|---|
| CS superconductor temperature margin lower limit | 6 | 0 | 100% |
| (PₛₑₚBₜ / q₉₅AR₀) upper limit | 6 | 0 | 100% |
| Burn time lower limit | 6 | 0 | 100% |
| Alpha to energy confinement ratio (τ α/τₑ) lower limit | 6 | 0 | 100% |
| TF quench hotspot current density upper limit | 6 | 0 | 100% |
| TF coil superconductor critical current density upper limit | 6 | 0 | 100% |
| CS Tresca yield criterion upper limit | 6 | 0 | 100% |
| Net electric power lower limit | 6 | 0 | 100% |
| TF quench dump voltage upper limit | 6 | 0 | 100% |
| Electron density upper limit (nₑ<) | 6 | 0 | 100% |
| TF coil case stress upper limit | 6 | 0 | 100% |
| Plasma injected power (Pₐᵤₓ) upper limit | 5 | 0 | 83% |
| nₑ₀ > nₑ pedestal constraint | 1 | 0 | 17% |

## Variables bloquées contre leur borne (hypothèses limitantes)

| Variable (borne) | Nb configs |
|---|---|
| hfact (max) | 6 |
| q95 (min) | 6 |
| dx_tf_turn_steel (min) | 6 |
| c_tf_turn (max) | 6 |

## Configurations sans solution faisable

- dnb060_ne
- dnb070
- dnb070_ne
- dnb072
- dnb074
- dnb076
- dnb078
- dnb080
- dnb080_ne
- dnb082
