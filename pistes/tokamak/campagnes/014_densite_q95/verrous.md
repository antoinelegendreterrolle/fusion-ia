# Verrous — 014_densite_q95

_A-05c (grand tokamak PROCESS, R0 libre, provisoire : chaîne non validée sur ITER, A-03 ; voir 012). Sensibilité de la machine aux limites de stabilité. Série q : borne basse de q95 (boundl(18), 3,0 dans la référence) abaissée à 2,75, 2,5, 2,25, 2,0 par continuation depuis ref ; borne relâchée, mais q95 < 3 sort du domaine habituel (limite de kink) : la série mesure le gain en R0 et la contrainte qui prend le relais, pas une machine réaliste. Séries dnh / dnb : facteur d'échelle de la limite de densité de la contrainte 5 (`f_nd_plasma_electron_limit_max`, défaut PROCESS 1,0 : doc UKAEA, constraint_variables ; absent de large_tokamak_IN.DAT, donc `ref` = 1,0), relevé (1,1 ; 1,2 ; 1,4 ; 1,6 ; 2,0) puis abaissé (0,9 ; 0,8 ; 0,7 ; 0,6), chaînes par continuation depuis ref. Questions : de combien R0 et le coût varient-ils quand on relâche chacune de ces limites, quelle contrainte prend le relais, et où la machine devient-elle infaisable vers le bas (règle 4 : pas de conclusion d'infaisabilité sans les pas fins déjà prévus ici) ? Contrôle : les configurations sont des chaînes depuis `ref` ; si dnh1_1 est identique à ref, la contrainte de densité n'est pas saturée (ou le paramètre n'est pas pris en compte) : à diagnostiquer avant toute interprétation. La valeur de départ de ne n'est pas une borne de variable : abaisser le facteur ne crée pas l'erreur d'entrée de 008._

Configurations : 14 · faisables : 11 · saturée : marge normalisée < 0.001 · proche : < 0.02

| Contrainte | Saturée (nb configs) | Proche (nb configs) | Part saturée |
|---|---|---|---|
| (PₛₑₚBₜ / q₉₅AR₀) upper limit | 11 | 0 | 100% |
| TF coil case stress upper limit | 11 | 0 | 100% |
| Burn time lower limit | 11 | 0 | 100% |
| Net electric power lower limit | 11 | 0 | 100% |
| Plasma injected power (Pₐᵤₓ) upper limit | 11 | 0 | 100% |
| TF quench hotspot current density upper limit | 11 | 0 | 100% |
| CS Tresca yield criterion upper limit | 11 | 0 | 100% |
| TF quench dump voltage upper limit | 11 | 0 | 100% |
| TF coil superconductor critical current density upper limit | 10 | 0 | 91% |
| Alpha to energy confinement ratio (τ α/τₑ) lower limit | 10 | 0 | 91% |
| Electron density upper limit (nₑ<) | 10 | 0 | 91% |
| CS superconductor temperature margin lower limit | 10 | 0 | 91% |
| ⟨β⟩ upper limit | 4 | 1 | 36% |
| TF peak toroidal field upper limit | 1 | 0 | 9% |
| TF coil superconductor temperature margin lower limit | 1 | 0 | 9% |
| Neutron wall load upper limit | 0 | 1 | 0% |

## Variables bloquées contre leur borne (hypothèses limitantes)

| Variable (borne) | Nb configs |
|---|---|
| hfact (max) | 11 |
| c_tf_turn (max) | 11 |
| dx_tf_turn_steel (min) | 9 |
| q95 (min) | 7 |
| dr_tf_wp_with_insulation (min) | 2 |
| f_nd_alpha_thermal_electron (min) | 1 |

## Configurations sans solution faisable

- dnb0_6
- dnb0_7
- dnb0_8
