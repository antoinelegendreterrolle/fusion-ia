# Test local de la campagne 053 (2026-12-20, 5 configurations, `runs/` non versionné)

But : vérifier que la campagne est bien formée (rien de conclusif). PROCESS v3.4.2 (`scripts/setup.sh process`),
`campagne.py --workers 4`, 1 min 56 s au total. 5/5 faisables.

| Config | R0 (m) | B_pk (T) | coe (m$/kWh 1990) | q95 | durée (s) |
|---|---|---|---|---|---|
| `ctl` | 8,162017 | 11,3343 | 525,343 | 3,000 | 13,5 |
| `c72_110` (Tresca CS 825 MPa) | 8,088746 | 11,4793 | 522,866 | 3,000 | 97,2 |
| `c60_110` (marge CS 1,35 K) | 8,162016 | 11,3343 | 525,343 | 3,000 | 13,4 |
| `cs_110` (les deux) | 8,088746 | 11,4793 | 522,866 | 3,000 | 93,2 |
| `q2_9` (q95 ≥ 2,9) | 8,125563 | 11,0208 | 518,632 | 2,900 | 102,3 |

- Contrôle : `ctl` R0 8,162017 m contre 8,162054 m pour `051/tout_130` (−4,6e-4 %, même écart que
  `051/tout_130_p14`) : le départ est bien relu.
- Indices seulement : `c60_110` ne bouge pas (13,4 s, comme le contrôle : pas de pas du solveur ?) alors que
  la marge du CS reste active ; à vérifier dans la campagne (chaîne c60_ jusqu'à 0,75 K).
