# Verrous — 007_confinement_hfact

_A-05b (Nb3Sn, R0 libre). La référence plafonne le facteur de confinement hfact à boundu(10) = 1,2 (H98 = 1,2 est atteint dans toutes les configurations des campagnes 003 et 005 : hfact (max) saturé). Question : combien vaut un meilleur (ou moins bon) confinement ? On fait varier la borne haute de hfact de 0,8 à 1,5 (0,05 à 0,1 de pas, par continuation depuis ref, série montante et série descendante), avec R0 libre (boundl(3) = 5 m, objectif i_figure_merit = 1 : minimiser R0, plafond de champ de la référence). On mesure R0, Pfus, coût de l'électricité, et on nomme la contrainte qui prend le relais quand hfact cesse d'être la limite. La conclusion reste provisoire (chaîne non validée sur le grand tokamak, A-03)._

Configurations : 11 · faisables : 7 · saturée : marge normalisée < 0.001 · proche : < 0.02

| Contrainte | Saturée (nb configs) | Proche (nb configs) | Part saturée |
|---|---|---|---|
| TF coil case stress upper limit | 7 | 0 | 100% |
| TF coil superconductor critical current density upper limit | 7 | 0 | 100% |
| Burn time lower limit | 7 | 0 | 100% |
| Electron density upper limit (nₑ<) | 7 | 0 | 100% |
| CS Tresca yield criterion upper limit | 7 | 0 | 100% |
| Plasma injected power (Pₐᵤₓ) upper limit | 7 | 0 | 100% |
| TF quench dump voltage upper limit | 7 | 0 | 100% |
| (PₛₑₚBₜ / q₉₅AR₀) upper limit | 7 | 0 | 100% |
| TF quench hotspot current density upper limit | 7 | 0 | 100% |
| CS superconductor temperature margin lower limit | 7 | 0 | 100% |
| Alpha to energy confinement ratio (τ α/τₑ) lower limit | 7 | 0 | 100% |
| Net electric power lower limit | 7 | 0 | 100% |
| ⟨β⟩ upper limit | 1 | 0 | 14% |

## Variables bloquées contre leur borne (hypothèses limitantes)

| Variable (borne) | Nb configs |
|---|---|
| q95 (min) | 7 |
| dx_tf_turn_steel (min) | 7 |
| c_tf_turn (max) | 7 |
| hfact (max) | 6 |

## Configurations sans solution faisable

- h0_8
- h0_9
- h1_0
- h1_15
