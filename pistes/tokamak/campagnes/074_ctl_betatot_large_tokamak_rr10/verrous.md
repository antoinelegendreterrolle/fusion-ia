# Verrous — 074_ctl_betatot_large_tokamak_rr10

_A-05i16, controle de base. La base references/large_tokamak_rr10_IN.DAT ecrit maintenant i_beta_component = 0 (limite de Wesson betaN <= 4 li = 3,6 appliquee au beta TOTAL, alphas rapides compris, defaut de PROCESS v3.4.2 ; convention de A-05i15, calculs/a05i15_beta_total/README.md). Question : ce changement laisse-t-il inchanges les points dont le betaN total est sous 3,6 ? Les configurations ref, ref_rr06 sont copiees a l'identique de la campagne 065_ctl_beta_large_tokamak_rr10 (betaN total ref 2.805, ref_rr06 3.326). Critere (A-05i14) : R0, Pfus, Q et capex identiques au bit pres a un calcul anterieur de la meme configuration, ou a moins de 1e-12 en relatif. Sinon : CIMETIERE et retour a A-05i15._

Configurations : 2 · faisables : 2 · saturée : marge normalisée < 0.001 · proche : < 0.02

| Contrainte | Saturée (nb configs) | Proche (nb configs) | Part saturée |
|---|---|---|---|
| CS Tresca yield criterion upper limit | 2 | 0 | 100% |
| TF coil case stress upper limit | 2 | 0 | 100% |
| TF quench dump voltage upper limit | 2 | 0 | 100% |
| CS superconductor temperature margin lower limit | 2 | 0 | 100% |
| TF quench hotspot current density upper limit | 2 | 0 | 100% |
| TF coil superconductor critical current density upper limit | 2 | 0 | 100% |
| Alpha to energy confinement ratio (τ α/τₑ) lower limit | 2 | 0 | 100% |
| (PₛₑₚBₜ / q₉₅AR₀) upper limit | 2 | 0 | 100% |
| Electron density upper limit (nₑ<) | 2 | 0 | 100% |
| Burn time lower limit | 2 | 0 | 100% |
| Net electric power lower limit | 2 | 0 | 100% |
| Plasma injected power (Pₐᵤₓ) upper limit | 1 | 0 | 50% |

## Variables bloquées contre leur borne (hypothèses limitantes)

| Variable (borne) | Nb configs |
|---|---|
| hfact (max) | 2 |
| q95 (min) | 2 |
| dx_tf_turn_steel (min) | 2 |
| c_tf_turn (max) | 2 |
