# Analyse — campagne 048 (A-05i9 et A-05e : leviers en figure de mérite 7, coût d'investissement)

> **Mise à jour A-05i16 (2026-12-26) — limite de β sur le β total.** Depuis A-05i16, les bases appliquent βN ≤ 3,6 au β total (`i_beta_component = 0`). Points à βN total > 3,6 recalculés dans `081_betatot_figure7_leviers/analyse.md` : densité ×2,0 **−17,96 %** (`p7_dn2_00`, au lieu de −19,20 %), q95 2,0 **−8,97 %** (au lieu de −9,02 %) ; leviers `hfact` inchangés (βN ≤ 3,04).

**Résultat (provisoire) : 51/54 faisables (3 dépassements de 900 s). Avec la figure de mérite 7, l'optimiseur
reste sur la branche Pinj 75 MW pour tous les leviers : les sauts de branche de 044 (densité ×1,25,
q95 ≤ 2,5) disparaissent. Là où 044 restait sur la même branche, figure 7 et figure R0 donnent le même
capex à ±0,16 % près. Les leviers valent, en capex à Pnet 400 MWe et par rapport à `c7` (10552,59) :
densité ×2,0 −19,20 %, q95 minimal 2,0 −9,02 % (palier dès 2,30), H 1,00 +13,31 %, H 0,86 +28,59 %.**

Base `references/large_tokamak_rr10_IN.DAT`, figure de mérite 7 (`i_figure_merit` = 7), borne R0 5-12 m.
Toutes les valeurs viennent de `resultats.csv` ; écarts et comparaisons à 044 calculés par `verif_048.py`
(commité ; sortie complète dans `verif_048.txt`).

## 1. Contrôles

- `ref` : R0 8,347724027103258 m, capex 10566,3692576289 ; 045 : 8,347724027103178 m, 10566,3692576289
  (écart relatif < 1e-14).
- `c7` : R0 8,343870498706094 m, capex 10552,58520572315 ; 045 : 8,343870498706112 m, 10552,5852057232.
  Les deux points de 045 sont reproduits.

## 2. Échecs (règle 4)

- `f7_dn2_00` (chaîne, depuis `f7_dn1_90`) : 900 s ; le départ parallèle `p7_dn2_00` (depuis `c7`)
  converge : R0 7,3158 m, capex 8526,31.
- `f7_q2_20` et `f7_q2_10` : 900 s. Leurs successeurs (`f7_q2_15`, `f7_q2_05`) sont partis à froid
  (`campagne.py` : départ non faisable → démarrage à froid) et convergent ; les voisins 2,25 et 2,15
  encadrent le comportement. Pas une impossibilité.

## 3. Les sauts de branche de 044 disparaissent

Pinj = 75,00 MW pour toutes les configurations faisables de 048. En 044 (figure R0), la chaîne densité
passait sur Pinj 200 MW à ×1,25 (`l_dn1_25`) et la chaîne q95 à 2,5 (`l_q2_50`). À levier égal, sur
ces points, la figure 7 donne un capex plus bas de :

- densité ×1,25 à ×2,0 : −7,88 % à −8,78 % (`f7_dn1_25` 9583,32 contre `l_dn1_25` 10501,11 ;
  `p7_dn2_00` 8526,31 contre `l_dn2_00` 9292,40) ;
- q95 2,50 à 2,00 : −5,28 % à −9,62 % (`f7_q2_50` 9849,52 contre `l_q2_50` 10898,03 ; `f7_q2_00`
  9600,45 contre `l_q2_00` 10188,79).

La branche Pinj 200 MW a un R0 plus petit (`l_dn1_25` 7,6881 m contre `f7_dn1_25` 7,9145 m) mais coûte
plus cher : la figure R0 choisit la mauvaise branche pour le coût dès qu'elle saute.

## 4. Sur une même branche, figure 7 ≈ figure R0

