# Analyse — 082_betatot_figure7_densite_q95 (A-05i16)

**Question** (`campagne.json`) : l'addition des leviers densité et q95 de `056_figure7_densite_q95` (figure 7,
machine de 400 MWe) avec la limite βN ≤ 3,6 sur le β **total**.

Chiffres : `resultats.csv` de 082, 056 et 072 ; `calculs/a05i16_bascule_beta_total/compare.py` (→ `compare.txt`),
`leviers.py` (→ `leviers.txt`). **Provisoire** (règle 3).

## 1. Contrôles
- 50/52 faisables ; `c7` capex 10552,59 M$ = 056. Points à βN total ≤ 3,6 dans 056 (16) : écart max 0,21 %
  (`b_dn1_10`, 9411,42 → 9391,90 ; βN 3,577, la plus proche de 3,6), les 15 autres ≤ 3,5e-7 (`f7_q2_*`, `w_q2_30_w30`).
- **Contrôle contre 072** : `d_dn2_q2_00` 8642,15 contre 072 `t_dn2_q2_00` 8646,16 (**−0,046 %**) ; `b_dn2_00` 8642,40
  contre `t_dn2_00` 8644,95 (−0,029 %) ; `p7_dn2_00` 8656,98 contre `t_dn2_00` (+0,139 %, chaîne différente) : dans la
  tolérance des chaînes (§ 1 de 081).
- `b_dn1_20` et `b_dn1_30` : timeout (900 s), faisables dans 056 ; `b_dn1_40` (démarré à froid, `ci.log`) faisable.
  Pas une infaisabilité (règle 4) : les voisins `b_dn1_10` et `b_dn1_40` sont faisables ; non retentés, ils ne portent
  aucune conclusion.

## 2. Addition des leviers (capex relatif à `c7`)

| Point | densité | q95 min | 056 (β thermique) | 082 (β total) |
|---|---|---|---|---|
| `p7_dn2_00` | ×2,0 | 3,0 | 8529,45 (−19,17 %) | 8656,98 (−17,96 %) |
| `d_q2_00` | ×1,0 | 2,0 | 9600,77 (−9,02 %) | 9613,35 (−8,90 %) |
| `d_dn2_q2_00` | ×2,0 | 2,0 | 8340,02 (−20,97 %) | 8642,15 (**−18,10 %**) |
| `a_q2_00` | ×2,0 | 2,0 | 8339,34 (−20,97 %) | 8641,97 (−18,11 %) |
| `a_q2_90` | ×2,0 | 2,9 | 8448,38 (−19,94 %) | 8642,15 (−18,10 %) |
| `b_dn1_50` | ×1,5 | 2,3 | 8651,52 (−18,02 %) | 8825,06 (−16,37 %) |

- Tous les points à densité ×2,0 tombent sur **le même point** (8641,97-8642,40 M$, βN 3,6000) quel que soit q95 min
  entre 2,0 et 2,9 (`a_q2_00` à `a_q2_90`, `w_aq*`) : à densité doublée, q95 n'apporte plus rien (072 : +0,014 %).
- Somme des leviers densité + q95 : **−20,97 % → −18,1 %** ; le gain combiné est celui de la densité seule.
- Variantes `w_*` : `w_q2_00_w20` −10,92 % → −10,46 % ; `w_q2_30_w30` (βN 3,40) inchangé.

## Conclusion (provisoire)
La conclusion de 056 (« les leviers ne s'additionnent pas ») est **renforcée** : avec la limite sur le β total, le
levier q95 ne rapporte plus rien une fois la densité doublée, et la combinaison vaut −18,1 % (−20,97 % avant).
Conforme à 072 (−18,06 %) à 0,05 point : pas de PR.
