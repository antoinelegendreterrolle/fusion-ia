# Analyse — 077_ctl_betatot_iter (A-05i16, contrôle de base)

**Question** (`campagne.json`) : la base passée à `i_beta_component = 0` (limite 4 lᵢ sur le β total)
laisse-t-elle inchangés les points dont le βN total est sous 3,6 ? Configurations copiées de `068_ctl_beta_iter`.

Chiffres : `resultats.csv` de cette campagne et de `068_ctl_beta_iter` ; comparaison par
`calculs/a05i16_bascule_beta_total/compare.py` (→ `compare.txt`) et `compare_historique.py` (→ `compare_historique.txt`).

## Résultat

2/2 faisables, statuts inchangés. Points (βN total, R0, capex, écart relatif à `068_ctl_beta_iter`) :

```
q95_2_8          bas  statut ok->ok betaN 2.0939->2.0939 R0 6.20000->6.20000 (+0.000e+00) capex 7459.17->7459.17 (+0.000e+00)
ref              bas  statut ok->ok betaN 2.0621->2.0621 R0 6.20000->6.20000 (+0.000e+00) capex 7428.40->7428.40 (+0.000e+00)
```

Contre tous les calculs antérieurs de la même configuration :

```
077/ref : 2 calculs anterieurs, 1 valeurs distinctes ; identique au bit pres a 2 d'entre eux (012, 068) ; ecart relatif max aux valeurs anterieures 0.0e+00
077/q95_2_8 : 2 calculs anterieurs, 2 valeurs distinctes ; identique au bit pres a 1 d'entre eux (068) ; ecart relatif max aux valeurs anterieures 1.7e-16
```

## Conclusion

Contrôle **réussi** au critère de A-05i14 : chaque point est identique au bit près à au moins un calcul antérieur de la même configuration (écart ≤ 1,4e-15 sinon). La reproduction n'est pas touchée par la bascule (βN total ≤ 3,565, contrainte inactive ou mode évaluation).
