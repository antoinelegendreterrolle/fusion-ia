# Analyse — 079_ctl_betatot_arc (A-05i16, contrôle de base)

**Question** (`campagne.json`) : la base passée à `i_beta_component = 0` (limite 4 lᵢ sur le β total)
laisse-t-elle inchangés les points dont le βN total est sous 3,6 ? Configurations copiées de `070_ctl_beta_arc`.

Chiffres : `resultats.csv` de cette campagne et de `070_ctl_beta_arc` ; comparaison par
`calculs/a05i16_bascule_beta_total/compare.py` (→ `compare.txt`) et `compare_historique.py` (→ `compare_historique.txt`).

## Résultat

2/2 faisables, statuts inchangés. Points (βN total, R0, capex, écart relatif à `070_ctl_beta_arc`) :

```
aj_h1_80         bas  statut ok->ok betaN 2.7678->2.7678 R0 3.30000->3.30000 (+0.000e+00) capex 3386.08->3386.08 (+0.000e+00)
ctl_h1_80        bas  statut ok->ok betaN 2.6684->2.6684 R0 3.30000->3.30000 (+0.000e+00) capex 3325.49->3325.49 (+0.000e+00)
```

Contre tous les calculs antérieurs de la même configuration :

```
079/ctl_h1_80 : 3 calculs anterieurs, 1 valeurs distinctes ; identique au bit pres a 3 d'entre eux (049, 052, 070) ; ecart relatif max aux valeurs anterieures 0.0e+00
079/aj_h1_80 : 2 calculs anterieurs, 1 valeurs distinctes ; identique au bit pres a 2 d'entre eux (052, 070) ; ecart relatif max aux valeurs anterieures 0.0e+00
```

## Conclusion

Contrôle **réussi** au critère de A-05i14 : chaque point est identique au bit près à au moins un calcul antérieur de la même configuration (écart ≤ 1,4e-15 sinon). La reproduction n'est pas touchée par la bascule (βN total ≤ 3,565, contrainte inactive ou mode évaluation).
