# Verrous — 017_puissance_1200_1250

_A-05d3 (grand tokamak PROCESS, R0 libre, provisoire : chaîne non validée sur ITER, A-03). La campagne 015 (plafond de fusion 4000 MW) est faisable de 400 à 1200 MWe (R0 11,743 m, Pfus 3791 MW, coût 348,6 m$/kWh) ; g1250 (ifail 5, 8,5 s) renvoie le point g1200 inchangé (R0, Pfus identiques), avec comme seule violation notable Pnet −4 % (Pnet 1200 MW au lieu de 1250) : un échec sans déplacement du solveur, pas une infaisabilité (règle 4). À 1150-1200 MWe, c_tf_turn est à sa borne basse (65 kA) et f_a_tf_turn_cable_copper à sa borne haute (0,94). Questions : (1) par pas de 10 MWe depuis g1200 (e1210 à e1250, chaîne : ne lire que jusqu'au premier échec) et par un pas de 25 MWe (s1225), où commence réellement la perte de faisabilité et quelle contrainte casse ? (2) r1250 : g1250 refait depuis g1200 avec la borne R0 max relevée de 12 à 15 m (tous les points de cette campagne l'ont) : la borne R0 jouait-elle ? (3) r1250_cond : en plus, `boundl(60)` (c_tf_turn min) 65 → 40 kA et `boundu(59)` (cuivre) 0,94 → 0,96 (bornes relâchées, départ à l'intérieur) : les bornes du conducteur TF sont-elles le verrou à 1250 MWe ? Contrôle : la chaîne p400 à g1200 doit redonner 015 à 0,1 % près (R0 7,926 ; 9,427 ; 11,743 m). Un échec n'est pas une infaisabilité tant que le déplacement du solveur et les marges ne sont pas lus._

Configurations : 22 · faisables : 22 · saturée : marge normalisée < 0.001 · proche : < 0.02

| Contrainte | Saturée (nb configs) | Proche (nb configs) | Part saturée |
|---|---|---|---|
| CS Tresca yield criterion upper limit | 22 | 0 | 100% |
| Alpha to energy confinement ratio (τ α/τₑ) lower limit | 22 | 0 | 100% |
| TF quench dump voltage upper limit | 22 | 0 | 100% |
| TF quench hotspot current density upper limit | 22 | 0 | 100% |
| (PₛₑₚBₜ / q₉₅AR₀) upper limit | 22 | 0 | 100% |
| TF coil case stress upper limit | 22 | 0 | 100% |
| Net electric power lower limit | 22 | 0 | 100% |
| Electron density upper limit (nₑ<) | 22 | 0 | 100% |
| TF coil superconductor critical current density upper limit | 18 | 1 | 82% |
| CS coil BOP current density limit | 15 | 2 | 68% |
| Burn time lower limit | 12 | 0 | 55% |
| Pₛₑₚ > Pₗₕ consistency | 11 | 1 | 50% |
| CS superconductor temperature margin lower limit | 7 | 2 | 32% |
| Plasma injected power (Pₐᵤₓ) upper limit | 4 | 0 | 18% |
| Fusion power upper limit | 0 | 3 | 0% |

## Variables bloquées contre leur borne (hypothèses limitantes)

| Variable (borne) | Nb configs |
|---|---|
| q95 (min) | 22 |
| dx_tf_turn_steel (min) | 22 |
| f_nd_alpha_thermal_electron (max) | 18 |
| c_tf_turn (max) | 11 |
| c_tf_turn (min) | 9 |
| f_a_tf_turn_cable_copper (max) | 8 |
| hfact (max) | 5 |
| t_tf_superconductor_quench (max) | 1 |
