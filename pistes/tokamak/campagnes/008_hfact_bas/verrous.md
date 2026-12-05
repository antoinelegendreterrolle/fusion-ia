# Verrous — 008_hfact_bas

_A-05b2 (Nb3Sn, R0 libre). La campagne 007 a échoué en 4,8 s (code_1) à hfact max = 1,15, 1,0, 0,9 et 0,8, alors que 1,1 converge (démarrage à froid) : probablement un point de départ inadapté (pas de 0,05 depuis ref), pas une infaisabilité. Question : jusqu'où le grand tokamak reste-t-il faisable quand on baisse la borne de hfact de 1,2 à 0,8 ? Une chaîne de continuation par pas de 0,02 (puis 0,05 sous 1,0) depuis ref, et trois démarrages à froid (1,15 ; 1,0 ; 0,8) pour séparer échec de départ et échec réel. Réponse provisoire (chaîne non validée sur le grand tokamak, A-03)._

Configurations : 18 · faisables : 4 · saturée : marge normalisée < 0.001 · proche : < 0.02

| Contrainte | Saturée (nb configs) | Proche (nb configs) | Part saturée |
|---|---|---|---|
| CS superconductor temperature margin lower limit | 4 | 0 | 100% |
| TF coil superconductor critical current density upper limit | 4 | 0 | 100% |
| Electron density upper limit (nₑ<) | 4 | 0 | 100% |
| Net electric power lower limit | 4 | 0 | 100% |
| Alpha to energy confinement ratio (τ α/τₑ) lower limit | 4 | 0 | 100% |
| TF quench dump voltage upper limit | 4 | 0 | 100% |
| TF quench hotspot current density upper limit | 4 | 0 | 100% |
| (PₛₑₚBₜ / q₉₅AR₀) upper limit | 4 | 0 | 100% |
| TF coil case stress upper limit | 4 | 0 | 100% |
| Plasma injected power (Pₐᵤₓ) upper limit | 4 | 0 | 100% |
| CS Tresca yield criterion upper limit | 4 | 0 | 100% |
| Burn time lower limit | 4 | 0 | 100% |

## Variables bloquées contre leur borne (hypothèses limitantes)

| Variable (borne) | Nb configs |
|---|---|
| hfact (max) | 4 |
| q95 (min) | 4 |
| dx_tf_turn_steel (min) | 4 |
| c_tf_turn (max) | 4 |

## Configurations sans solution faisable

- froid_h100
- froid_h80
- h100
- h102
- h104
- h106
- h108
- h110
- h114
- h118
- h80
- h85
- h90
- h95
