# Verrous — 037_relecture_rr10_verrous

_A-05i (provisoire). Question : les conclusions de A-05 obtenues avec l'ancienne base (rr = f_p_plasma_core_rad_reduction 0,6) et non refaites en 029-034 tiennent-elles avec la nouvelle base references/large_tokamak_rr10_IN.DAT (rr 1,0) ? Contrôles : ref (à froid, attendu 035 : R0 8,34772 m, coût 535,52, Pinj 75 MW) ; ref_rr06 (à froid, rr 0,6, attendu = ref de 005-009 : 7,92606 m, 565,11, Pinj 200 MW) ; ref_h (continuation rr 0,6 → 0,8 → 1,0, attendu 029 ref_rr10 : 8,30607 m, 603,61, Pinj 200 MW). Les chaînes h_* partent de ref_h (même branche que les campagnes historiques), les chaînes l_* de ref (branche à faible Pinj). Séries : champ TF max 10-20 T (005), borne de hfact 1,25-1,5 (007) et 1,18-0,60 (009), q95 min 2,75-2,0 et limite de densité ×1,1-×2,0 (014), puissance 500-1000 MWe depuis ref (R0 5-25 m, plafond de fusion 8000 MW ; contrôle 029 r1000) et q95 2,5 à 1000 MWe depuis p975 (015). À l'analyse : mêmes contraintes actives et même classement ? écarts de R0 et de coût rr 1,0 vs rr 0,6 à branche égale ; plateau de B_pk (12,2 T en 005), plancher de hfact (0,6 faisable en 009), prix de q95 2,5 à 1000 MWe (015 : R0 −9,7 %, coût −11,9 %)._

Configurations : 75 · faisables : 74 · saturée : marge normalisée < 0.001 · proche : < 0.02

| Contrainte | Saturée (nb configs) | Proche (nb configs) | Part saturée |
|---|---|---|---|
| Electron density upper limit (nₑ<) | 74 | 0 | 100% |
| TF quench hotspot current density upper limit | 74 | 0 | 100% |
| TF quench dump voltage upper limit | 74 | 0 | 100% |
| (PₛₑₚBₜ / q₉₅AR₀) upper limit | 74 | 0 | 100% |
| TF coil case stress upper limit | 74 | 0 | 100% |
| Alpha to energy confinement ratio (τ α/τₑ) lower limit | 74 | 0 | 100% |
| Net electric power lower limit | 74 | 0 | 100% |
| CS Tresca yield criterion upper limit | 74 | 0 | 100% |
| TF coil superconductor critical current density upper limit | 73 | 1 | 99% |
| Burn time lower limit | 70 | 1 | 95% |
| CS superconductor temperature margin lower limit | 59 | 0 | 80% |
| Plasma injected power (Pₐᵤₓ) upper limit | 42 | 1 | 57% |
| CS coil BOP current density limit | 13 | 3 | 18% |
| TF peak toroidal field upper limit | 5 | 0 | 7% |
| Pₛₑₚ > Pₗₕ consistency | 4 | 1 | 5% |

## Variables bloquées contre leur borne (hypothèses limitantes)

| Variable (borne) | Nb configs |
|---|---|
| q95 (min) | 72 |
| dx_tf_turn_steel (min) | 71 |
| hfact (max) | 66 |
| c_tf_turn (max) | 65 |
| f_nd_alpha_thermal_electron (max) | 9 |
| c_tf_turn (min) | 5 |
| dr_tf_wp_with_insulation (min) | 5 |
| f_a_tf_turn_cable_copper (max) | 3 |
| dr_tf_nose_case (min) | 2 |

## Configurations sans solution faisable

- h_c060
