# Analyse — 078_ctl_betatot_iter_pub (A-05i16, contrôle de base)

**Question** (`campagne.json`) : la base passée à `i_beta_component = 0` (limite 4 lᵢ sur le β total)
laisse-t-elle inchangés les points dont le βN total est sous 3,6 ? Configurations copiées de `069_ctl_beta_iter_pub`.

Chiffres : `resultats.csv` de cette campagne et de `069_ctl_beta_iter_pub` ; comparaison par
`calculs/a05i16_bascule_beta_total/compare.py` (→ `compare.txt`) et `compare_historique.py` (→ `compare_historique.txt`).

## Résultat

2/2 faisables, statuts inchangés. Points (βN total, R0, capex, écart relatif à `069_ctl_beta_iter_pub`) :

```
rr10             bas  statut ok->ok betaN 1.7109->1.7109 R0 6.20000->6.20000 (+0.000e+00) capex 7285.91->7285.91 (+0.000e+00)
rr10_at13        bas  statut ok->ok betaN 1.6767->1.6767 R0 6.20000->6.20000 (+0.000e+00) capex 7268.00->7268.00 (+0.000e+00)
```

Contre tous les calculs antérieurs de la même configuration :

```
078/rr10 : 3 calculs anterieurs, 2 valeurs distinctes ; identique au bit pres a 2 d'entre eux (028, 069) ; ecart relatif max aux valeurs anterieures 1.4e-15
078/rr10_at13 : 2 calculs anterieurs, 1 valeurs distinctes ; identique au bit pres a 2 d'entre eux (028, 069) ; ecart relatif max aux valeurs anterieures 0.0e+00
```

## Conclusion

Contrôle **réussi** au critère de A-05i14 : chaque point est identique au bit près à au moins un calcul antérieur de la même configuration (écart ≤ 1,4e-15 sinon). La reproduction n'est pas touchée par la bascule (βN total ≤ 3,565, contrainte inactive ou mode évaluation).
