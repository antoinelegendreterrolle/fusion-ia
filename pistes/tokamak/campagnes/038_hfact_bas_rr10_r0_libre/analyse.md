# Analyse — campagne 038 : plancher de `hfact` à rr 1,0 avec R0 libre (A-05i2)

> **Provisoire** (règle 3 de CLAUDE.md) : la chaîne reproduit SPARC et ITER à ±15 % avec rr 1,0 (A-02/A-05g, A-03), pas encore ARC (A-04) ; la machine est le « grand tokamak » d'exemple de PROCESS. Toutes les valeurs viennent de `resultats.csv` / `resultats.jsonl` de cette campagne, de 037 et de 009 ; les tableaux sont produits par `tables_analyse.py` (dans ce dossier, `python -I tables_analyse.py`). Coûts en m$/kWh de 1990 (colonne `coe_mUSD_kWh_1990`, modèle PROCESS) : seules les variations relatives ont un sens.

**Question.** En 037, `h_c060` (borne de `hfact` 0,60, base `large_tokamak_rr10_IN.DAT`) échouait (`ifail` 5) avec R0 sur sa borne de 12 m. L'échec venait-il de la borne de R0 (outil) ou d'un vrai plancher de confinement ?

## Résultat brut : 29 faisables sur 30
- Seul échec : `r_c050` (`ifail` 5), voir § 3.
- **Contrôles identiques à 037 au bit près** : `ref_rr06` 7,92606 m / 565,114 ; `ref_rr08` 8,09849 / 581,842 ; `ref_h` 8,30607 / 603,607 ; `h_c070` 10,90975 / 859,349 ; `h_c065` 11,42853 / 945,054.
- Relâcher seulement la borne de R0 au point faisable ne déplace pas l'optimum : `r_c065` (R0 ≤ 25 m) 11,42843 m, coût 945,03 (−0,001 % / −0,003 % de `h_c065`).
- Toute la chaîne `r_c*` et `s_c060` reste sur la branche à faible chauffage (Pinj 75,00 à 75,03 MW), comme `h_c070` et `h_c065` (037 § 2).

## 1. L'échec de 037 venait de la borne de R0 : `hfact` 0,60 est faisable

| config | hfact | R0 (m) | ΔR0 vs `ref_h` | coût | Δcoût | Pinj (MW) | Pfus (MW) | Q |
|---|---|---|---|---|---|---|---|---|
| h_c065 | 0,650 | 11,4285 | +37,59 % | 945,05 | +56,57 % | 75,03 | 1763,7 | 22,79 |
| r_c064 | 0,640 | 11,5456 | +39,00 % | 965,39 | +59,94 % | 75,03 | 1770,2 | 22,85 |
| r_c062 | 0,620 | 11,7947 | +42,00 % | 1009,98 | +67,32 % | 75,03 | 1784,3 | 23,00 |
| r_c060 | 0,600 | **12,0763** | +45,39 % | 1061,58 | +75,87 % | 75,00 | 1798,5 | 23,15 |
| s_c060 | 0,600 | 12,0763 | +45,39 % | 1061,62 | +75,88 % | 75,00 | 1798,5 | 23,15 |
| r_c058 | 0,580 | 12,5350 | +50,91 % | 1148,83 | +90,33 % | 75,00 | 1812,5 | 23,30 |
| r_c055 | 0,550 | 13,3447 | +60,66 % | 1256,38 | +108,15 % | 75,00 | 1855,8 | 23,81 |
| r_c050 | 0,500 | 15,1176 (`ifail` 5) | — | — | — | 75,00 | 1742,5 | 22,33 |

- **À `hfact` 0,60, la solution a R0 = 12,0763 m**, juste au-dessus de la borne de 12 m de 037 : l'échec de `h_c060` était bien dû à l'outil (borne de R0 héritée), pas à la physique. Règle 4 appliquée : l'infaisabilité de 037 est levée.
- Le pas direct de 0,05 (`s_c060`, depuis `h_c065`, même pas que `h_c060` de 037) donne le même point que la chaîne par pas de 0,01 (`r_c060`) : R0 +0,00045 %, coût +0,0035 %. Ce n'était donc pas la taille du pas.
- Pente de plus en plus raide : de 0,65 à 0,60, R0 +5,67 % et coût +12,33 % ; de 0,60 à 0,55, R0 +10,50 % et coût +18,35 %. À 0,55, la machine coûte plus du double de `ref_h` (+108,15 %).
- Comparaison à rr 0,6 (009, `c060` : R0 11,61248 m, coût 1032,34) : R0 +3,99 % à 0,60 (+3,66 % à 0,65 face à 11,02550 m). **Attention, branches différentes** : 009 reste à Pinj 200 MW, 038 est à Pinj 75 MW ; l'écart mêle l'effet de rr et celui de la branche.

## 2. Contraintes
- Toujours saturées (29/29 faisables, `verrous.md`) : Pnet min, τα/τE, Tresca du CS, boîtier TF, point chaud et tension de décharge du quench TF, divertor PsepBt/qAR. Bornes atteintes partout : `hfact` max, q95 min, `dx_tf_turn_steel` min.
- La contrainte Psep > PLH devient active à 0,60 et en dessous (`r_c060`, `s_c060`, `r_c058`, `r_c055` ; 4 configurations saturées dans `verrous.md`, `r_c061` proche) : la fenêtre de Psep (entre seuil L-H et limite de divertor) se referme quand le confinement baisse.
- À 0,55 (`r_c055`), le conducteur TF bascule : `c_tf_turn` sur sa borne **min** (au lieu de max), `f_a_tf_turn_cable_copper` et `t_tf_superconductor_quench` max ; 9 contraintes actives au lieu de 12 à 0,60 (la densité n'est plus saturée).

## 3. `r_c050` : échec après un déplacement, infaisabilité non établie
- `ifail` 5 à R0 15,1176 m (le solveur a bougé de +13,3 % depuis `r_c055`) : Pnet violée de −27,44 % (290,2 MWe), divertor de −24,12 %, densité de −0,21 %. Bornes atteintes : `dr_cs` min, `c_tf_turn` max, quench max, en plus des habituelles.
- Pas de conclusion d'infaisabilité (règle 4) : le pas de 0,05 depuis 0,55 est grand pour une région où la pente double. → campagne 039 (A-05i3), pas de 0,01 de 0,54 à 0,50.

## Conclusion (provisoire)
- Le plancher de `hfact` n'est pas à 0,60 : à rr 1,0 le grand tokamak de 400 MWe (Pnet de `ref_h` : 400,0 MWe) reste faisable jusqu'à **0,55** (R0 13,34 m, coût ×2,08 de `ref_h`), avec R0 libre. L'échec de 037 venait de la borne de R0.
- Le prix d'un confinement dégradé croît vite sous 0,65 ; à ces niveaux la contrainte Psep > PLH entre en jeu, ce qui rejoint le verrou « fenêtre de Psep » des campagnes 030-034.
- Pas de désaccord avec une publication, pas de limite inattendue : pas de PR.
