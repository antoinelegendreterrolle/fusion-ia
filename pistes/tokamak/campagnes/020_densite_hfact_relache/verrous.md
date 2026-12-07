# Verrous — 020_densite_hfact_relache

_A-05c4 (grand tokamak PROCESS, R0 libre, provisoire : chaîne non validée sur ITER, A-03). Analyse de 018 : de x0,835 à x0,82 depuis dnb084 (branche à faible chauffage, Pinj 75,06 MW), les 4 pas parallèles échouent (ifail 5) sans déplacer le solveur (R0 8,5643 m identique) ; la violation de densité est celle de la limite abaissée (-0,6 % à x0,835) : ce n'est pas la densité seule qui coince. À dnb084, les bornes atteintes sont hfact (max), q95 (min), dx_tf_turn_steel (min) et c_tf_turn (max). Questions : (1) en relâchant la borne max de hfact de 1,2 à 1,5 (hf083, hf082, hf080), la limite de densité x0,82 devient-elle faisable ? hfact est-il le verrou de la branche à faible chauffage ? (2) en relâchant la borne max de c_tf_turn de 90 à 150 kA (ct082) ? (3) les deux (hc082), puis chaîne hc080 à hc074 par pas de 0,02 (à lire jusqu'au premier échec). Contrôle : la chaîne ref à dnb084 doit redonner 016 et 018 à 0,1 % près (R0 7,926 ; 8,341 ; 8,564 m). Les bornes sont relâchées avec un départ à l'intérieur (leçon de 008). Un échec n'est pas une infaisabilité tant que le déplacement du solveur et les marges ne sont pas lus (règle 4)._

Configurations : 15 · faisables : 6 · saturée : marge normalisée < 0.001 · proche : < 0.02

| Contrainte | Saturée (nb configs) | Proche (nb configs) | Part saturée |
|---|---|---|---|
| Electron density upper limit (nₑ<) | 6 | 0 | 100% |
| TF quench dump voltage upper limit | 6 | 0 | 100% |
| Alpha to energy confinement ratio (τ α/τₑ) lower limit | 6 | 0 | 100% |
| TF coil case stress upper limit | 6 | 0 | 100% |
| TF quench hotspot current density upper limit | 6 | 0 | 100% |
| CS Tresca yield criterion upper limit | 6 | 0 | 100% |
| TF coil superconductor critical current density upper limit | 6 | 0 | 100% |
| Net electric power lower limit | 6 | 0 | 100% |
| Burn time lower limit | 6 | 0 | 100% |
| (PₛₑₚBₜ / q₉₅AR₀) upper limit | 6 | 0 | 100% |
| CS superconductor temperature margin lower limit | 6 | 0 | 100% |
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

- ct082
- hc074
- hc076
- hc078
- hc080
- hc082
- hf080
- hf082
- hf083
