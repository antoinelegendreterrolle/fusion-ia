# Verrous — 090_prix_des_verrous_700mwe

_A-06c (provisoire). Question : le classement des verrous de A-06 (089, point 400 MWe, R0 8,348 m, cout 535,52) tient-il au point de cout minimal de la meme base ? Base large_tokamak_rr10_IN.DAT (beta total), figure de merite R0. Point choisi : r700 de la campagne 086 (700 MWe, R0 9,42006 m, cout 403,455 m$/kWh, minimum du cout de la chaine p400-r1100 de 086 ; Pinj 75 MW ; hfact 1,091 sous sa borne 1,2). La machine HTS (base ARC) n'est pas utilisable : references/arc_IN.DAT est un cas d'evaluation a supraconducteur artificiel (i_tf_sc_mat 4), une reference HTS optimisable est l'objet de A-05a2. Chaine p400 -> r500 -> r600 -> r700 copiee a l'identique de 086 (controle au bit pres : R0 9,42005951762363). A r700 : 11 contraintes saturees (les memes qu'a 400 MWe : c16, c33, c34, c35, c60, c62, c72, c68, c31, c05, c13) et 4 bornes atteintes (q95 min 3,0, acier de spire min 8 mm, courant de spire max 90 kA, et f_nd_alpha_thermal_electron max 0,10 (ixc 109), nouvelle par rapport a 400 MWe ; hfact n'est plus en butee). Chaque limite est relachee de 10 % dans le sens favorable (memes valeurs que 089), une config par limite ; hfact 1,32 garde comme controle (gain attendu nul si la borne reste inactive) ; c30 (chauffage max) omis, inactif a r700 (Pinj 75 MW). c16 700 -> 630 MWe donne l'echelle, pas un verrou. Deux departs : s_ = depuis r700 ; f_ = a froid (regle 4). *_tout = les 15 relachements ensemble, sans c16. A l'analyse : gain relatif de R0 et de coe_mUSD_kWh_1990 par limite et par depart, contrainte qui prend le relais, comparaison terme a terme avec le classement de 089 (fiches/prix_des_verrous.md) : les limites TF restent-elles bon marche, hfact/densite/q95 dominent-ils encore ? Un relachement qui ne converge pas n'est pas une infaisabilite (regle 4) : depart alternatif ou pas plus petit._

Configurations : 38 · faisables : 21 · saturée : marge normalisée < 0.001 · proche : < 0.02

| Contrainte | Saturée (nb configs) | Proche (nb configs) | Part saturée |
|---|---|---|---|
| Burn time lower limit | 21 | 0 | 100% |
| CS Tresca yield criterion upper limit | 21 | 0 | 100% |
| (PₛₑₚBₜ / q₉₅AR₀) upper limit | 21 | 0 | 100% |
| TF quench dump voltage upper limit | 21 | 0 | 100% |
| Electron density upper limit (nₑ<) | 21 | 0 | 100% |
| Alpha to energy confinement ratio (τ α/τₑ) lower limit | 21 | 0 | 100% |
| TF quench hotspot current density upper limit | 21 | 0 | 100% |
| CS superconductor temperature margin lower limit | 21 | 0 | 100% |
| Net electric power lower limit | 21 | 0 | 100% |
| TF coil case stress upper limit | 21 | 0 | 100% |
| TF coil superconductor critical current density upper limit | 19 | 0 | 90% |
| TF coil superconductor temperature margin lower limit | 2 | 0 | 10% |
| Plasma injected power (Pₐᵤₓ) upper limit | 1 | 0 | 5% |
| ⟨β⟩ upper limit | 1 | 0 | 5% |
| CS coil BOP current density limit | 0 | 12 | 0% |

## Variables bloquées contre leur borne (hypothèses limitantes)

| Variable (borne) | Nb configs |
|---|---|
| dx_tf_turn_steel (min) | 21 |
| c_tf_turn (max) | 21 |
| q95 (min) | 20 |
| f_nd_alpha_thermal_electron (max) | 16 |
| hfact (max) | 7 |

## Configurations sans solution faisable

- f_b_acier_spire_min
- f_b_courant_spire_max
- f_b_fraction_he_max
- f_b_hfact_max
- f_b_q95_min
- f_c05_densite
- f_c13_duree_palier
- f_c16_pnet_objectif
- f_c31_boitier_tf
- f_c33_courant_critique_tf
- f_c34_tension_decharge
- f_c35_point_chaud_tf
- f_c60_marge_temp_cs
- f_c62_cendres_he
- f_c68_divertor
- f_c72_tresca_cs
- f_tout
