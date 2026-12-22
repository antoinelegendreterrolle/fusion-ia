# Test local de la campagne 058 (2026-12-22, 3 configurations, `runs/` non versionné)

But : vérifier que la campagne est bien formée et que `beta_norm_max` est bien lu (rien de conclusif). PROCESS v3.4.2
(`scripts/setup.sh process`), `campagne.py --workers 3`, 2 min 41 s au total (chaîne `ref` → `c7` → `k_c7_bn4_0`). 3/3 faisables.

| Config | capex (M$ 1990) | R0 (m) | βN |
|---|---|---|---|
| `ref` | 10566,3693 | 8,347724 | 2,8048 |
| `c7` | 10552,5852 | 8,343870 | 2,8046 |
| `k_c7_bn4_0` (densité ×1, `beta_norm_max` 4,0) | 10552,2916 | 8,343782 | 2,8046 |

- Contrôles : `ref` et `c7` redonnent `056/ref` et `056/c7` (`campagnes/056_figure7_densite_q95/resultats.csv` :
  capex 10566,3693 et 10552,5852, R0 8,347724 et 8,343870 m) à moins de 1e-9 près.
- Indice seulement : à densité ×1, relâcher βN à 4,0 ne change presque rien (capex −0,003 %), comme attendu
  (β non saturée dans `056/c7`).
