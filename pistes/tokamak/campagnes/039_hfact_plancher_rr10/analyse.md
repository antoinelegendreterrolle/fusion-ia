# Analyse — campagne 039 : plancher de `hfact` sous 0,55 à rr 1,0 (A-05i3)

> **Provisoire** (règle 3 de CLAUDE.md) : la chaîne reproduit SPARC et ITER à ±15 % avec rr 1,0 (A-02/A-05g, A-03), pas encore ARC (A-04) ; la machine est le « grand tokamak » d'exemple de PROCESS (base `references/large_tokamak_rr10_IN.DAT`, R0 ≤ 25 m). Toutes les valeurs viennent de `resultats.csv` / `resultats.jsonl` de cette campagne et de 038 ; les tableaux sont produits par `tables_analyse.py` (dans ce dossier, `python -I tables_analyse.py`). Coûts en m$/kWh de 1990 (colonne `coe_mUSD_kWh_1990`, modèle PROCESS) : seules les variations relatives ont un sens.

**Question.** En 038, le grand tokamak (400 MWe) est faisable jusqu'à `hfact` 0,55 (`r_c055`, R0 13,3447 m) mais `r_c050` (pas de 0,05) échoue (`ifail` 5, Pnet −27 %). Où est le vrai plancher de `hfact`, et quelle contrainte casse en premier ?

## Résultat brut : 34 faisables sur 35
- Seul échec : `t_c050` (`ifail` 5), voir § 3.
- **Contrôles identiques à 038 au bit près** : les 28 configurations communes (`ref_rr06` à `r_c055`) ont R0, coût, Pfus, Pinj et Pnet identiques (`tables_analyse.py`), dont `ref_h` 8,30607 m / 603,607 et `r_c055` 13,34474 m / 1256,38.
- Toute la descente sous 0,55 reste sur la branche à faible chauffage (Pinj 75,00 MW).

## 1. Le grand tokamak reste faisable jusqu'à `hfact` 0,51

| config | départ | hfact | R0 (m) | ΔR0 vs `ref_h` | coût | Δcoût | capex | Pfus (MW) | `dr_tf_nose_case` (m) | `dr_cs` (m) | `c_tf_turn` (kA) | `dr_tf_wp` (m) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| r_c055 | r_c058 | 0,55 | 13,34474 | +60,66 % | 1256,38 | +108,15 % | 25368 | 1855,8 | 0,4412 | 0,3174 | 65,00 | 0,8679 |
| t_c054 | r_c055 | 0,54 | 13,64634 | +64,29 % | 1301,10 | +115,55 % | 26524 | 1875,8 | 0,4626 | 0,3084 | 69,21 | 0,8474 |
| t_c053 | t_c054 | 0,53 | 13,96860 | +68,17 % | 1346,03 | +123,00 % | 27627 | 1898,1 | 0,4432 | 0,3000 | 73,74 | 0,8912 |
| t_c052 | t_c053 | 0,52 | 14,33106 | +72,54 % | 1388,38 | +130,01 % | 27988 | 1932,7 | 0,1226 | 0,3000 | 79,73 | 1,4567 |
| t_c051 | t_c052 | **0,51** | **14,72919** | +77,33 % | **1689,19** | +179,85 % | 33282 | 1978,6 | 0,0500 | 0,3000 | 86,75 | 1,8078 |
| t_c050 | t_c051 | (0,49, départ) | 14,72919 (`ifail` 5) | — | — | — | — | 1978,6 | 0,0500 | 0,3000 | 86,75 | 1,8078 |

