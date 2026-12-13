# Analyse — campagne 040 : plancher de `hfact` sous 0,51 et bornes du bobinage (A-05i4)

> **Provisoire** (règle 3 de CLAUDE.md) : la chaîne reproduit SPARC et ITER à ±15 % avec rr 1,0 (A-02/A-05g, A-03), pas encore ARC (A-04) ; la machine est le « grand tokamak » d'exemple de PROCESS (base `references/large_tokamak_rr10_IN.DAT`, R0 ≤ 25 m, 400 MWe). Toutes les valeurs viennent de `resultats.csv` / `resultats.jsonl` de cette campagne et de 039 ; les tableaux sont produits par `tables_analyse.py` (dans ce dossier, `python -I tables_analyse.py`). Coûts en m$/kWh de 1990 (colonne `coe_mUSD_kWh_1990`, modèle PROCESS) : seules les variations relatives ont un sens.

**Question.** En 039, le grand tokamak est faisable jusqu'à `hfact` 0,51 (`t_c051`, R0 14,7292 m, coût 1689,19) avec une falaise de coût de +21,67 % depuis 0,52, le boîtier TF (`dr_tf_nose_case`, borne min 0,05 m) et le solénoïde (`dr_cs`, borne min 0,30 m) sur leurs bornes ; `t_c050` s'arrête sans aucun pas. Le plancher de 0,51 et la falaise sont-ils réels, ou dus au pas et aux bornes du bobinage ?

## Résultat brut : 37 faisables sur 44
- **Contrôles identiques à 039 au bit près** : les 32 configurations communes (`ref_rr06` à `t_c051`) ont R0, coût, Pfus, Pinj et Pnet identiques (`tables_analyse.py`).
- 7 échecs : `u_c050`, `v_c050`, `n_c050`, `nd_c048` (arrêts sans aucun pas, § 3), et `nd_c047`, `nd_c046`, `nd_c045`, descendants d'un échec, donc démarrés à froid depuis la base (R0 8,00000 m, Pnet 96,2 MWe) : **non informatifs**.

## 1. La falaise de coût de 0,51 venait de la borne `dr_cs` min, pas de la physique

| config | départ | bornes relâchées | `hfact` | R0 (m) | ΔR0 vs `t_c051` | coût | Δcoût vs `t_c051` | capex | `dr_tf_nose_case` (m) | `dr_cs` (m) | `c_tf_turn` (kA) | `dr_tf_wp` (m) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| t_c052 (039) | t_c053 | — | 0,52 | 14,33106 | −2,70 % | 1388,38 | −17,81 % | 27988 | 0,1226 | 0,3000 | 79,73 | 1,4567 |
| t_c051 | t_c052 | — | 0,51 | 14,72919 | 0 | 1689,19 | 0 | 33282 | 0,0500 | 0,3000 | 86,75 | 1,8078 |
| **nd_c051** | t_c051 | boîtier + CS | 0,51 | **14,65592** | **−0,50 %** | **1434,34** | **−15,09 %** | 30270 | 0,4989 | 0,2795 | 81,87 | 0,7814 |
| u_c0505 | t_c051 | — | 0,505 | 14,94485 | +1,46 % | 1865,60 | +10,44 % | 36411 | 0,0500 | 0,3000 | 89,50 | 1,9582 |
| d_c050 | t_c051 | CS seul | 0,50 | 15,02785 | +2,03 % | 1486,63 | −11,99 % | 31716 | 0,5096 | 0,2702 | 86,63 | 0,7606 |
| nd_c050 | nd_c051 | boîtier + CS | 0,50 | 15,02779 | +2,03 % | 1486,50 | −12,00 % | 31713 | 0,5103 | 0,2702 | 86,62 | 0,7605 |
| nd_c049 | nd_c050 | boîtier + CS | **0,49** | **15,42891** | +4,75 % | 1521,74 | −9,91 % | 33022 | 0,5008 | 0,2602 | **90,00** | 0,7350 |

- Avec `dr_cs` min abaissé à 0,20 m (`boundl(16)`), le solveur quitte la branche « paquet TF épais, boîtier mince » de 039 (`dr_tf_wp` 1,81 m, boîtier 0,05 m) pour une branche « paquet mince, boîtier épais » (`dr_tf_wp` 0,78 m, boîtier 0,50 m) avec un solénoïde plus mince que l'ancienne borne (`dr_cs` 0,2795 m, au-dessus de la nouvelle borne de 0,20 m) : à 0,51, **coût −15,09 % et R0 −0,50 %** par rapport à `t_c051`.
- Sur cette branche, la pente redevient régulière : `t_c052` → `nd_c051` coût +3,31 %, R0 +2,27 % (pas précédents de 039 : coût +3,15 à +3,56 %, R0 +2,26 à +2,78 %) ; `nd_c051` → `nd_c050` coût +3,64 %, R0 +2,54 % ; `nd_c050` → `nd_c049` coût +2,37 %, R0 +2,67 %. **La falaise de +21,67 % de 039 est un artefact de la borne `dr_cs` ≥ 0,30 m de la base**, qui force le dimensionnement TF sur la mauvaise branche.
- Le boîtier n'y est pour rien : relâcher seulement sa borne (`n_c050`) ne fait faire aucun pas au solveur (§ 3), et `d_c050` (CS seul) = `nd_c050` (les deux) à R0 +0,0004 %, coût +0,009 % près.
- Sans rien relâcher, la branche de 039 continue de se renchérir : `u_c0505` (pas de 0,005) est faisable à 0,505, coût +10,44 % pour R0 +1,46 %.

