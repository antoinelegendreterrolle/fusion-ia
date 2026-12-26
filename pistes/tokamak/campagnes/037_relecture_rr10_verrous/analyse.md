# Analyse — campagne 037 : relecture des verrous de A-05 avec la base rr 1,0 (A-05i)

> **Mise à jour A-05i16 (2026-12-26) — limite de β sur le β total.** Depuis A-05i16, les bases appliquent βN ≤ 3,6 au β total (`i_beta_component = 0`). Les 10 points à βN total > 3,6 (`h/l_dnh1_6`, `h/l_dnh2_0`, `h/l_q2_25`, `h/l_q2_0`, `h/l_hf1_5`) sont recalculés dans `084_betatot_relecture_rr10_verrous/analyse.md` : la limite de β y devient active (la phrase « la limite de β n'est jamais active à rr 1,0 » ne vaut que pour le β thermique) ; densité ×2 R0 −15,58 % → −14,16 % contre `ref_h`, q95 2,0 −6,48 % → −5,10 %, `h_hf1_5` passe sur la branche Pinj 75 MW. Les 22 autres points sont inchangés.

> **Provisoire** (règle 3 de CLAUDE.md) : la chaîne reproduit SPARC et ITER à ±15 % avec rr 1,0 (A-02/A-05g, A-03), mais pas encore ARC (A-04), et la machine est le « grand tokamak » d'exemple de PROCESS. Toutes les valeurs viennent de `resultats.csv` / `resultats.jsonl` de cette campagne et des campagnes historiques citées ; les tableaux sont produits par `tables_analyse.py` (dans ce dossier, `python -I tables_analyse.py`). B_pk (champ crête TF) est dérivé comme en 005 : plafond × (1 − marge de la contrainte 25). Coûts en m$/kWh de 1990 (modèle PROCESS) : seules les variations relatives ont un sens.

**Question.** Les conclusions de A-05 calculées avec l'ancienne base (rr = `f_p_plasma_core_rad_reduction` 0,6) et non refaites en 029-034 — champ TF max (005), borne de `hfact` (007, 009), q95 min et limite de densité (014), q95 2,5 à 1000 MWe (015) — tiennent-elles avec `references/large_tokamak_rr10_IN.DAT` (rr 1,0) ?

## Résultat brut : 74 faisables sur 75
- Seul échec : `h_c060` (`ifail` 5), voir § 3.
- **Contrôles, tous retrouvés** : `ref` (à froid) R0 8,34772 m, coût 535,520, Pinj 75,08 MW (= 035) ; `ref_rr06` R0 7,92606 m, coût 565,114 (= `ref` de 005-015) ; `ref_h` (continuation rr 0,6 → 0,8 → 1,0) R0 8,30607 m, coût 603,607, Pinj 200 MW (= `ref_rr10` de 029). La chaîne de puissance `p700`-`p1000` redonne 029 (`p1000` R0 12,20762 m, coût 444,637 ; 029 `r1000` 12,207619 / 444,6372).
- Branches : les chaînes `h_*` (depuis `ref_h`) restent sur la branche Pinj 200 MW, sauf `h_b11` à `h_b10` et `h_c070`-`h_c065` qui basculent sur Pinj 75 MW ; les chaînes `l_*` (depuis `ref`) restent à Pinj 75 MW, sauf `l_q2_25`, `l_q2_0` et `l_dnh1_2`-`l_dnh2_0` qui rejoignent la branche Pinj 200 MW (valeurs identiques aux `h_*` à 0,01 % près, p. ex. `l_dnh2_0` = `h_dnh2_0` = 7,01200 m). Les comparaisons à rr 0,6 se font donc sur la branche `h_*`.

## 1. Champ TF maximal (005) : même plateau à 12,2 T sur la branche historique ; la branche économique n'a besoin que de 11,06 T

| config | R0 (m) | ΔR0 vs `ref_h` | coût | Δcoût | Pinj (MW) | B_pk (T) | ΔR0 / Δcoût à rr 0,6 (005) |
|---|---|---|---|---|---|---|---|
| h_b15 à h_b20 | 8,3061 | +0,00 % | 603,61 | +0,00 % | 200,0 | 12,20 | −0,08 % / −0,17 % |
| h_b12 | 8,3226 | +0,20 % | 593,26 | −1,71 % | 181,4 | 12,00 | +0,43 % / −1,39 % |
| h_b11_5 | 8,3571 | +0,61 % | 567,37 | −6,00 % | 131,8 | 11,50 | +1,64 % / −4,26 % |
| h_b11 | 8,3647 | +0,71 % | 535,45 | −11,29 % | 75,0 | 11,00 | +2,57 % / −8,23 % |
| h_b10_5 | 8,6732 | +4,42 % | 552,54 | −8,46 % | 75,0 | 10,50 | +5,86 % / −6,87 % |
| h_b10 | 9,0275 | +8,69 % | 558,01 | −7,55 % | 75,0 | 10,00 | +10,38 % / −4,75 % |
| l_b15 à l_b20 | 8,3437 | −0,05 % (vs `ref`) | 534,87 | −0,12 % | 75,1 | 11,04 | — |

- **Plateau confirmé** : au-dessus de 14 T de plafond, la machine de la branche historique utilise 12,20 T de champ crête (`ref_h` 12,198 T ; 005 : 12,209 T à `b15`), quel que soit le plafond jusqu'à 20 T. La contrainte « TF peak toroidal field upper limit » n'est saturée qu'à `h_b12` et en dessous (5 configurations, `verrous.md`).
- **Nouveau avec rr 1,0** : la branche à faible chauffage (`ref`, Pinj 75 MW) ne demande que **11,06 T** de champ crête (`ref`), 11,04 T avec plafond ≥ 15 T. Descendre le plafond à 11 T ne coûte presque rien : `h_b11` (qui a basculé sur cette branche) R0 8,3647 m, coût 535,45, soit +0,20 % de R0 et −0,01 % de coût par rapport à `ref` (8,34772 / 535,520). À rr 0,6, la même série augmentait R0 de 2,57 % à 11 T. Sous 11 T, R0 monte vite : +3,9 % (10,5 T) et +8,1 % (10 T) par rapport à `ref`.
- Lecture : avec rr 1,0, un aimant Nb3Sn à 11 T crête suffit à la machine la moins chère de 400 MWe ; le pari HTS (champ plus haut) **ne fait rien gagner** à 400 MWe sans relâcher une autre contrainte (densité, q95, β, conducteur), comme à rr 0,6.

## 2. Borne max de `hfact` (007) : même gain, mais β n'arrête plus la série

| config | R0 (m) | ΔR0 | coût | Δcoût | ⟨β⟩ | ΔR0 / Δcoût à rr 0,6 (007) |
|---|---|---|---|---|---|---|
| h_hf1_25 | 8,1619 | −1,74 % | 590,85 | −2,11 % | — | −1,93 % / −2,31 % |
| h_hf1_3 | 8,0292 | −3,33 % | 579,44 | −4,00 % | — | −3,65 % / −4,24 % |
| h_hf1_35 | 7,9077 | −4,80 % | 569,36 | −5,67 % | — | −5,12 % / −5,97 % |
| h_hf1_4 | 7,7879 | −6,24 % | 559,32 | −7,34 % | 5,03 % | −6,49 % / −7,41 % |
| h_hf1_5 | 7,5773 | −8,77 % | 542,89 | −10,06 % | 5,48 % | −8,28 % / −9,20 % (H 1,471) |
| l_hf1_5 (vs `ref`) | 7,6443 | −8,43 % | 475,15 | −11,27 % | 5,22 % | — |

- Les gains relatifs sont les mêmes à 0,3 point près jusqu'à 1,4. À 1,5, la nouvelle base va jusqu'à H = 1,499 (`h_hf1_5`) alors qu'à rr 0,6 la limite de β (⟨β⟩ = 6,00 %) arrêtait la série à H = 1,471 (007 `h1_5`). Avec rr 1,0, ⟨β⟩ = 5,48 % et la limite de β n'apparaît dans `actives` d'aucune configuration de 037 ; à `h_hf1_5`, c'est `f_nd_alpha_thermal_electron` (borne max) qui s'ajoute aux bornes atteintes.
- Même gain sur la branche à faible Pinj (`l_hf1_5` : −8,43 % / −11,27 % par rapport à `ref`).

## 3. Bas de plage de `hfact` (009) : même pente ; l'échec à 0,60 vient de la borne R0 ≤ 12 m

- De 1,18 à 0,75, les écarts relatifs de R0 à `ref_h` sont ceux de 009 à 0,4 point près (p. ex. `h_c100` +8,88 % contre +9,16 % ; `h_c075` +27,47 % contre +27,45 %) et ceux du coût à 3 points près (`h_c075` +44,27 % contre +41,50 %). Mêmes contraintes que `ref_h`, sauf la densité de courant du CS (« CS coil BOP current density limit ») qui remplace la marge de température du CS dès 0,90.
- `h_c070` et `h_c065` basculent sur la branche Pinj 75 MW (coût 859,35 et 945,05, R0 10,9098 et 11,4285 m).
- **`h_c060` : `ifail` 5**, R0 = 12,0000 m, c'est-à-dire **sur sa borne max** (`rmajor (max)` dans `bornes_atteintes`), avec Pnet 270,9 MWe (violée de −32 %) et la limite de divertor violée de −45 %. À rr 0,6, `c060` de 009 était faisable à R0 11,61248 m ; à rr 1,0 la machine est plus grande de 3,7 % à 0,65 (11,4285 contre 11,0255 m), donc R0 > 12 m est attendu à 0,60. **Pas de conclusion d'infaisabilité (règle 4)** : c'est la borne de R0 héritée des campagnes à 400 MWe qui arrête, pas la physique → campagne 038 (A-05i2), même chaîne avec R0 ≤ 25 m et pas de 0,01.

## 4. q95 minimal et limite de densité (014)

| config | R0 (m) | ΔR0 | coût | Δcoût | q95 | ΔR0 / Δcoût à rr 0,6 (014) |
|---|---|---|---|---|---|---|
| h_q2_75 | 8,1316 | −2,10 % | 576,58 | −4,48 % | 2,750 | −2,25 % / −4,40 % |
| h_q2_5 | 7,9737 | −4,00 % | 553,28 | −8,34 % | 2,500 | −4,24 % / −8,20 % |
| h_q2_25 | 7,8383 | −5,63 % | 533,44 | −11,62 % | 2,250 | −5,96 % / −11,36 % |
| h_q2_0 | 7,7678 | −6,48 % | 518,96 | −14,02 % | 2,054 | −6,12 % / −11,69 % (q95 2,222) |
| h_dnh1_1 | 8,0195 | −3,45 % | 568,20 | −5,87 % | 3,000 | −4,30 % / −6,67 % |
| h_dnh1_2 | 7,7866 | −6,25 % | 542,12 | −10,19 % | 3,000 | −7,95 % / −11,61 % |
| h_dnh1_4 | 7,4474 | −10,34 % | 507,40 | −15,94 % | 3,000 | −13,51 % / −18,10 % |
| h_dnh1_6 | 7,2285 | −12,97 % | 487,73 | −19,20 % | 3,000 | −15,76 % / −19,62 % |
| h_dnh2_0 | 7,0120 | −15,58 % | 470,23 | −22,10 % | 3,000 | −17,70 % / −20,20 % |

- **q95** : même gain jusqu'à 2,25 (écarts ≤ 0,35 point). À q95 ≥ 2,0, q95 s'arrête à 2,054 au lieu de 2,222, sur les bornes de bobinage TF (`dr_tf_nose_case`, `dx_tf_turn_steel`, `dr_tf_wp_with_insulation` min dans `bornes_atteintes` de `h_q2_0`) ; la limite de β, qui participait à l'arrêt en 014 (⟨β⟩ 8,04 %), n'est pas dans `actives` (⟨β⟩ 8,17 % à `h_q2_0`). Mêmes contraintes actives que `ref_h` sur toute la série.
- **Densité** : le levier reste le plus fort de A-05 à 400 MWe mais il est **plus faible d'environ 2 points de R0** à ×1,4-×2,0 (−15,58 % contre −17,70 % à ×2,0). **Le relais change** : à ×2,0, la limite de densité reste saturée (« Electron density upper limit » dans `actives` de `h_dnh2_0`, nₑ 1,455 × 10²⁰ m⁻³), q95 reste à 3,0, et ni β ni le champ TF crête (B_pk 11,64 T, plafond 14 T) ne prennent le relais ; en 014, ×2,0 faisait sortir la densité des contraintes actives au profit de β, du champ TF crête et de la marge de température TF. Avec rr 1,0, le relâchement de la densité ne rencontre donc pas d'autre verrou jusqu'à ×2,0.

## 5. q95 2,5 à 1000 MWe (015) : le gain est plus grand à rr 1,0

- `p1000` (q95 ≥ 3) : R0 12,20762 m, coût 444,637, H 0,799, Pinj 75,0 MW ; `p1000_q25` (q95 ≥ 2,5, depuis `p975`) : R0 10,73798 m, coût 359,031, H 0,863, Pinj 98,9 MW. Prix de q95 2,5 : **R0 −12,04 %, coût −19,25 %**, contre −9,70 % / −11,95 % en 015 (rr 0,6, `g1000` → `g1000_q25`).
- Entre 925 et 1000 MWe, la contrainte « Pₛₑₚ > Pₗₕ » entre dans `actives` (`p925` à `p1000`), comme en 030 (fenêtre de Psep qui se ferme vers 1100 MWe à rr 1,0).

## Classement des contraintes : inchangé
- 8 contraintes sont saturées dans les 74 configurations faisables (densité, deux contraintes de quench TF, divertor PsepBt/qAR, contrainte du boîtier TF, τα/τE, Pnet, Tresca du CS ; `verrous.md`) ; le courant critique TF dans 73. Variables bloquées les plus fréquentes : q95 min (72), `dx_tf_turn_steel` min (71), `hfact` max (66), `c_tf_turn` max (65). Les mêmes contraintes sont saturées dans 100 % des configurations de 009 (rr 0,6, `009_hfact_bas_continuation/verrous.md`), à τα/τE près (75 % en 009).
- Seules différences notables : la limite de β n'est jamais active à rr 1,0 (§ 2, § 4) ; le champ TF crête n'est actif qu'avec un plafond ≤ 12 T (§ 1).

## Conclusion (provisoire)
- Les conclusions de A-05a (plateau à 12,2 T), A-05b (gain de `hfact`), A-05c (q95, densité ×1,2) **tiennent** avec rr 1,0 à moins de 0,4 point de R0 près sur la branche historique.
- Elles **changent** sur trois points : (i) la limite de β disparaît des contraintes actives (`hfact` 1,5 atteint, q95 descend à 2,05) ; (ii) le relâchement de la densité rapporte ~2 points de R0 de moins à ×1,4-×2,0, mais sans relais par β ou le champ TF ; (iii) le prix de q95 2,5 à 1000 MWe est plus élevé (−12,0 % / −19,3 % au lieu de −9,7 % / −11,9 %).
- La branche économique (Pinj 75 MW) n'utilise que 11,06 T de champ crête : à 400 MWe, un plafond de 11 T est presque gratuit (R0 +0,20 %).
- Plancher de `hfact` 0,60 : non conclu (borne R0 de l'outil) → campagne 038.
- Rien de contraire à une publication ni d'inattendu au sens de la règle 9 (les changements suivent la baisse de β attendue d'une machine plus grande) : pas de PR.
