# Verrous — 089_prix_des_verrous

_A-06 (provisoire). Question : quel est le prix de chaque verrou de la reference ? Base large_tokamak_rr10_IN.DAT (beta total, A-05i16), R0 libre 5-12 m, figure de merite R0. Pour chacune des 11 contraintes saturees de `ref`/`ref_h` (084 : c31 boitier TF 750 MPa, c33 courant critique TF 0,7, c34 tension de decharge 10 kV, c35 point chaud 150 K, c60 marge CS 1,5 K, c62 tau_alpha/tau_E 5, c72 Tresca CS 750 MPa, c68 PsepBt/qAR 10, c05 densite x1,0 Greenwald, c13 palier 7200 s, c30 chauffage 200 MW actif sur ref_h seulement), de l'objectif c16 (400 -> 360 MWe, echelle, pas un verrou) et des 4 bornes atteintes (hfact max 1,2, q95 min 3,0, acier de spire min 8 mm, courant de spire max 90 kA) : relacher la limite de 10 % dans le sens favorable, une config par limite, depuis trois departs (f_ = a froid ; r_ = depuis `ref`, branche a faible chauffage, R0 8,34772 m, cout 535,52 ; h_ = depuis `ref_h`, branche Pinj 200 MW, R0 8,30607 m, cout 603,61), plus `*_tout` (les 15 relachements ensemble, sans c16). Controles ref, ref_rr06, ref_rr08, ref_h copies a l'identique de 084 (attendu au bit pres). A l'analyse : gain relatif de R0 et de coe_mUSD_kWh_1990 par limite et par depart, contrainte qui prend le relais, tableau trie -> fiches/prix_des_verrous.md, confronte a docs/VERROUS.md. Un relachement qui ne converge pas n'est pas une infaisabilite (regle 4) : depart alternatif ou pas plus petit._

Configurations : 55 · faisables : 55 · saturée : marge normalisée < 0.001 · proche : < 0.02

| Contrainte | Saturée (nb configs) | Proche (nb configs) | Part saturée |
|---|---|---|---|
| Net electric power lower limit | 55 | 0 | 100% |
| TF quench dump voltage upper limit | 55 | 0 | 100% |
| CS superconductor temperature margin lower limit | 55 | 0 | 100% |
| TF quench hotspot current density upper limit | 55 | 0 | 100% |
| (PₛₑₚBₜ / q₉₅AR₀) upper limit | 55 | 0 | 100% |
| TF coil case stress upper limit | 55 | 0 | 100% |
| Burn time lower limit | 55 | 0 | 100% |
| CS Tresca yield criterion upper limit | 55 | 0 | 100% |
| Electron density upper limit (nₑ<) | 55 | 0 | 100% |
| Alpha to energy confinement ratio (τ α/τₑ) lower limit | 55 | 0 | 100% |
| TF coil superconductor critical current density upper limit | 49 | 1 | 89% |
| Plasma injected power (Pₐᵤₓ) upper limit | 21 | 0 | 38% |
| TF coil superconductor temperature margin lower limit | 6 | 0 | 11% |
| ⟨β⟩ upper limit | 3 | 0 | 5% |

## Variables bloquées contre leur borne (hypothèses limitantes)

| Variable (borne) | Nb configs |
|---|---|
| hfact (max) | 55 |
| c_tf_turn (max) | 55 |
| dx_tf_turn_steel (min) | 54 |
| q95 (min) | 52 |
| dr_tf_wp_with_insulation (min) | 1 |