## 2. Nouveau plancher : `hfact` 0,49, où le courant par spire TF arrive à sa borne
- Bornes du bobinage relâchées, le grand tokamak est faisable jusqu'à **`hfact` = 0,49** (`nd_c049`, R0 15,4289 m, +85,76 % vs `ref_h` 8,30607 m ; coût 1521,74, +152,11 % vs `ref_h`), Pfus 1988,2 MW, Pnet 400,0 MWe.
- À `nd_c049`, `c_tf_turn` est sur sa **borne max de 90 kA** (90,00 kA ; 86,62 kA à 0,50) ; les autres bornes atteintes sont celles de toute la descente (`hfact` max, q95 min, quench max, `dx_tf_turn_steel` min, `f_a_tf_turn_cable_copper` max, `f_nd_alpha_thermal_electron` min) ; `dr_cs` (0,2602 m) et le boîtier (0,5008 m) sont loin de leurs bornes relâchées (`bornes_atteintes`, `resultats.jsonl`).
- Contraintes saturées inchangées de `t_c051` à `nd_c049` (8 : Psep > PLH, Pnet min, densité de courant BOP du CS, tension de décharge et point chaud du quench TF, Tresca du CS, divertor PsepBt/qAR, boîtier TF). Les marges qui se referment en descendant : densité 0,0613 (0,51) → 0,0191 (0,49) ; τα/τE s'éloigne (0,0194 → 0,0517) ; combustion 0,3416 → 0,5166.

## 3. Les quatre arrêts sans aucun pas : non informatifs
- `u_c050` (depuis `u_c0505`), `v_c050` et `n_c050` (depuis `t_c051`), `nd_c048` (depuis `nd_c049`) s'arrêtent en 9 à 16 s avec `ifail` 5 **sans déplacer aucune variable** (écart relatif max du vecteur solution, hors `hfact`, ≤ 1,1e-16 par rapport au point de départ). Marges négatives : Pnet −7,9e-5 à −1,07e-4 et tension de décharge du quench TF −2,3e-5 à −2,5e-5 seulement.
- C'est le même « coin » que `t_c050` (039) et A-05c3/c5 : au point de départ, de nombreuses contraintes et bornes sont saturées ensemble et le solveur ne trouve pas de direction. Ce n'est **pas une infaisabilité établie** (règle 4) : en 040, la seule façon de passer le coin a été de changer de branche (relâcher `dr_cs`).
- Sous `nd_c048`, la chaîne est perdue (démarrages à froid) : la campagne aurait dû prévoir des départs parallèles depuis le dernier point faisable.

## Conclusion (provisoire)
- À rr 1,0 et 400 MWe, avec un solénoïde central autorisé jusqu'à 0,20 m, le grand tokamak reste faisable jusqu'à **`hfact` = 0,49** (R0 15,43 m, coût ×2,52 de `ref_h`) ; le plancher n'est toujours pas établi (arrêt sans pas à 0,48, `c_tf_turn` max atteint).
- **La falaise de coût de 039 (+21,67 % de 0,52 à 0,51) n'est pas physique** : elle vient de la borne `dr_cs` ≥ 0,30 m de la base, qui pousse les bobines TF sur une branche chère ; sans elle, le coût suit la même pente (+2,4 à +3,6 % par centième de `hfact`). Le relâchement du boîtier TF ne change rien.
- Pour un concepteur : un confinement moitié moindre qu'IPB98 se paie en taille (+86 % de R0 à 0,49), à pente presque constante ; les ruptures de coût vues sous ~0,52 sont des choix de bornes d'ingénierie de la base, à traiter comme des hypothèses et non comme des verrous.
- Continuité de 038-039, pas de limite inattendue ni de désaccord avec une publication : pas de PR.
- Suite (A-05i5, P3) : prix de la borne `dr_cs` sur la chaîne 0,55-0,52 (où elle était déjà active), et descente sous 0,49 avec `c_tf_turn` ≤ 150 kA (comme en 034), avec des départs parallèles pour ne pas perdre la chaîne.
