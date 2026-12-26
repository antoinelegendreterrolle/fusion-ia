# Analyse — 072_beta_total_figure7 (A-05i15)

**Question** (`campagne.json`) : sur la machine de 400 MWe en figure de mérite 7 (capex), que coûte la limite
de Wesson (βN ≤ 4 lᵢ = 3,6) appliquée au β **total** (`i_beta_component = 0`, α rapides compris, défaut de
PROCESS v3.4.2) au lieu du β thermique des bases, aux points densité ×2 et densité ×2 + q95 2,0 de 059 ?
Valeur à remplacer : +4,5 % de capex (interpolation de `calculs/s03_relecture/relecture.txt`).

Tous les chiffres viennent de `resultats.csv` ; calculs dans `verif_072.py` → `verif_072.txt`.

## 1. Contrôles

9/9 configurations faisables. Les contrôles ne sont pas identiques au bit près à 059 : `ref` et `c7` à
moins de 1e-6 % de capex (10566,3693 et 10552,5852 M$ dans les deux campagnes) ; `d_dn2_q2_00` 8339,93 contre
8340,02 (−0,0011 %) ; `p7_dn2_00` 8526,31 contre 8529,45 (−0,037 %, R0 7,3158 contre 7,3171 m). C'est le bruit
de calcul de la base (deux valeurs alternées de `ref` : `calculs/a05i14_controle_beta/compare_historique.txt`)
propagé le long des chaînes de continuation ; 8526,31 M$ (R0 7,315821907611571 m) est d'ailleurs la valeur de `p7_dn2_00` dans 048
(`048_*/resultats.csv`). Les comparaisons ci-dessous sont faites **dans la même campagne**, depuis le même point de
départ, ce qui élimine ce bruit (≤ 0,04 %, petit devant les effets mesurés). `t_c7` (βN total 2,8046 < 3,6,
contrainte inactive) reste égal à `c7` à −0,0028 %, comme attendu.

## 2. Coût de la limite sur le β total

| Point | β thermique (bases) | β total | Écart capex | Écart R0 |
|---|---|---|---|---|
| densité ×2 | `p7_dn2_00` 8526,31 M$, βN total 3,7357 | `t_dn2_00` 8644,95 M$, βN total 3,6000 | **+1,39 %** | +0,24 % |
| densité ×2 + q95 2,0 | `d_dn2_q2_00` 8339,93 M$, βN total 3,9386 | `t_dn2_q2_00` 8646,16 M$, βN total 3,6000 | **+3,67 %** | +1,18 % |

Le calcul donne **+3,67 %** au point densité ×2 + q95 2,0, contre +4,5 % interpolés par S-03 (écart −0,83 point) :
l'interpolation linéaire entre 3,6 et 3,0 surestimait un peu le coût.

**Continuation (règle 4)** : `s_bn3_80` (limite saisie 3,8 sur le β total, 8450,87 M$) puis `s_bn3_60`
(3,6 saisie) : 8643,85 M$, à −0,027 % de `t_dn2_q2_00` (R0 −0,008 %). Les deux chemins mènent au même point :
le résultat ne dépend pas du départ.

## 3. Effet sur les leviers de coût (figure 7)

Relatif à la référence sans levier (`c7`, ou `t_c7` pour le β total) :

- β thermique : densité ×2 **−19,20 %** ; densité ×2 + q95 2,0 **−20,97 %** ;
- β total : densité ×2 **−18,08 %** ; densité ×2 + q95 2,0 **−18,06 %** (`s_bn3_60` −18,09 %).

Avec la limite sur le β total, **le levier q95 2,0 ne rapporte plus rien** une fois la densité doublée
(`t_dn2_q2_00` / `t_dn2_00` = +0,014 %, contre −2,19 % avec le β thermique) : β sature (contrainte « ⟨β⟩ upper
limit » active dans `d_dn2_q2_00`, `t_dn2_00`, `t_dn2_q2_00`, `s_bn3_80`, `s_bn3_60`, inactive dans `p7_dn2_00`,
colonne `actives`), et q95 quitte sa borne basse
(`q95 (min)` absent de `bornes_atteintes` pour `t_dn2_00`, `t_dn2_q2_00`, `s_bn3_*`, présent pour `c7`, `t_c7`,
`p7_dn2_00`). Le levier densité ×2 reste le principal (−18 %).

## 4. Conclusion

- **Convention retenue (A-05i15)** : la limite 4 lᵢ porte sur le β **total** (`i_beta_component = 0`), parce que
  c'est le défaut de PROCESS v3.4.2 (documentation `plasma_beta.md`, tableau `i_beta_component`, citée dans
  `calculs/a05i15_beta_total/README.md`) et que la loi 4 lᵢ est tirée de βN mesurés (Sips, arXiv:physics/0410263,
  p. 19-20). Provisoire au sens de S-03 (points à βN > 3,0 de la machine de 400 MWe).
- Coût calculé : **+3,67 %** de capex au point densité ×2 + q95 2,0 (remplace +4,5 %), +1,39 % à densité ×2 seule ;
  la somme des leviers densité et q95 passe de −20,97 % à **−18,06 %**.
- Les bases écrivent encore `i_beta_component = 1` : les basculer est une unité dédiée (A-05i16), avec contrôles.
  Les reproductions SPARC et ITER (βN total ≤ 1,9) n'en approchent pas ; ARC sur la base Wesson (055, βN total
  3,565) est en mode évaluation, la contrainte n'y agit pas.
- Pas de désaccord avec une publication, pas de PR (règle 9). Rien au CIMETIÈRE (aucune approche en échec).