- **Dernier point faisable : `t_c051`, `hfact` 0,51, R0 14,7292 m, coût 1689,19 (×2,80 de `ref_h`)**, Pnet 400,0 MWe, Pfus 1978,6 MW.
- Les pas parallèles depuis `r_c055` donnent les mêmes points que la chaîne par pas de 0,01 : `p_c053` vs `t_c053` R0 +0,00002 %, coût +0,0008 % ; `p_c051` (pas de 0,04) vs `t_c051` R0 +0,00022 %, coût +0,013 %. L'optimum ne dépend pas du chemin, et un pas de 0,04 suffit : l'échec de `r_c050` en 038 (pas de 0,05, solveur parti à R0 15,12 m) tenait au pas trop grand ou au point visé (0,50), pas à 0,51.
- Pente en R0 régulière (+2,26 %, +2,36 %, +2,59 %, +2,78 % par pas de 0,01), mais **falaise de coût au dernier pas** : de 0,52 à 0,51, coût +21,67 % et capex +18,91 % pour R0 +2,78 % (pas précédents : coût +3,15 à +3,56 %).

## 2. Ce qui casse : le bobinage TF arrive au bout de ses bornes
- La falaise de coût de 0,52 → 0,51 accompagne un changement de dimensionnement des bobines TF : le boîtier côté nez `dr_tf_nose_case` descend de 0,4432 (0,53) à 0,1226 (0,52) puis sur sa **borne min de 0,05 m** (0,51), tandis que le paquet de bobinage `dr_tf_wp_with_insulation` passe de 0,89 à 1,46 puis 1,81 m et `c_tf_turn` de 73,7 à 86,8 kA ; le solénoïde central est sur sa borne `dr_cs` min (0,30 m) dès 0,53 (`bornes_atteintes` de `resultats.jsonl`).
- Contraintes saturées à `t_c051` (`resultats.jsonl`) : Psep > PLH, Pnet min, densité de courant BOP du CS, tension de décharge et point chaud du quench TF, Tresca du CS, divertor PsepBt/qAR, boîtier TF. τα/τE n'est plus saturée à 0,52-0,51 (marge 0,0052 puis 0,0049) alors qu'elle l'était à 0,55 et 0,54. Bornes atteintes : `hfact` max, `dr_cs` min, q95 min, quench max, `dr_tf_nose_case` min, `f_nd_alpha_thermal_electron` min.
- La fenêtre de Psep reste fermée (Psep > PLH et divertor saturées ensemble) sur toute la descente, comme en 038 sous 0,60.

## 3. `t_c050` : arrêt sans aucun pas, non informatif
- `t_c050` (borne 0,50, `hfact` de départ 0,49, depuis `t_c051`) s'arrête en 8,4 s avec `ifail` 5 **sans déplacer aucune variable** : vecteur solution identique à `t_c051` hors `hfact` (écart relatif max 1,1e-16), `hfact` resté à sa valeur de départ 0,49 (sous la borne). Marges négatives : Pnet −7,9e-5 (399,97 MWe), tension de décharge du quench TF −2,3e-5.
- C'est le même comportement que les « coins » de A-05c3/c5 (aucun pas, 11 marges ≈ 0, plusieurs bornes atteintes) : **pas d'infaisabilité établie** (règle 4). Deux pistes non testées : départ `hfact` égal à 0,50 (au lieu de 0,49, deux centièmes sous l'optimum précédent), et relâcher `dr_tf_nose_case` min ou `dr_cs` min, sur leurs bornes à `t_c051` → A-05i4.

## Conclusion (provisoire)
- À rr 1,0, le grand tokamak de 400 MWe reste faisable jusqu'à **`hfact` = 0,51** (R0 14,73 m, +77 % ; coût ×2,80 de `ref_h`). Le plancher est dans [0,50 ; 0,51[ si l'arrêt de `t_c050` est réel, ce qui n'est pas établi.
- Sous ~0,52, ce n'est plus le plasma qui arrête mais l'ingénierie des bobines (boîtier TF et solénoïde sur leurs bornes min, coût +21,7 % pour 0,01 de `hfact`). Pour un concepteur, cela veut dire qu'un confinement moitié moindre que IPB98 se paie d'abord en taille, puis brutalement en coût des aimants.
- Résultat attendu dans la continuité de 038 (pente déjà doublée de 0,60 à 0,55) : ni limite inattendue ni désaccord avec une publication, pas de PR.
