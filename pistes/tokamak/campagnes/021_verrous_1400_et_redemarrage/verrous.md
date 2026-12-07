# Verrous — 021_verrous_1400_et_redemarrage

_A-05d5 + A-05c5 (grand tokamak PROCESS, R0 libre, provisoire : chaîne non validée sur ITER, A-03). Questions. (1) Puissance : en 019, 1350 MWe est faisable (R0 13,839 m, coût 384,56) et 1400 MWe échoue (ifail 5, violations < 0,7 %) avec quatre bornes atteintes (dr_cs min 0,3 m, dr_tf_nose_case min 0,05 m, t_tf_superconductor_quench max 100 s, c_tf_turn max 90 kA) et PsepBt/qAR ou tau_alpha/tau_E en violation. Depuis h1350, 1400 MWe est essayé avec chaque borne relâchée seule (b1400_dr : boundl(16) 0,3 -> 0,2 ; b1400_qt : boundu(56) 100 -> 200 ; b1400_ns : boundl(57) 0,05 -> 0,02 ; b1400_ct : boundu(60) 90 -> 150 kA ; b1400_pd : p_div_bt_q_aspect_rmajor_max_mw 10 -> 12), puis toutes ensemble (b1400_all), plus 1375 MWe avec les bornes d'origine (b1375) ou relâchées (b1375_all), et b1450_all depuis b1400_all (à lire seulement si b1400_all est faisable). Quelle borne fait passer 1400 MWe ? (2) Limite de densité : 014, 016, 018, 020 echouent toutes sans deplacer le solveur sous x0,84 ; 020 montre que hfact max et c_tf_turn max ne sont pas en cause, et que le point dnb084 (faisable, marge boitier TF +2,6e-11) est vu comme viole de -0,84 % (boitier TF) par ses descendants. Test discriminant : rep084 a exactement les memes parametres que dnb084 et part de dnb084 ; s'il echoue avec ces violations, le redemarrage (depart_de) est en cause et les echecs sans deplacement de 014-020 sont suspects d'etre un artefact. s083, s0825 et s080 partent de dnb086 (R0 8,544 m, Pinj 200 MW) au lieu de dnb084, pour sauter l'etape de la branche a faible chauffage. Controles : la chaine p400 a h1350 doit redonner 019 a 0,1 % pres (R0 9,5533 m a g925, 11,7426 m a g1200, 12,4059 m a h1250, 13,8392 m a h1350) ; la chaine ref a dnb084 doit redonner 020 (R0 8,5643 m). Un echec n'est pas une infaisabilite tant que le deplacement du solveur et les marges ne sont pas lus (regle 4) ; ne rien tirer d'une config dont le depart n'est pas faisable (demarrage a froid)._

Configurations : 36 · faisables : 32 · saturée : marge normalisée < 0.001 · proche : < 0.02

| Contrainte | Saturée (nb configs) | Proche (nb configs) | Part saturée |
|---|---|---|---|
| Net electric power lower limit | 32 | 0 | 100% |
| CS Tresca yield criterion upper limit | 32 | 0 | 100% |
| TF quench hotspot current density upper limit | 32 | 0 | 100% |
| Electron density upper limit (nₑ<) | 32 | 0 | 100% |
| TF coil case stress upper limit | 32 | 0 | 100% |
| TF quench dump voltage upper limit | 32 | 0 | 100% |
| Alpha to energy confinement ratio (τ α/τₑ) lower limit | 32 | 0 | 100% |
| (PₛₑₚBₜ / q₉₅AR₀) upper limit | 32 | 0 | 100% |
| TF coil superconductor critical current density upper limit | 25 | 0 | 78% |
| Burn time lower limit | 23 | 0 | 72% |
| CS coil BOP current density limit | 18 | 2 | 56% |
| CS superconductor temperature margin lower limit | 14 | 2 | 44% |
| Pₛₑₚ > Pₗₕ consistency | 13 | 2 | 41% |
| Plasma injected power (Pₐᵤₓ) upper limit | 9 | 0 | 28% |
| nₑ₀ > nₑ pedestal constraint | 2 | 0 | 6% |
| TF coil superconductor temperature margin lower limit | 0 | 1 | 0% |

## Variables bloquées contre leur borne (hypothèses limitantes)

| Variable (borne) | Nb configs |
|---|---|
| q95 (min) | 32 |
| dx_tf_turn_steel (min) | 29 |
| f_nd_alpha_thermal_electron (max) | 21 |
| c_tf_turn (max) | 19 |
| hfact (max) | 12 |
| f_a_tf_turn_cable_copper (max) | 7 |
| c_tf_turn (min) | 5 |
| t_tf_superconductor_quench (max) | 4 |
| dr_cs (min) | 3 |
| dr_tf_nose_case (min) | 2 |
| f_a_tf_turn_cable_copper (min) | 1 |

## Configurations sans solution faisable

- b1400_ns
- s080
- s0825
- s083
