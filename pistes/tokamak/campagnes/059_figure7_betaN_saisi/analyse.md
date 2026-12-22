# Analyse — campagne 059 : limite de β réellement saisie (A-05i12)

Date : 2026-12-22. Chaîne : PROCESS v3.4.2, base `references/large_tokamak_rr10_IN.DAT`, figure de mérite 7 (capex).
Conclusions **provisoires** (règle 3). Chiffres : `resultats.csv` et `resultats.jsonl`, relus par `verif_059.py`
(sortie `verif_059.txt`). Capex en M$ 1990.

## Question
058 a montré que `beta_norm_max` saisi était écrasé (`i_beta_norm_max` 1 : Wesson, 4 × lᵢ = 3,6). Ici
`i_beta_norm_max` 0 : à densité ×2 et q95 borné à 2,0, que rapporte une limite de β plus haute (3,6 → 5,0), quel verrou
prend le relais, et que coûterait la limite 3,0 que la base croyait appliquer ?

## 1. Contrôles
- `ref`, `c7`, `p7_dn2_00`, `d_dn2_q2_00` = 056 à 0,0000 %.
- `u_bn3_60` (saisie 3,6) = `d_dn2_q2_00` à −0,0080 % (capex 8339,35 contre 8340,02) : le diagnostic de 058 est confirmé.
- `k_c7_bn5_00` et `l_c7_bn3_00` (densité ×1) = `c7` à −0,0028 % : à densité ×1, la limite de β n'est pas active
  (marge 0,52 à 5,0, 0,19 à 3,0, βN total 2,805).

## 2. Relâcher la limite de β à densité ×2 et q95 ≥ 2,0
| Point | βN max saisi | capex | vs 3,6 (`u_bn3_60`) | q95 effectif | βN total | marge ⟨β⟩ | B0 (T) | R0 (m) |
|---|---|---|---|---|---|---|---|---|
| `u_bn3_60` | 3,6 | 8339,35 | — | 2,7395 | 3,939 | 1,4e-11 | 3,919 | 7,2485 |
| `b_bn3_80` | 3,8 | 8249,91 | −1,07 % | 2,5166 | 4,150 | 1,7e-9 | 3,650 | 7,2366 |
| `pb_bn4_00` | 4,0 | 8244,28 | −1,14 % | 2,3700 | 4,310 | 1,3e-2 | 3,461 | 7,2526 |
| `pb_bn5_00` | 5,0 | 8245,89 | −1,12 % | 2,3703 | 4,310 | 2,1e-1 | 3,461 | 7,2532 |

- **Gain faible** : −1,07 % de capex à 3,8, −1,14 % au mieux ; au-delà, rien (`pb_bn5_00` = `pb_bn4_00` à +0,02 %).
- **La limite de β cesse d'être active vers βN total 4,31** (marge 1,3e-2 à 4,0 ; 0,21 à 5,0). q95 descend à 2,37 mais
  n'atteint pas sa borne 2,0 : un autre verrou l'arrête.
- **Verrou suivant** : aucune contrainte nouvelle ne sature. À `pb_bn4_00`, les contraintes saturées sont les huit
  communes à tous les points (`verif_059.txt`, partie 3 : P_sep B/q95AR, τα/τE, durée de combustion, Tresca et marge
  en température du CS, Pnet, densité de courant critique et point chaud de la TF) plus la densité ; la contrainte de
  boîtier TF et la tension de décharge se **libèrent** (marges 0,17 et 0,32). Ce qui bloque désormais, ce sont des
  **bornes d'hypothèse** de la bobine TF : `dr_tf_nose_case`, `dr_tf_wp_with_insulation` et `c_tf_turn` à leur
  minimum, `dx_tf_turn_steel` aussi (colonne `bornes_atteintes`). B0 baisse de 3,919 à 3,461 T et R0 ne bouge presque
  pas (7,2485 → 7,2526 m) : l'optimiseur réduit la bobine plutôt que la machine.
- Rendement de la machine inchangé : Pfus 1575,6 → 1569,0 MW, Q 20,87 → 20,78.

## 3. Continuation (règle 4)
- La chaîne `b_` échoue à partir de 4,0 : `b_bn4_00` à `b_bn5_00` en `timeout` (900 s), chacune partant de la précédente.
- Ce n'est pas une impossibilité : les départs parallèles depuis `d_dn2_q2_00` convergent (`pb_bn4_00` 825,6 s,
  `pb_bn5_00` 897,9 s). Les deux sont proches du plafond de 900 s : la marge de temps est faible pour ces points.

## 4. Coût de la limite 3,0 que la base affichait
- Densité ×2 : `l_dn2_bn3_00` 9006,29 (+8,00 % sur `u_bn3_60`), `l_dn2_q2_bn3_00` 9008,95 (+8,03 %). Avec 3,0, la
  densité n'est plus saturée (marge 0,090) et q95 remonte à 3,45 : **le levier densité ×2 (avec q95 2,0) perd ≈ 30 % de son gain**
  (capex −14,63 % sur `c7` pour `l_dn2_q2_bn3_00` au lieu de −20,97 % pour `u_bn3_60`).
- Densité ×1 : aucun effet (`l_c7_bn3_00` = `c7` à −0,0028 %).
- Donc : les campagnes antérieures n'ont jamais payé ces 8 % ; une base qui appliquerait réellement 3,0 donnerait des
  leviers « densité » plus faibles (lien avec l'audit A-05i13).

## 5. À mettre en regard (littérature, [à vérifier])
- Limite sans paroi souvent citée : βN ≈ 2,8-3,5 (Troyon g ≈ 2,8 ; 4 lᵢ de Wesson donne 3,6 avec lᵢ 0,9) **[à vérifier]**.
  Les points à βN total 4,15-4,31 dépassent ces ordres de grandeur : ils supposent une stabilisation par paroi active
  ou par rotation, non modélisée en 0D.

## 6. Conclusion (provisoire)
- À densité ×2, **la limite de β n'est pas un gros verrou de coût sur cette base** : la relâcher au-delà de 3,6 ne
  rapporte que 1,1 %, avant que la bobine TF n'arrive à ses dimensions minimales imposées. En revanche, la durcir à 3,0
  coûte 8 %.
- Le levier suivant n'est pas physique mais d'hypothèse (dimensions minimales de la TF) ; les verrous physiques
  saturés partout restent P_sep B/q95AR (divertor) et τα/τE.
