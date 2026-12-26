# Analyse — 080_ctl_betatot_arc_wes (A-05i16, contrôle de base)

**Question** (`campagne.json`) : la base passée à `i_beta_component = 0` (limite 4 lᵢ sur le β total)
laisse-t-elle inchangés les points dont le βN total est sous 3,6 ? Configurations copiées de `071_ctl_beta_arc_wes`.

Chiffres : `resultats.csv` de cette campagne et de `071_ctl_beta_arc_wes` ; comparaison par
`calculs/a05i16_bascule_beta_total/compare.py` (→ `compare.txt`) et `compare_historique.py` (→ `compare_historique.txt`).

## Résultat

2/2 faisables, statuts inchangés. Points (βN total, R0, capex, écart relatif à `071_ctl_beta_arc_wes`) :

```
pub_q7_2         bas  statut ok->ok betaN 2.2954->2.2954 R0 3.30000->3.30000 (+0.000e+00) capex 3147.88->3147.88 (+0.000e+00)
q95_5_6          bas  statut ok->ok betaN 2.7999->2.7999 R0 3.30000->3.30000 (+0.000e+00) capex 3406.59->3406.59 (+0.000e+00)
```

Contre tous les calculs antérieurs de la même configuration :

```
080/pub_q7_2 : 2 calculs anterieurs, 1 valeurs distinctes ; identique au bit pres a 2 d'entre eux (055, 071) ; ecart relatif max aux valeurs anterieures 0.0e+00
080/q95_5_6 : 2 calculs anterieurs, 1 valeurs distinctes ; identique au bit pres a 2 d'entre eux (055, 071) ; ecart relatif max aux valeurs anterieures 0.0e+00
```

## Conclusion

Contrôle **réussi** au critère de A-05i14 : chaque point est identique au bit près à au moins un calcul antérieur de la même configuration (écart ≤ 1,4e-15 sinon). La reproduction n'est pas touchée par la bascule (βN total ≤ 3,565, contrainte inactive ou mode évaluation).
