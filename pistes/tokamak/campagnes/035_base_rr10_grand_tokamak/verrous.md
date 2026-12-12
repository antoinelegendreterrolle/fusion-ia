# Verrous — 035_base_rr10_grand_tokamak

_A-05h (provisoire). Question : la nouvelle base references/large_tokamak_rr10_IN.DAT (copie de large_tokamak_IN.DAT, seule f_p_plasma_core_rad_reduction passe de 0,6 à 1,0) redonne-t-elle les points rr 1,0 obtenus par continuation en 029 ? Contrôles attendus (029) : ref_rr10 R0 8,30607 m / coût 603,607 ; p400_rr10 8,30607 / 603,607 ; r700 9,42053 / 403,571 ; r900 10,90774 / 420,668. Ici ref et p400 démarrent à froid de la nouvelle base, c500 à c900 par continuation depuis p400, froid700 et froid900 à froid (indépendance au chemin). À l'analyse : écarts relatifs de R0 et coût (accord attendu ≤ 0,1 % si l'optimum est unique) ; un démarrage à froid qui échoue ou trouve un autre optimum n'invalide pas la base (règle 4) mais doit être noté._

Configurations : 9 · faisables : 7 · saturée : marge normalisée < 0.001 · proche : < 0.02

| Contrainte | Saturée (nb configs) | Proche (nb configs) | Part saturée |
|---|---|---|---|
| TF coil case stress upper limit | 7 | 0 | 100% |
| TF quench hotspot current density upper limit | 7 | 0 | 100% |
| TF quench dump voltage upper limit | 7 | 0 | 100% |
| Net electric power lower limit | 7 | 0 | 100% |
| (PₛₑₚBₜ / q₉₅AR₀) upper limit | 7 | 0 | 100% |
| Burn time lower limit | 7 | 0 | 100% |
| CS Tresca yield criterion upper limit | 7 | 0 | 100% |
| Electron density upper limit (nₑ<) | 7 | 0 | 100% |
| Alpha to energy confinement ratio (τ α/τₑ) lower limit | 7 | 0 | 100% |
| TF coil superconductor critical current density upper limit | 7 | 0 | 100% |
| CS superconductor temperature margin lower limit | 5 | 0 | 71% |
| CS coil BOP current density limit | 2 | 1 | 29% |
| Pₛₑₚ > Pₗₕ consistency | 0 | 1 | 0% |

## Variables bloquées contre leur borne (hypothèses limitantes)

| Variable (borne) | Nb configs |
|---|---|
| q95 (min) | 7 |
| dx_tf_turn_steel (min) | 7 |
| c_tf_turn (max) | 7 |
| hfact (max) | 4 |
| f_nd_alpha_thermal_electron (max) | 3 |

## Configurations sans solution faisable

- froid700
- froid900
