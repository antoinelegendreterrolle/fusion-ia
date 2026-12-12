# Analyse — campagne 036 : contrôle de la base `sparc_rr10_IN.DAT` (A-05h)

> Statut : **contrôle réussi**. Tous les chiffres viennent de `resultats.csv` (5/5 configurations calculées, mode évaluation) et de `../031_sparc_rr10/resultats.csv`.

## Question
La nouvelle base `references/sparc_rr10_IN.DAT` (copie de `sparc_IN.DAT`, seule `f_p_plasma_core_rad_reduction` passe de 0,6 à 1,0) redonne-t-elle les points rr 1,0 de la campagne 031, obtenus avec l'ancienne base et `f_p_plasma_core_rad_reduction` passé en paramètre ?

## Résultat
Comparaison colonne par colonne (toutes les colonnes numériques du csv, de `R0_m` à `W_J`) : **aucune différence, au bit près**, pour les 5 paires.

| 036 | 031 | Pfus (MW) | Q | Ip (MA) |
|---|---|---|---|---|
| `q3_44` (point de calage) | `q3_44_rr10` | 129,163 | 9,8151 | 8,7053 |
| `base` (q95 3,4 de l'entrée) | `q3_4_rr10` | 136,276 | 10,3693 | 8,8078 |
| `q3_4` | `q3_4_rr10` | 136,276 | 10,3693 | 8,8078 |
| `q3_3` | `q3_3_rr10` | 155,188 | 11,8341 | 9,0747 |
| `q3_5` | `q3_5_rr10` | 118,994 | 9,0209 | 8,5561 |

`base` = `q3_4` : la base a bien q95 = 3,4 et le point de calage reste q95 = 3,44 passé en paramètre.

## Conclusion
`sparc_rr10_IN.DAT` est validée : elle remplace l'ancienne base + paramètre `f_p_plasma_core_rad_reduction = 1.0` sans aucun écart. La reproduction de SPARC (A-02, A-05g : Pfus −7,7 %, Q −10,8 % au point de calage, dans la tolérance de 15 %) vaut telle quelle pour la nouvelle base.
