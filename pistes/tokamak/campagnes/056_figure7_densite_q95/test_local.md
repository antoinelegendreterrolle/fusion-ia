# Test local de forme — campagne 056 (A-05i10)

2026-12-21, PROCESS v3.4.2 (`.venv-process`), 2 cœurs, 4 configurations sur 52 (copie de
`campagne.json` réduite à `ref`, `c7`, `w_c7_w20`, `d_c7_dn2_q2_30`). Test de forme seulement :
**aucune conclusion** ; les résultats de référence seront ceux de GitHub Actions.

| nom | départ | faisable | durée (s) | R0 (m) | capex | B0 (T) |
|---|---|---|---|---|---|---|
| `ref` | — | oui | 101,7 | 8,347724027103258 | 10566,3692576289 | 4,8123 |
| `c7` | `ref` | oui | 36,4 | 8,343870498706094 | 10552,585205723151 | 4,8135 |
| `w_c7_w20` | `c7` | oui | 18,9 | 8,343781614991423 | 10552,291598803899 | 4,8135 |
| `d_c7_dn2_q2_30` | `c7` | oui | 80,8 | 7,251666571151577 | 8353,183778184753 | 3,9186 |

- `ref` et `c7` redonnent 048 au bit près (`048_figure7_leviers/resultats.csv` : R0 8,347724027103258 et
  8,343870498706094 m ; capex 10552,58520572315 pour `c7`).
- `boundl(140)` (0,20 m) est accepté ; sur `c7` (bobinage TF non borné) l'effet est de −0,0011 % de R0,
  comme attendu pour le contrôle.
- `d_c7_dn2_q2_30` converge ; `bornes_atteintes` ne contient plus `q95 (min)` (contre `c7` : présent),
  ce que l'analyse devra lire sur les points de GitHub Actions.
