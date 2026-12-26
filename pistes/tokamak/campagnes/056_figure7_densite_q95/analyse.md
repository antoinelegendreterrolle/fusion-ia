# Analyse — campagne 056 (A-05i10 : densité et q95 combinés en figure de mérite 7)

> **Mise à jour A-05i16 (2026-12-26) — limite de β sur le β total.** Depuis A-05i16, les bases appliquent βN ≤ 3,6 au β total (`i_beta_component = 0`). Recalculé dans `082_betatot_figure7_densite_q95/analyse.md` : densité ×2 + q95 2,0 **−18,10 %** (`d_dn2_q2_00` 8642,15 M$, au lieu de −20,97 %), égal à densité ×2 seule ; q95 n'apporte plus rien une fois la densité doublée (072 : +0,014 %). La réponse « non, les gains ne s'additionnent pas » est renforcée.

> **Correction (2026-12-22, A-05i11)** : la limite de β appliquée dans cette campagne n'est pas `beta_norm_max` 3,0 mais βN thermique ≤ 3,6 (PROCESS v3.4.2 : `i_beta_norm_max` 1 par défaut, échelle de Wesson 4 × lᵢ, lᵢ 0,9 ; la saisie 3,0 est écrasée). Les chiffres ci-dessous sont inchangés ; voir `../058_figure7_levier_betaN/analyse.md` § 3.

**Résultat (provisoire) : 52/52 faisables. Les leviers ne s'additionnent pas. Densité ×2,0 seule :
−19,17 % de capex (`p7_dn2_00` 8529,45) ; q95 2,0 seul : −9,02 % (`d_q2_00` 9600,77) ; addition stricte
attendue 7760,12 (−26,46 %). Le meilleur point combiné coûte 8339,34 (−20,97 %) : à densité ×2,0, le
levier q95 ne rend plus que −2,23 %. Ce n'est plus la bobine TF qui l'arrête, c'est la limite de β :
q95 se fixe à 2,739 (au-dessus de sa borne) dès que la borne descend sous 2,74, avec la contrainte
« ⟨β⟩ upper limit » saturée (βN total 3,939).**

Base `references/large_tokamak_rr10_IN.DAT` (`beta_norm_max` = 3,0, `i_beta_component` = 1 : la limite
porte sur le β thermique ; le βN de `resultats.csv` inclut les α rapides), figure de mérite 7, R0 5-12 m,
Pnet 400 MWe. Toutes les valeurs viennent de `resultats.csv` et de `resultats.jsonl` (q95 effectif dans
`solution`, marges dans `contraintes`) ; tableau complet produit par `verif_056.py` (commité, sortie
`verif_056.txt`).

## 1. Contrôles

- `ref`, `c7`, `f7_q2_90`, `f7_q2_50`, `f7_q2_30` : capex identique à 048 (écart < 1e-6 %), R0 à
  1e-9 m près.
- `p7_dn2_00` (même configuration, même départ `c7` qu'en 048) : capex 8529,45 contre 8526,31 (+0,037 %),
  R0 7,3171 contre 7,3158 m. Le point n'est pas reproduit au bit près (888 s ici, 423 s en 048) :
  l'optimiseur s'arrête sur un optimum voisin. Les départs parallèles `d_c7_dn2_*` (8353,18) et les
  chaînes (8339,34-8340,03) diffèrent aussi de 0,16 % : **tolérance de reproductibilité ≈ 0,2 %** sur ces
  points ; les écarts plus petits ne sont pas interprétés.
- `w_c7_w20` (borne basse du bobinage TF 0,20 m sur `c7`) : −0,003 % (10552,29), effet nul comme attendu.

## 2. Les leviers ne s'additionnent pas (chaînes `a_`, `b_`, `d_`)

| Point | Densité | q95 borne | q95 effectif | R0 (m) | B0 (T) | capex | Écart à `c7` |
|---|---|---|---|---|---|---|---|
| `c7` | ×1,0 | 3,0 | 3,0000 | 8,3439 | 4,813 | 10552,59 | 0 |
| `p7_dn2_00` | ×2,0 | 3,0 | 3,0000 | 7,3171 | 4,190 | 8529,45 | −19,17 % |
| `d_q2_00` | ×1,0 | 2,0 | 2,0000 | 8,1450 | 3,328 | 9600,77 | −9,02 % |
| `a_q2_90` | ×2,0 | 2,9 | 2,9000 | 7,2923 | 4,085 | 8448,38 | −19,94 % |
| `a_q2_80` | ×2,0 | 2,8 | 2,8000 | 7,2688 | 3,978 | 8377,66 | −20,61 % |
| `a_q2_70` | ×2,0 | 2,7 | 2,7395 | 7,2484 | 3,919 | 8340,00 | −20,97 % |
| `a_q2_00` | ×2,0 | 2,0 | 2,7394 | 7,2482 | 3,919 | 8339,34 | −20,97 % |
| `d_dn2_q2_00` | ×2,0 | 2,0 | 2,7395 | 7,2484 | 3,919 | 8340,02 | −20,97 % |
| `d_c7_dn2_q2_00` | ×2,0 | 2,0 | 2,7402 | 7,2517 | 3,919 | 8353,18 | −20,84 % |

- Chaîne `a_` (densité ×2,0, q95 de 2,9 à 2,0) : la borne de q95 est atteinte à 2,9 et 2,8, puis q95
  reste à 2,739-2,740 de 2,7 à 2,0 ; tous les points de 2,7 à 2,0 valent 8339,34-8340,00. La marge de la
  contrainte « ⟨β⟩ upper limit » passe de 0,0337 (2,9) et 0,0126 (2,8) à < 3e-10 (2,7 et au-dessous) ;
  βN total monte de 3,812 à 3,939.
- Chaîne `b_` (q95 2,30, densité ×1,1 à ×2,0) : la limite de β sature dès ×1,5 (marge 1,1e-7 à
  `b_dn1_50`, contre 0,0235 à ×1,4) ; ensuite q95 décolle de sa borne (2,317 à ×1,5, 2,411 à ×1,6, …,
  2,740 à ×2,0). La chaîne aboutit au même point que `a_` (`b_dn2_00` 8340,03).
- Les quatre chemins (chaînes `a_` et `b_`, départs parallèles depuis `p7_dn2_00` et depuis `c7`)
  convergent sur le même point à 0,16 % près : ce plafond n'est pas un artefact de continuation.
- Gain du levier q95 : −9,02 % à densité ×1,0 (`d_q2_00` contre `c7`), −2,23 % à densité ×2,0 (`a_q2_00`
  contre `p7_dn2_00`). Gain du levier densité : −19,17 % à q95 3,0 ; à q95 2,30, de `f7_q2_30` (9622,76)
  à `b_dn2_00` (8340,03) : −13,33 %.

**Réponse (provisoire)** : non, les gains ne s'additionnent pas ; combinés, ils donnent −20,97 % contre
−26,46 % attendus. La densité ×2 porte ⟨β⟩ à sa limite ; baisser q95 (donc monter Ip/B0 relatif) ne peut
plus rien rendre sans dépasser β. C'est le comportement déjà vu en figure R0 dans 014 (q95 quitte son
plancher à densité ×1,4 quand ⟨β⟩ sature, `014_densite_q95/analyse.md`).

