# Analyse — 075_ctl_betatot_sparc (A-05i16, contrôle de base)

**Question** (`campagne.json`) : la base passée à `i_beta_component = 0` (limite 4 lᵢ sur le β total)
laisse-t-elle inchangés les points dont le βN total est sous 3,6 ? Configurations copiées de `066_ctl_beta_sparc`.

Chiffres : `resultats.csv` de cette campagne et de `066_ctl_beta_sparc` ; comparaison par
`calculs/a05i16_bascule_beta_total/compare.py` (→ `compare.txt`) et `compare_historique.py` (→ `compare_historique.txt`).

## Résultat

2/2 faisables, statuts inchangés. Points (βN total, R0, capex, écart relatif à `066_ctl_beta_sparc`) :

```
ctrl_rr1_an33_h1050 bas  statut ok->ok betaN 1.0968->1.0968 R0 1.85000->1.85000 (+0.000e+00) capex 2182.43->2182.43 (+0.000e+00)
rr0_an33_h1000   bas  statut ok->ok betaN 1.1419->1.1419 R0 1.85000->1.85000 (+0.000e+00) capex 2187.30->2187.30 (+0.000e+00)
```

Contre tous les calculs antérieurs de la même configuration :

```
075/rr0_an33_h1000 : 2 calculs anterieurs, 1 valeurs distinctes ; identique au bit pres a 2 d'entre eux (063, 066) ; ecart relatif max aux valeurs anterieures 0.0e+00
075/ctrl_rr1_an33_h1050 : 3 calculs anterieurs, 1 valeurs distinctes ; identique au bit pres a 3 d'entre eux (061, 063, 066) ; ecart relatif max aux valeurs anterieures 0.0e+00
```

## Conclusion

Contrôle **réussi** au critère de A-05i14 : chaque point est identique au bit près à au moins un calcul antérieur de la même configuration (écart ≤ 1,4e-15 sinon). La reproduction n'est pas touchée par la bascule (βN total ≤ 3,565, contrainte inactive ou mode évaluation).
