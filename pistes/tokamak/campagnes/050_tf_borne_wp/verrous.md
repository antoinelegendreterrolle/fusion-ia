# Verrous — 050_tf_borne_wp

_A-05a5 (Nb3Sn, base rr 1,0, R0 libre 5-12 m). Le plateau de champ crête TF (005 : B_pk ≈ 12,2 T, dérivé de la marge de la contrainte 25) tient-il quand on relâche les bornes du conducteur (c_tf_turn max 90 kA → 120-200 kA ; dx_tf_turn_steel min 8 → 4 mm) puis la borne qui prenait le relais en 010, dr_tf_wp_with_insulation min (boundl(140) 0,40 → 0,35 / 0,30 / 0,25 / 0,20 m) ? Quelle contrainte ou borne arrête ensuite, et le plafond de champ (14 ou 16 T) redevient-il actif ? Nouvelles colonnes lues dans le MFILE : B_pk_T (b_tf_inboard_peak_with_ripple, celui de la contrainte 25), B_pk_sym_T, dr_tf_wp_m, c_tf_turn_A, dx_tf_turn_steel_m. Contrôle `ref` = base inchangée (A-05h : R0 8,34772 m). Continuation par petits pas ; `t30_dir` = départ parallèle. Réponse provisoire (règle 3)._

Configurations : 25 · faisables : 25 · saturée : marge normalisée < 0.001 · proche : < 0.02

| Contrainte | Saturée (nb configs) | Proche (nb configs) | Part saturée |
|---|---|---|---|
| TF quench dump voltage upper limit | 25 | 0 | 100% |
| Burn time lower limit | 25 | 0 | 100% |
| CS Tresca yield criterion upper limit | 25 | 0 | 100% |
| CS superconductor temperature margin lower limit | 25 | 0 | 100% |
| Electron density upper limit (nₑ<) | 25 | 0 | 100% |
| TF coil superconductor critical current density upper limit | 25 | 0 | 100% |
| Net electric power lower limit | 25 | 0 | 100% |
| Alpha to energy confinement ratio (τ α/τₑ) lower limit | 25 | 0 | 100% |
| (PₛₑₚBₜ / q₉₅AR₀) upper limit | 25 | 0 | 100% |
| TF quench hotspot current density upper limit | 25 | 0 | 100% |
| TF coil case stress upper limit | 25 | 0 | 100% |

## Variables bloquées contre leur borne (hypothèses limitantes)

| Variable (borne) | Nb configs |
|---|---|
| hfact (max) | 25 |
| q95 (min) | 25 |
| dx_tf_turn_steel (min) | 20 |
| c_tf_turn (max) | 14 |
| dr_tf_wp_with_insulation (min) | 12 |
