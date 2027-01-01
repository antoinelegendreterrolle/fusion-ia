# Verrous — 091_prix_effort_egal

_A-06b (provisoire). Question : le classement des verrous de A-06 (089, relachement uniforme de 10 %) change-t-il si chaque limite est deplacee d'un ecart PUBLIE plutot que de 10 % ? Base large_tokamak_rr10_IN.DAT, R0 libre 5-12 m, ref copiee a l'identique de 089 (controle : R0 8,347724 m, cout 535,520). Confinement : +-15 % sur hfact (1,2 -> 1,38 et 1,02), d'apres Hall, Zhang, Verdoolaege, IAEA FEC 2021, diapositive 13 : ITPA20 predit tau_E,th(ITER) = 3,02 +- 0,45 s (14,9 %) ; 2,79 +- 0,44 s (15,8 %) sur le sous-ensemble ITER-like. Descente par pas de 0,05 depuis ref (regle 4). Ingenierie : limites du modele DEMO A de Kovari et al., Fus. Eng. Des. 104 (2016) 9-20, tableau 5 : tension de decharge < 20 kV (base 10 kV), contrainte du boitier TF 660 MPa (base 750 MPa, donc plus severe), point chaud < 150 K (egal a la base, pas de config). r_demo_a = les deux ensemble. Departs r_ (depuis ref) et f_ (a froid). A l'analyse : gain ou perte relatifs de R0 et coe_mUSD_kWh_1990, compares aux prix pour 10 % de 089 (fiches/prix_des_verrous.md) ; densite, q95 et les autres limites n'ont pas encore d'ecart publie lu (voir DESK A-06b)._

Configurations : 13 · faisables : 9 · saturée : marge normalisée < 0.001 · proche : < 0.02

| Contrainte | Saturée (nb configs) | Proche (nb configs) | Part saturée |
|---|---|---|---|
| Net electric power lower limit | 9 | 0 | 100% |
| TF coil superconductor critical current density upper limit | 9 | 0 | 100% |
| CS Tresca yield criterion upper limit | 9 | 0 | 100% |
| CS superconductor temperature margin lower limit | 9 | 0 | 100% |
| Electron density upper limit (nₑ<) | 9 | 0 | 100% |
| Burn time lower limit | 9 | 0 | 100% |
| (PₛₑₚBₜ / q₉₅AR₀) upper limit | 9 | 0 | 100% |
| Alpha to energy confinement ratio (τ α/τₑ) lower limit | 9 | 0 | 100% |
| TF coil case stress upper limit | 9 | 0 | 100% |
| TF quench dump voltage upper limit | 9 | 0 | 100% |
| TF quench hotspot current density upper limit | 9 | 0 | 100% |

## Variables bloquées contre leur borne (hypothèses limitantes)

| Variable (borne) | Nb configs |
|---|---|
| hfact (max) | 9 |
| q95 (min) | 9 |
| dx_tf_turn_steel (min) | 9 |
| c_tf_turn (max) | 9 |

## Configurations sans solution faisable

- f_h1_02
- r_h1_02
- r_h1_05
- r_h1_15
