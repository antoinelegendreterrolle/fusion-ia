# Verrous — 072_beta_total_figure7

_A-05i15. La limite de beta de Wesson (betaN <= 4 li = 3,6) porte-t-elle sur le beta thermique ou total ? Les bases appliquent i_beta_component = 1 (thermique) ; la documentation de PROCESS v3.4.2 (documentation/source/physics-models/plasma_beta/plasma_beta.md, tableau i_beta_component) donne 0 = beta total, alphas rapides et faisceaux compris, comme valeur par defaut, et la limite 4 li est enoncee sur des betaN mesures (Sips, arXiv:physics/0410263, p. 19-20). Question : sur la machine de 400 MWe en figure 7 (capex), que coute la limite appliquee au beta total aux points densite x2 (p7_dn2_00) et densite x2 + q95 2,0 (d_dn2_q2_00) de la campagne 059, comparee a l'interpolation +4,5 % de capex (calculs/s03_relecture/relecture.txt) ? Controles ref, c7, p7_dn2_00, d_dn2_q2_00 = 059 au bit pres ; t_c7 (betaN total 2,80 < 3,6) doit rester inchange. Continuation (regle 4) : s_bn3_80 puis s_bn3_60 (i_beta_norm_max 0, valeur saisie, beta total) ; s_bn3_60 doit egaler t_dn2_q2_00._

Configurations : 9 · faisables : 9 · saturée : marge normalisée < 0.001 · proche : < 0.02

| Contrainte | Saturée (nb configs) | Proche (nb configs) | Part saturée |
|---|---|---|---|
| Burn time lower limit | 9 | 0 | 100% |
| TF quench dump voltage upper limit | 9 | 0 | 100% |
| TF coil superconductor critical current density upper limit | 9 | 0 | 100% |
| CS superconductor temperature margin lower limit | 9 | 0 | 100% |
| Electron density upper limit (nₑ<) | 9 | 0 | 100% |
| TF quench hotspot current density upper limit | 9 | 0 | 100% |
| Net electric power lower limit | 9 | 0 | 100% |
| Alpha to energy confinement ratio (τ α/τₑ) lower limit | 9 | 0 | 100% |
| CS Tresca yield criterion upper limit | 9 | 0 | 100% |
| TF coil case stress upper limit | 9 | 0 | 100% |
| (PₛₑₚBₜ / q₉₅AR₀) upper limit | 9 | 0 | 100% |
| ⟨β⟩ upper limit | 5 | 0 | 56% |

## Variables bloquées contre leur borne (hypothèses limitantes)

| Variable (borne) | Nb configs |
|---|---|
| hfact (max) | 9 |
| dx_tf_turn_steel (min) | 9 |
| q95 (min) | 4 |
| c_tf_turn (max) | 3 |
