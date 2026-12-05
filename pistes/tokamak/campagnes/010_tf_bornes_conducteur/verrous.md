# Verrous — 010_tf_bornes_conducteur

_A-05a4 (Nb3Sn, R0 libre, plafond de champ TF 20 T). La campagne 005 a montré un plateau à B_pk = 12,2 T (R0 −0,08 % de 14 à 20 T) : vient-il du conducteur ou des bornes de la référence ? Variables bloquées contre leur borne dans la référence : c_tf_turn max 90 kA (boundu(60)) et dx_tf_turn_steel min 8 mm (boundl(58)). Série I : relâcher c_tf_turn max de 100 à 200 kA ; série E : abaisser dx_tf_turn_steel min de 7 à 4 mm ; série IE : les deux (c_tf_turn max 120 kA). Toutes par continuation depuis la solution à plafond 20 T. Ce sont des bornes en direction relâchée (pas de valeur de départ hors borne, leçon de la campagne 008). Réponse provisoire (chaîne non validée sur le grand tokamak, A-03)._

Configurations : 17 · faisables : 17 · saturée : marge normalisée < 0.001 · proche : < 0.02

| Contrainte | Saturée (nb configs) | Proche (nb configs) | Part saturée |
|---|---|---|---|
| TF quench hotspot current density upper limit | 17 | 0 | 100% |
| TF coil superconductor critical current density upper limit | 17 | 0 | 100% |
| CS Tresca yield criterion upper limit | 17 | 0 | 100% |
| Burn time lower limit | 17 | 0 | 100% |
| Electron density upper limit (nₑ<) | 17 | 0 | 100% |
| TF coil case stress upper limit | 17 | 0 | 100% |
| Alpha to energy confinement ratio (τ α/τₑ) lower limit | 17 | 0 | 100% |
| Net electric power lower limit | 17 | 0 | 100% |
| (PₛₑₚBₜ / q₉₅AR₀) upper limit | 17 | 0 | 100% |
| Plasma injected power (Pₐᵤₓ) upper limit | 17 | 0 | 100% |
| CS superconductor temperature margin lower limit | 17 | 0 | 100% |
| TF quench dump voltage upper limit | 17 | 0 | 100% |

## Variables bloquées contre leur borne (hypothèses limitantes)

| Variable (borne) | Nb configs |
|---|---|
| hfact (max) | 17 |
| q95 (min) | 17 |
| dx_tf_turn_steel (min) | 16 |
| c_tf_turn (max) | 16 |
| dr_tf_wp_with_insulation (min) | 3 |
