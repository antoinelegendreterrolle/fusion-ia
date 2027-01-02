# Verrous — 093_cendres_he_puissance

_A-06d (provisoire). Question : à partir de quelle puissance les cendres d'hélium plafonnent-elles le confinement utile, et comment ce verrou dépend-il des deux hypothèses qui le fixent, la fraction d'hélium maximale f_He max (boundu(109), 0,10 dans la base, valeur du fichier d'exemple UKAEA) et tau_alpha/tau_E min (contrainte 62, 5 = défaut de PROCESS) ? Base large_tokamak_rr10_IN.DAT, figure de mérite R0. (1) Chaîne p400-r1100 de 086 copiée à l'identique (contrôle : r700 R0 9,42005951762363), plus t625/t650/t675 depuis r600 : dans 086, hfact est en butée jusqu'à r600 et f_nd_alpha_thermal_electron l'est à partir de r700. (2) À chacune des 11 puissances, trois relâchements depuis le point : tau_alpha/tau_E 5 -> 4,5 (x_*_tau45), f_He max 0,10 -> 0,11 (x_*_fhe011), hfact max 1,2 -> 1,32 (x_*_h132) : gain relatif de R0 et du coût ; la puissance où le prix de hfact tombe à ~0 et celui de f_He monte localise la bascule. (3) À 400 et 700 MWe, grille f_He max 0,05 / 0,075 / 0,10 / 0,15 x tau_alpha/tau_E min 4,5 / 5 / 6 / 7 / 8,5 / 10, par chaînes de continuation à petits pas (f_He par 0,0125-0,025, puis tau par 1-1,5) ; en resserrant f_He max, la valeur de départ de la variable d'itération 109 est mise sous la borne. Recalcul attendu (contre-expertise PR #10) : f_He requis = ratio x tau_E x S_alpha / n_e = 0,1006 à r700, 0,075 à 400 MWe : à 400 MWe la bascule devrait apparaître vers f_He max 0,075 ou tau 7. (4) g700_f1500_h132 : à f_He 0,15, hfact redevient-il le verrou ? Un échec n'est pas une infaisabilité (règle 4) : pas plus petit à la campagne suivante._

Configurations : 97 · faisables : 73 · saturée : marge normalisée < 0.001 · proche : < 0.02

| Contrainte | Saturée (nb configs) | Proche (nb configs) | Part saturée |
|---|---|---|---|
| TF quench hotspot current density upper limit | 73 | 0 | 100% |
| (PₛₑₚBₜ / q₉₅AR₀) upper limit | 73 | 0 | 100% |
| CS Tresca yield criterion upper limit | 73 | 0 | 100% |
| TF coil case stress upper limit | 73 | 0 | 100% |
| Net electric power lower limit | 73 | 0 | 100% |
| Electron density upper limit (nₑ<) | 73 | 0 | 100% |
| Alpha to energy confinement ratio (τ α/τₑ) lower limit | 73 | 0 | 100% |
| TF quench dump voltage upper limit | 73 | 0 | 100% |
| TF coil superconductor critical current density upper limit | 67 | 2 | 92% |
| Burn time lower limit | 65 | 0 | 89% |
| CS superconductor temperature margin lower limit | 47 | 2 | 64% |
| CS coil BOP current density limit | 26 | 8 | 36% |
| Pₛₑₚ > Pₗₕ consistency | 8 | 3 | 11% |

## Variables bloquées contre leur borne (hypothèses limitantes)

| Variable (borne) | Nb configs |
|---|---|
| q95 (min) | 73 |
| dx_tf_turn_steel (min) | 73 |
| c_tf_turn (max) | 60 |
| f_nd_alpha_thermal_electron (max) | 39 |
| hfact (max) | 37 |
| f_a_tf_turn_cable_copper (max) | 9 |
| c_tf_turn (min) | 7 |
| dr_cs (min) | 2 |
| t_tf_superconductor_quench (max) | 2 |

## Configurations sans solution faisable

- g400_f0500
- g400_f0500_t045
- g400_f0500_t060
- g400_f0500_t070
- g400_f0500_t085
- g400_f0500_t100
- g400_f0750_t085
- g400_f0750_t100
- g400_f1000_t100
- g700_f0500
- g700_f0500_t045
- g700_f0500_t060
- g700_f0500_t070
- g700_f0500_t085
- g700_f0500_t100
- g700_f0625
- g700_f0750_t060
- g700_f0750_t070
- g700_f0750_t085
- g700_f0750_t100
- g700_f1000_t070
- g700_f1000_t085
- g700_f1000_t100
- g700_f1500_t100
