# Verrous — 051_tf_limites_bobine

_A-05a6 (Nb3Sn, base rr 1,0, R0 libre 5-12 m, bornes de t20 de 050 : 200 kA, acier 4 mm, wp 0,20 m, plafond 20 T). Au bout de 050, quatre contraintes TF sont saturées : c31 contrainte du boîtier (sig_tf_case_max 750 MPa), c33 courant critique (f_j_tf_wp_critical_max 0,7), c34 tension de décharge (v_tf_coil_dump_quench_max_kv 10 kV), c35 point chaud (temp_tf_conductor_quench_max 150 K). Laquelle commande le plateau de champ crête (B_pk 11,26 T) et R0 ? Chaque limite relâchée seule de +5/10/20/30 % (chaînes de continuation), puis c34+c35 ensemble (couplées par le temps de décharge), puis les quatre. Lire B_pk_T, R0, coût, et la contrainte qui prend le relais. Contrôle `t20` = 050/t20 (R0 8,25396 m). `tout_130_dir` = départ parallèle ; `tout_130_p14` = plafond 14 T remis. Réponse provisoire._

Configurations : 27 · faisables : 27 · saturée : marge normalisée < 0.001 · proche : < 0.02

| Contrainte | Saturée (nb configs) | Proche (nb configs) | Part saturée |
|---|---|---|---|
| TF quench hotspot current density upper limit | 27 | 0 | 100% |
| CS Tresca yield criterion upper limit | 27 | 0 | 100% |
| Burn time lower limit | 27 | 0 | 100% |
| Alpha to energy confinement ratio (τ α/τₑ) lower limit | 27 | 0 | 100% |
| (PₛₑₚBₜ / q₉₅AR₀) upper limit | 27 | 0 | 100% |
| TF quench dump voltage upper limit | 27 | 0 | 100% |
| CS superconductor temperature margin lower limit | 27 | 0 | 100% |
| Net electric power lower limit | 27 | 0 | 100% |
| Electron density upper limit (nₑ<) | 27 | 0 | 100% |
| TF coil case stress upper limit | 21 | 0 | 78% |
| TF coil superconductor critical current density upper limit | 17 | 2 | 63% |
| TF coil superconductor temperature margin lower limit | 10 | 0 | 37% |
| TF coil conduit stress upper limit | 8 | 0 | 30% |

## Variables bloquées contre leur borne (hypothèses limitantes)

| Variable (borne) | Nb configs |
|---|---|
| hfact (max) | 27 |
| q95 (min) | 27 |
| dx_tf_turn_steel (min) | 19 |
