# Test local de la campagne 059 (2026-12-22, 3 configurations, `runs/` non versionné)

But : vérifier que `i_beta_norm_max` 0 rend la saisie de `beta_norm_max` effective (diagnostic de 058) ;
rien de conclusif sur le capex. PROCESS v3.4.2 (`scripts/setup.sh process`), `campagne.py --workers 2`,
2 min 41 s. Configurations de test (pas celles de la campagne) : `ref`, puis depuis `ref` la même chose avec
`i_beta_norm_max` 0 et `beta_norm_max` 3,6 (`t_ref_bn3_60`) ou 3,0 (`t_ref_bn3_00`). 3/3 faisables.

Valeurs lues dans les MFILE (`runs/<nom>/<nom>_MFILE.DAT`) :

| Grandeur (MFILE) | `ref` | `t_ref_bn3_60` | `t_ref_bn3_00` |
|---|---|---|---|
| `i_beta_norm_max` | 1 | 0 | 0 |
| `beta_norm_max` | 3,6 (OP, calculé) | 3,6 (saisi) | 3,0 (saisi) |
| `beta_norm_max_wesson` | 3,6 | 3,6 | 3,6 |
| `ind_plasma_internal_norm` (lᵢ) | 0,9 | 0,9 | 0,9 |
| `beta_vol_avg_max` | 0,050838 | 0,050838 | 0,042365 |
| `beta_norm_thermal` | 2,4218 | 2,4218 | 2,4218 |
| `beta_norm_total` | 2,8048 | 2,8047 | 2,8047 |
| capex (M$ 1990) | 10566,37 | 10553,03 | 10553,03 |

- `beta_vol_avg_max` 3,0 / 3,6 : rapport 0,83333 : la saisie est bien appliquée avec `i_beta_norm_max` 0.
- Au point `ref` la limite n'est pas saturée (βN thermique 2,42) : capex identique pour 3,6 et 3,0 ;
  l'écart de `t_ref_*` à `ref` (−0,13 %) est la reconvergence depuis `ref` (même ordre que `c7`).
