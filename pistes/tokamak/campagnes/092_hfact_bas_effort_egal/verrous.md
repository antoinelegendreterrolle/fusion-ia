# Verrous — 092_hfact_bas_effort_egal

_A-06b (provisoire), reprise du cote bas de 091. Question : que coute une degradation du confinement d'un ecart publie (-15 % sur hfact, 1,2 -> 1,02 ; Hall, Zhang, Verdoolaege, IAEA FEC 2021, diapositive 13 : tau_E,th(ITER) = 3,02 +- 0,45 s) ? Les 4 echecs de 091 (code_1 en 3,7-6,8 s) sont l'erreur d'entree deja connue (CIMETIERE 2026-12-05, A-05b2) : hfact de depart au-dessus de la nouvelle borne. Ici hfact de depart = borne - 0,01. Chaine r_ par pas de 0,05 depuis ref ; chemins paralleles d_ (directement depuis ref) et f_ (a froid) pour ne pas perdre la serie derriere un premier echec. Base large_tokamak_rr10_IN.DAT, R0 5-12 m, ref = controle de 089/091 (R0 8,347724 m, cout 535,520). A l'analyse : gain relatif de R0 et coe_mUSD_kWh_1990 vs ref, compare a +15 % (091 : -5,46 % / -7,57 %) et au lineaire de 089._

Configurations : 9 · faisables : 9 · saturée : marge normalisée < 0.001 · proche : < 0.02

| Contrainte | Saturée (nb configs) | Proche (nb configs) | Part saturée |
|---|---|---|---|
| TF quench dump voltage upper limit | 9 | 0 | 100% |
| CS superconductor temperature margin lower limit | 9 | 0 | 100% |
| TF coil case stress upper limit | 9 | 0 | 100% |
| (PₛₑₚBₜ / q₉₅AR₀) upper limit | 9 | 0 | 100% |
| Alpha to energy confinement ratio (τ α/τₑ) lower limit | 9 | 0 | 100% |
| Electron density upper limit (nₑ<) | 9 | 0 | 100% |
| TF quench hotspot current density upper limit | 9 | 0 | 100% |
| Burn time lower limit | 9 | 0 | 100% |
| Net electric power lower limit | 9 | 0 | 100% |
| CS Tresca yield criterion upper limit | 9 | 0 | 100% |
| TF coil superconductor critical current density upper limit | 9 | 0 | 100% |
| CS coil BOP current density limit | 0 | 5 | 0% |

## Variables bloquées contre leur borne (hypothèses limitantes)

| Variable (borne) | Nb configs |
|---|---|
| hfact (max) | 9 |
| q95 (min) | 9 |
| dx_tf_turn_steel (min) | 9 |
| c_tf_turn (max) | 9 |
