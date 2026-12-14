# Analyse — campagne 041 : prix de la borne `dr_cs` et plancher de `hfact` avec `c_tf_turn` ≤ 150 kA (A-05i5)

> **Provisoire** (règle 3 de CLAUDE.md) : la chaîne reproduit SPARC et ITER à ±15 % avec rr 1,0 (A-02/A-05g, A-03), pas encore ARC (A-04) ; la machine est le « grand tokamak » d'exemple de PROCESS (base `references/large_tokamak_rr10_IN.DAT`, R0 ≤ 25 m, 400 MWe). Toutes les valeurs viennent de `resultats.csv` / `resultats.jsonl` de cette campagne et de 040 ; les tableaux sont produits par `tables_analyse.py` (dans ce dossier, `python -I tables_analyse.py`). Coûts en m$/kWh de 1990 (colonne `coe_mUSD_kWh_1990`, modèle PROCESS) : seules les variations relatives ont un sens.

**Question.** En 040, le grand tokamak est faisable jusqu'à `hfact` 0,49 (`nd_c049`, R0 15,4289 m) avec `dr_cs` min relâché à 0,20 m et `c_tf_turn` sur sa borne max de 90 kA. (1) Que coûte la borne `dr_cs` ≥ 0,30 m aux points 0,55, 0,53 et 0,52 de 039 ? (2) Avec `c_tf_turn` ≤ 150 kA (`boundu(60)`), où est le plancher de `hfact`, et quelle contrainte prend le relais ?

## Résultat brut : 50 faisables sur 53
- **Contrôles identiques à 040 au bit près** : les 35 configurations communes (`ref_rr06` à `nd_c049`) ont R0, coût, Pfus, Pinj et Pnet identiques (`nd_c049` : 15,42891 m, 1521,74).
- 3 échecs : `c_c041` et `q_c041` (arrêts sans aucun pas, § 3) et `c_c040`, descendant d'un échec, donc démarré à froid depuis la base (R0 8,00000 m, Pnet 96,20 MWe) : **non informatif**.

## 1. La borne `dr_cs` ≥ 0,30 m ne coûte presque rien au-dessus de 0,52

| config | départ | `hfact` | ΔR0 | Δcoût | Δcapex | `dr_cs` (m) | `dr_tf_wp` (m) | boîtier TF (m) |
|---|---|---|---|---|---|---|---|---|
| e_c055 vs r_c055 | r_c055 | 0,55 | −0,000 % | −0,00 % | −0,00 % | 0,3174 → 0,3174 | 0,8679 → 0,8679 | 0,4412 → 0,4413 |
| e_c053 vs t_c053 | t_c053 | 0,53 | −0,018 % | −0,16 % | +0,28 % | 0,3000 → 0,2987 | 0,8912 → 0,8255 | 0,4432 → 0,4774 |
| e_c052 vs t_c052 | t_c052 | 0,52 | −0,200 % | −0,11 % | +3,39 % | 0,3000 → 0,2890 | 1,4567 → 0,8030 | 0,1226 → 0,4883 |

- À 0,55 la borne n'est pas active (`dr_cs` 0,3174 m) : solution inchangée. À 0,53 et 0,52 elle l'est (0,3000 m) mais le relâchement ne gagne que **0,16 % et 0,11 % de coût**. À 0,52, le solveur change déjà de branche TF (paquet 1,46 → 0,80 m, boîtier 0,12 → 0,49 m), mais le capex monte de 3,39 % et le coût baisse à peine.
- Le prix de la borne n'apparaît donc qu'à 0,51 (−15,09 % en 040, `nd_c051` vs `t_c051`). La falaise de 039 est un effet de seuil étroit, pas une pente continue.

## 2. Avec `c_tf_turn` ≤ 150 kA, le grand tokamak reste faisable jusqu'à `hfact` 0,42

| config | départ | `hfact` | R0 (m) | ΔR0 vs `ref_h` | coût | Δcoût vs `ref_h` | Pfus (MW) | B0 (T) | `dr_cs` (m) | `c_tf_turn` (kA) |
|---|---|---|---|---|---|---|---|---|---|---|
| nd_c049 (040) | nd_c050 | 0,49 | 15,42891 | +85,75 % | 1521,74 | +152,11 % | 1988,2 | 5,726 | 0,2602 | 90,00 |
| c_c049 | nd_c049 | 0,49 | 15,42008 | +85,65 % | 1544,34 | +155,85 % | 1993,2 | 5,790 | 0,2612 | 91,99 |
| c_c048 | c_c049 | 0,48 | 15,83414 | +90,63 % | 1608,15 | +166,42 % | 2023,4 | 5,773 | 0,2523 | 97,81 |
| c_c046 | c_c047 | 0,46 | 16,73661 | +101,50 % | 1757,44 | +191,16 % | 2093,6 | 5,735 | 0,2351 | 111,01 |
| c_c044 | c_c045 | 0,44 | 17,75528 | +113,76 % | 1941,13 | +221,59 % | 2180,2 | 5,690 | 0,2186 | 127,43 |
| c_c043 | c_c044 | 0,43 | 18,31462 | +120,50 % | 2048,81 | +239,43 % | 2230,8 | 5,665 | 0,2105 | 136,81 |
| **c_c042** | c_c043 | **0,42** | **18,91260** | **+127,70 %** | **2169,96** | **+259,50 %** | 2287,4 | 5,639 | 0,2025 | 147,44 |

