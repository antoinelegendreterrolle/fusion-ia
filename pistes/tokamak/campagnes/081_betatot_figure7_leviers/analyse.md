# Analyse — 081_betatot_figure7_leviers (A-05i16)

**Question** (`campagne.json`) : que deviennent les leviers de coût de `048_figure7_leviers` (figure de mérite 7,
capex, machine de 400 MWe, base `large_tokamak_rr10`) quand la limite βN ≤ 4 lᵢ = 3,6 porte sur le β **total** ?

Chiffres : `resultats.csv` de 081 et 048 ; comparaison point par point `calculs/a05i16_bascule_beta_total/compare.py`
(→ `compare.txt`), leviers `leviers.py` (→ `leviers.txt`). **Provisoire** (règle 3 : ARC pas encore reproduit).

## 1. Contrôles et bruit
- 53/54 faisables (048 : 51/54). `ref` et `c7` égaux à 048 à ≤ 1e-10 (c7 capex 10552,59 M$ dans les deux).
- Points à βN total ≤ 3,6 dans 048 (48 points) : écart max R0/capex **0,125 %** (`f7_h108` capex 11320,96 → 11306,79,
  −0,125 %) ; 7 points dépassent 0,04 % (`f7_dn1_10` +0,081 %, `f7_dn1_15` +0,054 %, `f7_dn1_20` −0,082 %, `f7_dn1_35`
  +0,073 %, `f7_h094` R0 +0,040 %, `f7_h096` −0,071 %, `f7_h108`). Signes mélangés, βN ≤ 3,41 (contrainte inactive) :
  bruit des chaînes de continuation en figure 7, plus grand que les 0,05 % retenus en A-05i14 (CIMETIÈRE).
- Statuts changés : `f7_dn2_00`, `f7_q2_10`, `f7_q2_20` étaient en timeout (900 s) dans 048, faisables ici.
  `f7_q2_20` (capex 12250,02, R0 8,54749 m) est un optimum local mauvais : +26,8 % sur `f7_q2_15` (9664,24) et
  +25,2 % sur `f7_q2_45` (9787,92) ; à ne pas lire comme un effet de q95.

## 2. Leviers (capex relatif à `c7`, même campagne)

| Levier | Point | 048 (β thermique) | 081 (β total) | βN total 081 |
|---|---|---|---|---|
| densité ×2,0 | `p7_dn2_00` | 8526,31 (−19,20 %) | 8656,98 (**−17,96 %**) | 3,6000 |
| densité ×2,0 | `f7_dn2_00` | timeout | 8642,40 (−18,10 %) | 3,6000 |
| densité ×1,9 | `f7_dn1_90` | 8579,45 (−18,70 %) | 8656,91 (−17,96 %) | 3,6000 |
| q95 2,0 | `f7_q2_00` | 9600,45 (−9,02 %) | 9606,07 (**−8,97 %**) | 3,6000 |
| q95 2,05 | `f7_q2_05` | 9651,91 (−8,54 %) | 9606,12 (−8,97 %) | 3,6000 |
| q95 2,15 | `f7_q2_15` | 9661,12 (−8,45 %) | 9664,24 (−8,42 %) | 3,5633 |

- Densité ×2 : **−19,20 % → −17,96 / −18,10 %** (deux chemins, écart 0,14 point = bruit) ; égal à 072 `t_dn2_00`
  (−18,08 %). À partir de ×1,8 (`f7_dn1_80` βN 3,6000) la limite de β sature : ×1,9 et ×2,0 donnent le même coût.
- q95 2,0 : **−9,02 % → −8,97 %** ; quasi inchangé, la limite ne coupe que 2,05-2,00 (βN 3,68-3,74 dans 048).
- `hfact` (0,86-1,18) : βN ≤ 3,04, inchangé au bruit près (§ 1) ; H 1,00 et H 0,86 de 048 tiennent.

## Conclusion (provisoire)
Avec la limite sur le β total, le levier densité ×2 de la figure 7 vaut **−18,0 %** de capex (−19,20 % avant) et le
levier q95 2,0 **−9,0 %** (inchangé). Les classements de 048 ne changent pas. Résultat conforme à 072 : pas de PR.
