# Verrous — 029_grand_tokamak_rr10

_A-05f (provisoire). Question : les conclusions du grand tokamak (base large_tokamak_IN.DAT, f_p_plasma_core_rad_reduction = 0,6 hérité de l'exemple PROCESS) tiennent-elles avec rr = 1,0, la valeur qui reproduit le bilan de puissance publié d'ITER (campagnes 027-028 : Pfus +3,9 %, Q −0,7 %) ? Continuation 0,6 → 0,8 → 1,0 depuis p400 et ref (règle 4), puis : (1) série puissance 400-1375 MWe (bornes de 022 : R0 5-25 m, plafond 8000 MW) — R0, coût, coût minimal vers 900 MWe (330,3 à rr 0,6), contrainte qui prend le relais ; (2) prix de la limite de divertor PsepBt/qAR 10 → 12 et 14 à 400, 900, 1200, 1350 MWe (022 : −17,8 % de R0 à 1350 MWe et 14) ; (3) série densité de 025 (R0 ≤ 12 m) : mur à 0,8395 n_GW avec f_ped 0,85 et seuil 0,6455 avec f_ped 0,65 (attendus inchangés : contrainte 81, géométrique), prix de f_ped 0,65 (coût +52,1 % à rr 0,6). Comparer chaque point à son homologue rr 0,6 de 021, 022, 025 (contrôles p400 et ref inclus ici)._

Configurations : 51 · faisables : 40 · saturée : marge normalisée < 0.001 · proche : < 0.02

| Contrainte | Saturée (nb configs) | Proche (nb configs) | Part saturée |
|---|---|---|---|
| Electron density upper limit (nₑ<) | 40 | 0 | 100% |
| (PₛₑₚBₜ / q₉₅AR₀) upper limit | 40 | 0 | 100% |
| TF quench dump voltage upper limit | 40 | 0 | 100% |
| TF coil case stress upper limit | 40 | 0 | 100% |
| TF quench hotspot current density upper limit | 40 | 0 | 100% |
| CS Tresca yield criterion upper limit | 40 | 0 | 100% |
| Alpha to energy confinement ratio (τ α/τₑ) lower limit | 40 | 0 | 100% |
| Net electric power lower limit | 40 | 0 | 100% |
| TF coil superconductor critical current density upper limit | 37 | 1 | 92% |
| Burn time lower limit | 35 | 1 | 88% |
| CS superconductor temperature margin lower limit | 25 | 0 | 62% |
| CS coil BOP current density limit | 15 | 2 | 38% |
| Plasma injected power (Pₐᵤₓ) upper limit | 14 | 0 | 35% |
| Pₛₑₚ > Pₗₕ consistency | 6 | 1 | 15% |
| nₑ₀ > nₑ pedestal constraint | 1 | 1 | 2% |
| TF coil superconductor temperature margin lower limit | 0 | 1 | 0% |

## Variables bloquées contre leur borne (hypothèses limitantes)

| Variable (borne) | Nb configs |
|---|---|
| q95 (min) | 40 |
| dx_tf_turn_steel (min) | 40 |
| c_tf_turn (max) | 34 |
| hfact (max) | 22 |
| f_nd_alpha_thermal_electron (max) | 18 |
| f_a_tf_turn_cable_copper (max) | 5 |
| c_tf_turn (min) | 4 |
| dr_cs (min) | 1 |
| t_tf_superconductor_quench (max) | 1 |

## Configurations sans solution faisable

- fp65_064
- r1150
- r1200
- r1200_pd12
- r1200_pd14
- r1250
- r1300
- r1350
- r1350_pd12
- r1350_pd14
- r1375
