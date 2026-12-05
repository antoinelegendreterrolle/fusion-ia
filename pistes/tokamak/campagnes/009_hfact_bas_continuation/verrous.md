# Verrous — 009_hfact_bas_continuation

_A-05b3 (Nb3Sn, R0 libre). La campagne 008 a échoué à 14 configurations sur 17 en 2,6-5,2 s (code_1) : test local du 2026-12-05 = ValueError de pyvmcon « x is initially in an infeasible region because at least one x is greater than an upper bound » : la valeur de départ de hfact (solution du pas précédent, ou 1,1 de la base) dépassait la nouvelle borne boundu(10). Ce n'était donc pas une infaisabilité. Ici, `hfact` de départ est placé 0,01 (ou 0,02 sous 1,0) sous la nouvelle borne. Question : jusqu'où le grand tokamak reste-t-il faisable quand on baisse la borne de hfact de 1,2 à 0,6 (R0 libre), quelle contrainte casse en premier, et un démarrage à froid donne-t-il le même optimum que la continuation ? Test local d'une config à froid (borne 1,0, départ 0,95) : faisable, R0 = 8,79 m, Pfus = 1641 MW, Q = 21,5, un autre optimum local que la tendance de 007. Réponse provisoire (chaîne non validée sur le grand tokamak, A-03)._

Configurations : 24 · faisables : 24 · saturée : marge normalisée < 0.001 · proche : < 0.02

| Contrainte | Saturée (nb configs) | Proche (nb configs) | Part saturée |
|---|---|---|---|
| TF quench dump voltage upper limit | 24 | 0 | 100% |
| TF coil case stress upper limit | 24 | 0 | 100% |
| TF quench hotspot current density upper limit | 24 | 0 | 100% |
| TF coil superconductor critical current density upper limit | 24 | 0 | 100% |
| Electron density upper limit (nₑ<) | 24 | 0 | 100% |
| Burn time lower limit | 24 | 0 | 100% |
| CS Tresca yield criterion upper limit | 24 | 0 | 100% |
| (PₛₑₚBₜ / q₉₅AR₀) upper limit | 24 | 0 | 100% |
| Net electric power lower limit | 24 | 0 | 100% |
| Plasma injected power (Pₐᵤₓ) upper limit | 20 | 0 | 83% |
| Alpha to energy confinement ratio (τ α/τₑ) lower limit | 18 | 1 | 75% |
| CS superconductor temperature margin lower limit | 14 | 2 | 58% |
| CS coil BOP current density limit | 10 | 1 | 42% |

## Variables bloquées contre leur borne (hypothèses limitantes)

| Variable (borne) | Nb configs |
|---|---|
| hfact (max) | 24 |
| q95 (min) | 24 |
| dx_tf_turn_steel (min) | 24 |
| c_tf_turn (max) | 24 |
| f_nd_alpha_thermal_electron (min) | 7 |
