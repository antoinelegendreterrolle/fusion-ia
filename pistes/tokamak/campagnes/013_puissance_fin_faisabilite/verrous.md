# Verrous — 013_puissance_fin_faisabilite

_A-05d suite (grand tokamak PROCESS, R0 libre, provisoire : chaîne non validée sur ITER, A-03). La campagne 011 est faisable de 100 à 900 MWe et échoue à 1000 MWe (ifail 5, un seul pas de +100 MWe depuis p900, règle 4) ; p1100 et au-delà sont des non-informations (départ à froid rejeté, valeurs de l'entrée). Questions : (1) où la faisabilité se perd-elle réellement quand on avance par pas de 25 MWe depuis p900 (f925 à f1075), et quelle contrainte casse en premier ? (2) un démarrage à froid à 1000 MWe (froid1000) donne-t-il un autre résultat que la continuation ? (3) la branche à faible puissance injectée (Pinj 79-84 MW, Q 34) vue à 800-900 MWe en 011 existe-t-elle à plus basse puissance : remontée b800 à b400 depuis p900 (par pas de 100 MWe), comparée à la branche à Pinj = 200 MW de 011 (p400 à p700), avec démarrages à froid à 600 et 900 MWe comme contrôles ? (4) f1000_q25 : à 1000 MWe, abaisser la borne basse de q95 (3,0 → 2,5, borne relâchée) lève-t-il l'infaisabilité (diagnostic de la contrainte PsepBt/qAR, la plus violée à p1000 en 011) ? La chaîne p400 à p900 refait 011 (contrôle : mêmes valeurs à 0,1 % près). Toutes les bornes sont modifiées en direction relâchée (leçon de la campagne 008)._

Configurations : 22 · faisables : 11 · saturée : marge normalisée < 0.001 · proche : < 0.02

| Contrainte | Saturée (nb configs) | Proche (nb configs) | Part saturée |
|---|---|---|---|
| (PₛₑₚBₜ / q₉₅AR₀) upper limit | 11 | 0 | 100% |
| Net electric power lower limit | 11 | 0 | 100% |
| TF coil superconductor critical current density upper limit | 11 | 0 | 100% |
| TF coil case stress upper limit | 11 | 0 | 100% |
| CS Tresca yield criterion upper limit | 11 | 0 | 100% |
| TF quench dump voltage upper limit | 11 | 0 | 100% |
| CS superconductor temperature margin lower limit | 11 | 0 | 100% |
| Alpha to energy confinement ratio (τ α/τₑ) lower limit | 11 | 0 | 100% |
| Burn time lower limit | 11 | 0 | 100% |
| TF quench hotspot current density upper limit | 11 | 0 | 100% |
| Electron density upper limit (nₑ<) | 11 | 0 | 100% |
| Plasma injected power (Pₐᵤₓ) upper limit | 7 | 0 | 64% |
| Fusion power upper limit | 0 | 1 | 0% |
| CS coil BOP current density limit | 0 | 1 | 0% |

## Variables bloquées contre leur borne (hypothèses limitantes)

| Variable (borne) | Nb configs |
|---|---|
| q95 (min) | 11 |
| dx_tf_turn_steel (min) | 11 |
| c_tf_turn (max) | 11 |
| hfact (max) | 10 |
| f_nd_alpha_thermal_electron (max) | 3 |

## Configurations sans solution faisable

- f1000
- f1000_q25
- f1025
- f1050
- f1075
- f925
- f950
- f975
- froid1000
- froid600
- froid900
