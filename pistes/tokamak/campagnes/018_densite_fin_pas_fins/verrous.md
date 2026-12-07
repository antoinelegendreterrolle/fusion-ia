# Verrous — 018_densite_fin_pas_fins

_A-05c3 (grand tokamak PROCESS, R0 libre, provisoire : chaîne non validée sur ITER, A-03). La campagne 016 donne le dernier point faisable à un facteur de limite de densité de 0,84 (R0 8,564 m, Pfus 1637 MW, Pinj 75,06 MW, branche à faible chauffage, coût 571,1 m$/kWh) ; à 0,82 (ifail 5, 8,7 s) le solveur n'a pas bougé (R0 et Pfus identiques à 0,84) et la densité est violée de 2,4 % ; 0,80 et au-delà sont des non-informations (départ échoué). Questions : (1) depuis dnb084, par pas de 0,005 à 0,01 (dnb0835, dnb083, dnb0825, dnb082, toutes en parallèle depuis dnb084) : où commence réellement l'infaisabilité de la limite de densité et quelle contrainte casse ? (2) dnb082_ne et dnb080_ne : départ depuis dnb084 avec la densité de départ abaissée (6,4 et 6,2e19 m-3, sous la densité de dnb084, 6,716e19) : le solveur trouve-t-il un point à 0,82 ou 0,80 ? Contrôle : la chaîne ref à dnb084 doit redonner 016 à 0,1 % près (R0 7,926 ; 8,341 ; 8,564 m). Un échec n'est pas une infaisabilité tant que le déplacement du solveur et les marges ne sont pas lus._

Configurations : 12 · faisables : 6 · saturée : marge normalisée < 0.001 · proche : < 0.02

| Contrainte | Saturée (nb configs) | Proche (nb configs) | Part saturée |
|---|---|---|---|
| (PₛₑₚBₜ / q₉₅AR₀) upper limit | 6 | 0 | 100% |
| TF coil superconductor critical current density upper limit | 6 | 0 | 100% |
| TF quench hotspot current density upper limit | 6 | 0 | 100% |
| CS superconductor temperature margin lower limit | 6 | 0 | 100% |
| Electron density upper limit (nₑ<) | 6 | 0 | 100% |
| Alpha to energy confinement ratio (τ α/τₑ) lower limit | 6 | 0 | 100% |
| TF coil case stress upper limit | 6 | 0 | 100% |
| TF quench dump voltage upper limit | 6 | 0 | 100% |
| Burn time lower limit | 6 | 0 | 100% |
| CS Tresca yield criterion upper limit | 6 | 0 | 100% |
| Net electric power lower limit | 6 | 0 | 100% |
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

- dnb080_ne
- dnb082
- dnb0825
- dnb082_ne
- dnb083
- dnb0835