## 3. Le palier de q95 à 2,30 et l'encombrement de la bobine TF (chaînes `w_`)

À densité ×2,0, le palier de 048 n'existe plus : `dr_tf_wp_with_insulation`, `dr_tf_nose_case` et
`c_tf_turn` (min) ne sont atteintes dans aucun point de la chaîne `a_` (seule `dx_tf_turn_steel` (min)) ;
relâcher les bornes TF (`w_aq*`) ne change rien (8339,34 partout, q95 2,7394).

À densité ×1,0, relâcher l'encombrement TF rend une partie du palier :

| Point | q95 | borne bobinage | borne `c_tf_turn` | dr_tf_wp (m) | c_tf_turn (kA) | capex | Écart à `c7` |
|---|---|---|---|---|---|---|---|
| `f7_q2_30` | 2,3 | 0,40 | 65 | 0,400 | 66,4 | 9622,76 | −8,81 % |
| `w_q2_30_w20` | 2,3 | 0,20 | 65 | 0,378 | 73,9 | 9613,41 | −8,90 % |
| `d_q2_00` | 2,0 | 0,40 | 65 | 0,400 | 65,0 | 9600,77 | −9,02 % |
| `w_q2_00_w30` | 2,0 | 0,30 | 65 | 0,300 | 83,5 | 9436,79 | −10,57 % |
| `w_q2_00_w20` | 2,0 | 0,20 | 65 | 0,290 | 90,0 | 9400,10 | −10,92 % |
| `w_q2_00_w20c40` | 2,0 | 0,20 | 40 | 0,290 | 90,0 | 9399,57 | −10,93 % |
| `w_q1_90_w20c40` | 1,9 | 0,20 | 40 | 0,273 | 90,0 | 9360,66 | −11,30 % |

- À q95 2,3, la bobine ne maigrit que de 0,400 à 0,378 m : gain −0,10 point. À q95 2,0, le bobinage
  descend à 0,290 m (borne 0,20 non atteinte) et le capex baisse de 2,09 % de plus que `d_q2_00` ; le
  levier q95 ne s'arrête donc pas à 2,3 quand la bobine peut maigrir (−10,92 % à 2,0, −11,30 % à 1,9).
- Ce qui bloque ensuite : `c_tf_turn` monte à sa borne **haute** (90 kA) et `dr_tf_nose_case` reste à sa
  borne basse ; abaisser la borne basse de `c_tf_turn` à 40 kA ne sert à rien (−0,01 point).
- La marge de β reste large à densité ×1,0 (0,070 à q95 1,9) : à densité nominale, c'est bien
  l'encombrement TF qui fait le palier (lecture de 048 confirmée, provisoire), à hauteur d'environ
  2 points de capex.

## 4. Conclusion (provisoire : chaîne non validée au sens de la règle 3, PR #1 en attente)

- À 400 MWe, en coût d'investissement : densité ×2 et q95 2,0 ensemble font −20,97 %, pas −26,5 %. Le
  verrou suivant de cette machine est la **limite de β** (`beta_norm_max` 3,0 sur le β thermique de la
  base), pas la bobine TF.
- Le palier de q95 de 048 est bien l'encombrement TF à densité nominale : en le levant (bobinage ≥ 0,20 m),
  q95 2,0 vaut −10,92 % et 1,9 vaut −11,30 % ; il devient sans objet à densité ×2.
- Question ouverte (nouvelle sous-unité A-05i11) : combien vaut le levier βN (`beta_norm_max` 3,0 → 3,5,
  4,0) à densité ×2, et q95 redescend-il alors vers 2,0 ?