(Tableau complet, avec 0,485, 0,47, 0,45 et la chaîne `q_` : sortie de `tables_analyse.py`.)

- Toute la chaîne reste sur la branche Pinj 75,00 MW, Pnet 400 MWe. La pente est **régulière et croissante, sans falaise** : par pas de 0,01, R0 +2,69 % (0,49 → 0,48) à +3,27 % (0,43 → 0,42), coût +4,13 % à +5,91 %, capex +5,16 % à +6,70 %.
- Relâcher `c_tf_turn` au point 0,49 coûte même un peu (`c_c049` vs `nd_c049` : R0 −0,06 %, coût +1,49 %) : autre optimum local du dimensionnement TF (critère = R0, pas le coût, voir A-05e).
- Le courant par spire grimpe d'environ 7 à 10 kA par pas (91,99 → 147,44 kA) et **n'est plus sur sa borne** : à 0,42, il reste 2,56 kA sous 150 kA. `dr_cs` descend vers sa nouvelle borne (0,2025 m pour 0,20 m).
- **Indépendance au chemin** : la chaîne parallèle `q_` (pas de 0,02) retombe sur la chaîne `c_` à ≤ 0,00071 % de R0 et ≤ 0,031 % de coût (`q_c047`, `q_c045`, `q_c043`).
- Contraintes actives identiques sur toute la descente (`c_c049`, `c_c045`, `c_c042`) : Psep > PLH, Pnet, densité de courant CS, tension de décharge et point chaud du quench TF, Tresca CS, PsepBt/qAR, contrainte du boîtier TF. τα/τE (marge 0,034 à 0,082), densité (0,016 à 0,056) et combustion (0,48 à 1,03) **ne sont pas actives**. Aucune limite plasma n'arrête la descente.

## 3. L'arrêt sous 0,42 est un coin d'ingénierie, pas un plancher établi
- `c_c041` (départ `c_c042`, borne 0,41, départ 0,405) et `q_c041` (départ `q_c043`) : `ifail` 5 en 7,0 et 7,1 s **sans aucun pas** (écart relatif du vecteur solution au départ 1,11e-16). Violations : Pnet −1,95e-4 / −1,71e-4, tension de décharge du quench TF −3,15e-5 / −3,29e-5.
- Au départ, `t_tf_superconductor_quench` = 99,99999999 s (borne max 100 s, qui est aussi la limite de validation d'entrée de PROCESS v3.4.2, CIMETIÈRE A-05f5), la tension de décharge est sur sa limite (`v_tf_coil_dump_quench_max_kv` = 10 kV dans la base) et `f_a_cs_turn_steel` sur sa borne max. Même signature que les coins de 039 (`t_c050`) et 040 (`nd_c048`) : le solveur ne trouve pas de direction de descente.
- Conclusion (règle 4) : **non concluant sous 0,42**. Le plancher de `hfact` à 400 MWe est ≤ 0,42. Le prochain verrou est la protection au quench des bobines TF (durée ≤ 100 s, tension ≤ 10 kV), pas le plasma.

## Conclusion (provisoire)
1. La borne `dr_cs` ≥ 0,30 m ne compte qu'à 0,51 (gain −0,16 % à 0,53, −0,11 % à 0,52, −15,09 % à 0,51 en 040).
2. Bobines relâchées (`dr_cs` ≥ 0,20 m, boîtier ≥ 0,02 m, `c_tf_turn` ≤ 150 kA), le grand tokamak à 400 MWe reste faisable jusqu'à `hfact` **0,42** : R0 18,91 m (×2,28 de `ref_h`), coût ×3,60. Le prix du mauvais confinement est continu, de +4 à +6 % de coût par centième de `hfact`.
3. Sur toute la plage 0,42-0,65 (038-041), aucune contrainte plasma (τα/τE, densité, β) n'arrête la descente. Ce sont les bornes d'ingénierie du bobinage qui arrêtent, l'une après l'autre : R0 max, `dr_cs`, `c_tf_turn`, puis la protection au quench. Dans ce modèle 0D, le confinement se paie en taille et en coût, sans plancher physique au-dessus de 0,42. Pas de désaccord avec une publication et pas de limite inattendue : pas de PR.
4. Suite possible (A-05i6, P3) : relâcher `v_tf_coil_dump_quench_max_kv` (10 → 12-15 kV) et `boundl(16)` (0,20 → 0,15 m) depuis `c_c042`, avec des départs parallèles. Intérêt limité : `hfact` 0,42 est déjà très loin des confinements réalistes (H98 ≈ 1 sur les machines publiées **[à vérifier]**).
