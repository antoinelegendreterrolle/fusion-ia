# Verrous — 064_ctl_beta_large_tokamak

_A-05i14, controle de base. La base references/large_tokamak_IN.DAT ecrit maintenant explicitement i_beta_norm_max = 1 (limite de Wesson, betaN thermique <= 4 li = 3,6 ; Sips, arXiv:physics/0410263, p. 19-20), qui etait la valeur par defaut de PROCESS v3.4.2 (campagnes/058_figure7_levier_betaN/analyse.md, section 3). Question : ce changement d'ecriture laisse-t-il les resultats inchanges ? Les configurations p400, p400_rr08 sont copiees a l'identique de la campagne 034_grand_tokamak_rr10_plafonds_paralleles ; R0, Pfus, Q et cout doivent etre identiques au bit pres. Sinon : CIMETIERE et retour a S-03._

Configurations : 2 · faisables : 2 · saturée : marge normalisée < 0.001 · proche : < 0.02

| Contrainte | Saturée (nb configs) | Proche (nb configs) | Part saturée |
|---|---|---|---|
| TF coil superconductor critical current density upper limit | 2 | 0 | 100% |
| TF coil case stress upper limit | 2 | 0 | 100% |
| Burn time lower limit | 2 | 0 | 100% |
| CS superconductor temperature margin lower limit | 2 | 0 | 100% |
| (PₛₑₚBₜ / q₉₅AR₀) upper limit | 2 | 0 | 100% |
| Electron density upper limit (nₑ<) | 2 | 0 | 100% |
| CS Tresca yield criterion upper limit | 2 | 0 | 100% |
| Alpha to energy confinement ratio (τ α/τₑ) lower limit | 2 | 0 | 100% |
| Net electric power lower limit | 2 | 0 | 100% |
| TF quench dump voltage upper limit | 2 | 0 | 100% |
| Plasma injected power (Pₐᵤₓ) upper limit | 2 | 0 | 100% |
| TF quench hotspot current density upper limit | 2 | 0 | 100% |

## Variables bloquées contre leur borne (hypothèses limitantes)

| Variable (borne) | Nb configs |
|---|---|
| hfact (max) | 2 |
| q95 (min) | 2 |
| dx_tf_turn_steel (min) | 2 |
| c_tf_turn (max) | 2 |