Points où 044 restait sur Pinj 75 MW (densité ≤ ×1,20, q95 ≥ 2,60, toute la chaîne H 1,18 → 0,86) :
écart de capex entre −0,06 % et +0,16 % (`f7_h116` 10795,71 contre `l_c116` 10778,94 : +0,16 % ;
`f7_dn1_15` 9892,68 contre `l_dn1_15` 9898,35 : −0,06 %). Le R0 de la figure 7 est jusqu'à 0,07 m plus
grand (`f7_h086` 9,7901 m contre `l_c086` 9,7200 m) pour un capex quasi identique. Quelques points en
figure 7 coûtent un peu plus qu'en figure R0 (+0,16 % au plus) : la figure 7 s'arrête sur un optimum
local, à ≈ 0,2 % près.

**Réponse à A-05e (provisoire)** : sur une branche donnée, minimiser R0 ou le coût d'investissement
donne la même machine à 0,2 % près ; les écarts de coût entre critères (009, 044) viennent du choix de
branche de chauffage, pas du critère.

## 5. Valeur des leviers en capex (Pnet 400 MWe, référence `c7` 10552,59)

| Levier | Point | R0 (m) | B0 (T) | capex | Écart à `c7` |
|---|---|---|---|---|---|
| densité ×1,20 | `f7_dn1_20` | 7,9889 | 4,507 | 9731,24 | −7,78 % |
| densité ×1,90 | `f7_dn1_90` | 7,3529 | 4,205 | 8579,45 | −18,70 % |
| densité ×2,00 | `p7_dn2_00` | 7,3158 | 4,190 | 8526,31 | −19,20 % |
| q95 min 2,60 | `f7_q2_60` | 8,1889 | 4,250 | 9975,80 | −5,47 % |
| q95 min 2,25 | `f7_q2_25` | 8,1138 | 3,724 | 9618,38 | −8,85 % |
| q95 min 2,00 | `f7_q2_00` | 8,1449 | 3,328 | 9600,45 | −9,02 % |
| H 1,00 | `f7_h100` | 9,0509 | 4,996 | 11957,11 | +13,31 % |
| H 0,86 | `f7_h086` | 9,7901 | 5,182 | 13570,02 | +28,59 % |

- La densité est le levier le plus rentable et reste monotone jusqu'à ×2,0.
- Le levier q95 sature : de 2,30 (9622,76) à 2,00 (9600,45), le capex ne baisse plus que de 0,23 %, avec
  des points non monotones (2,15 : 9661,12 ; 2,05 : 9651,91). R0 ne baisse plus (8,107-8,155 m) ; seul
  B0 continue à baisser (3,724 → 3,328 T). Ce palier coïncide avec la bobine TF qui atteint ses
  dimensions minimales (`resultats.jsonl`, colonne `bornes_atteintes`) : `dr_tf_wp_with_insulation`
  (min) dès 2,45, puis `dr_tf_nose_case` (min) dès 2,30, `c_tf_turn` (min) dès 2,25 et
  `f_a_tf_turn_cable_copper` (max) à 2,05-2,00 ; la contrainte de tension de décharge au quench TF
  cesse d'être active à 2,25 et au-dessous. La TF ne peut plus maigrir avec B0 : l'encombrement
  minimal de l'aimant, pas la physique du plasma, arrête le levier q95 (lecture provisoire ; la
  limite de densité est active partout, y compris dans `c7`, ce n'est pas elle).
- Le confinement : perdre 15 % de H (1,18 → 1,00) coûte +12,1 % de capex par rapport à `f7_h118`
  (10662,51 → 11957,11).

## 6. Conclusion (provisoire : chaîne non validée sur ARC, A-04 A RELIRE)

- La figure de mérite 7 est la bonne façon d'explorer des leviers en coût sur cette base : elle évite
  les sauts vers la branche Pinj 200 MW, qui faisaient croire en 044 à un levier densité ou q95 plus
  cher de 5 à 10 %.
- Hiérarchie des leviers à 400 MWe : densité (−19 % à ×2) > q95 (−9 %, palier dès 2,3, quand la bobine
  TF touche ses dimensions minimales) ; perdre du confinement coûte cher (+13 % à H 1,0).
- Combinaison densité + q95 non testée (nouvelle sous-unité A-05i10).
