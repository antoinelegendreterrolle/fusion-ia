# Test local de la campagne 055 (2026-12-21, 4 configurations, `runs/` non versionné)

But : vérifier que la campagne est bien formée et que `i_alphaj = 1` est bien lu dans la nouvelle base
`references/arc_wes_IN.DAT` (rien de conclusif). PROCESS v3.4.2 (`scripts/setup.sh process`),
`campagne.py --workers 4`, 46 s au total. 4/4 faisables.

| Config | Pfus (MW) | Q | Pinj (MW) | fBS | alphaj | ⟨Te⟩ (keV) | βN | Ip (MA) |
|---|---|---|---|---|---|---|---|---|
| `pub_q7_2` (q95 7,2 de la base) | 223,0620 | 6,4448 | 34,6109 | 0,5740 | 4,9219 | 8,6766 | 2,2954 | 6,0433 |
| `q95_5_6` (H98 1,8) | 445,0271 | 9,2980 | 47,8629 | 0,5415 | 3,6059 | 12,9070 | 2,7999 | 7,7700 |
| `a_h2_00` | 520,2751 | 12,6641 | 41,0828 | 0,6066 | 3,6059 | 14,4585 | 3,1865 | 7,7700 |
| `k_h2_00` (κ = κ95) | 558,3598 | 16,1919 | 34,4840 | 0,6710 | 4,4654 | 14,1761 | 3,1106 | 7,7949 |

- Contrôles : `q95_5_6` et `a_h2_00` redonnent `052/wes_h1_80` et `052/wes_h2_00` à l'identique sur toutes les
  colonnes ci-dessus (`campagnes/052_arc_bootstrap_cale/resultats.csv`) : la nouvelle base équivaut bien à
  `arc_IN.DAT` + `i_alphaj = 1`.
- Indice seulement : l'alphaj de Wesson dépend de la lecture de la géométrie (4,47 pour κ = κ95 contre 3,61).
