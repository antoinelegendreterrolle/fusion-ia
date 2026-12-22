# Analyse — campagne 058 (A-05i11 : levier βN à densité ×2 en figure de mérite 7)

**Résultat : le levier n'a pas été testé. Relâcher `beta_norm_max` de 3,0 à 4,0 ne change rien (capex
8339,34-8339,35 sur toute la chaîne `b_` et les départs `pb_`, βN total 3,939, q95 effectif 2,7394, limite
de ⟨β⟩ toujours saturée), parce que PROCESS v3.4.2 n'utilise pas cette valeur : `i_beta_norm_max` vaut 1 par
défaut (échelle de Wesson, βN,max = 4 × lᵢ = 4 × 0,9 = 3,6) et écrase la saisie. La limite réellement
appliquée dans 056 et 058 est βN thermique ≤ 3,6, pas 3,0.** La question physique (combien rapporte une
limite de β plus haute ?) passe à la campagne 059 (A-05i12), avec `i_beta_norm_max` 0.

Base `references/large_tokamak_rr10_IN.DAT`, figure de mérite 7, R0 5-12 m. Valeurs tirées de
`resultats.csv` et `resultats.jsonl` (marges dans `contraintes`, q95 dans `solution`) par `verif_058.py`
(sortie `verif_058.txt`).

## 1. Contrôles (contre 056)

| Point | capex 058 | capex 056 | écart |
|---|---|---|---|
| `ref` | 10566,3693 | 10566,3693 | 0,0000 % |
| `c7` | 10552,5852 | 10552,5852 | 0,0000 % |
| `p7_dn2_00` | 8526,3128 | 8529,4520 | −0,0368 % |
| `d_dn2_q2_00` | 8339,9265 | 8340,0206 | −0,0011 % |

Dans la tolérance de reproductibilité de ≈ 0,2 % établie en 056. 14/14 configurations faisables.

## 2. `beta_norm_max` saisi n'a aucun effet

| Point | `beta_norm_max` saisi | capex | q95 effectif | βN total | marge ⟨β⟩ |
|---|---|---|---|---|---|
| `d_dn2_q2_00` | 3,0 (base) | 8339,93 | 2,7395 | 3,939 | 1,1e-11 |
| `b_bn3_25` | 3,25 | 8339,35 | 2,7394 | 3,939 | 1,5e-11 |
| `b_bn3_5` | 3,5 | 8339,34 | 2,7394 | 3,939 | 4,3e-11 |
| `b_bn3_75` | 3,75 | 8339,34 | 2,7394 | 3,939 | 2,5e-11 |
| `b_bn4_0` | 4,0 | 8339,34 | 2,7394 | 3,939 | 2,0e-11 |
| `pb_bn3_5` / `pb_bn4_0` | 3,5 / 4,0 | 8339,35 | 2,7394 | 3,939 | 1,5e-11 |
| `n_dn2_bn3_5` / `n_dn2_bn4_0` (q95 3,0) | 3,5 / 4,0 | 8512,80 | 3,0000 | 3,735 | 5,4e-02 |
| `k_c7_bn3_5` / `k_c7_bn4_0` (densité ×1) | 3,5 / 4,0 | 10552,29 | 3,0000 | 2,805 | 3,3e-01 |

- Une limite que l'on relâche de 33 % (3,0 → 4,0) et qui reste saturée au même βN (3,939) n'est pas celle
  que l'on croit relâcher. Les `n_` (−0,16 % contre `p7_dn2_00`, β non saturée) et les `k_` (−0,003 %)
  diffèrent de leur point de départ d'un écart de reconvergence, sans lien avec β.
- Les contraintes saturées sont les mêmes partout, sauf ⟨β⟩ (saturée seulement dans les 7 points à
  q95 borne 2,0) : aucun verrou n'a pris le relais, puisque rien n'a bougé (`verif_058.txt` § 4).

## 3. Diagnostic (lecture du code et test local)

- Code PROCESS v3.4.2 (`.venv-process/.../process/data_structure/physics_variables.py`) :
  `i_beta_norm_max: int = 1` ; `i_ind_plasma_internal_norm: int = 0` ; `ind_plasma_internal_norm: float = 0.9`.
  `models/physics/physics.py` : `calculate_beta_norm_max_wesson` renvoie `4 * ind_plasma_internal_norm`, et
  `beta_norm_max` est **recalculé** à chaque appel selon `i_beta_norm_max` (0 = valeur saisie, 1 = Wesson,
  2-5 = autres échelles). Aucune base du dépôt ne fixe `i_beta_norm_max` (`grep` sur `references/*.DAT`).
- Test local (2026-12-22, 3 configurations, MFILE dans `runs/`, non versionnés ; recopié dans
  `../059_figure7_betaN_saisi/test_local.md`) : au point `ref` de la base, le MFILE donne
  `i_beta_norm_max` = 1, `beta_norm_max` = 3,6 (sortie), `beta_norm_max_wesson` = 3,6, `lᵢ` = 0,9,
  βN thermique 2,422, βN total 2,805. Avec `i_beta_norm_max` = 0, `beta_norm_max` reprend la valeur saisie
  (3,6 ou 3,0) et `beta_vol_avg_max` passe de 0,05084 à 0,04236 pour 3,0 (rapport 0,8333 = 3,0/3,6).
- Cohérence avec 058 : βN total 3,939 au point saturé ; si la limite thermique est 3,6, la part des α
  rapides vaut 1 − 3,6/3,939 = 8,6 %, proche des 13,7 % du point `ref` (1 − 2,422/2,805) à densité moitié
  et température double (les α rapides pèsent plus à haute température). Vérification directe dans 059.

## 4. Conséquences pour les analyses précédentes

- Les chiffres de 056 (et des campagnes antérieures où ⟨β⟩ sature) restent justes : seul le **nom** de la
  limite était faux. Dans `056/analyse.md`, lire « βN thermique ≤ 3,6 (Wesson, 4 lᵢ) » à la place de
  « `beta_norm_max` 3,0 ». Une note de correction est ajoutée en tête de ce fichier.
- Toutes les bases (`iter*`, `sparc*`, `arc*`, `large_tokamak*`) portent `beta_norm_max = 3.0` sans
  `i_beta_norm_max` : la limite appliquée y est aussi 3,6. Les reproductions A-02 à A-04 ne sont pas
  limitées par β à notre connaissance ; à auditer (A-05i13).
- La littérature place la limite sans paroi vers βN ≈ 2,8-3,5 **[à vérifier]** ; 3,6 thermique est donc
  plutôt optimiste. 059 chiffre aussi ce que coûterait la limite 3,0 que la base croyait imposer.

**Réponse à A-05i11 :** pas de réponse physique ; diagnostic d'entrée établi et vérifié. Suite : 059.
