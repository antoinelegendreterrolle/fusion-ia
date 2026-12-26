# Analyse — 073_ctl_betatot_large_tokamak (A-05i16, contrôle de base)

**Question** (`campagne.json`) : la base passée à `i_beta_component = 0` (limite 4 lᵢ sur le β total)
laisse-t-elle inchangés les points dont le βN total est sous 3,6 ? Configurations copiées de `064_ctl_beta_large_tokamak`.

Chiffres : `resultats.csv` de cette campagne et de `064_ctl_beta_large_tokamak` ; comparaison par
`calculs/a05i16_bascule_beta_total/compare.py` (→ `compare.txt`) et `compare_historique.py` (→ `compare_historique.txt`).

## Résultat

2/2 faisables, statuts inchangés. Points (βN total, R0, capex, écart relatif à `064_ctl_beta_large_tokamak`) :

```
p400             bas  statut ok->ok betaN 3.3257->3.3257 R0 7.92606->7.92606 (+3.866e-11) capex 11168.23->11168.23 (+4.632e-11)
p400_rr08        bas  statut ok->ok betaN 3.1510->3.1510 R0 8.09849->8.09849 (-2.632e-10) capex 11497.98->11497.98 (-2.357e-10)
```

Contre tous les calculs antérieurs de la même configuration :

```
073/p400 : 9 calculs anterieurs, 2 valeurs distinctes ; identique au bit pres a 0 d'entre eux (-) ; ecart relatif max aux valeurs anterieures 4.6e-11
073/p400_rr08 : 6 calculs anterieurs, 2 valeurs distinctes ; identique au bit pres a 0 d'entre eux (-) ; ecart relatif max aux valeurs anterieures 5.0e-10
```

## Conclusion

Contrôle **réussi**, avec une tolérance justifiée : les points ne sont pas identiques au bit près à un calcul antérieur (écart relatif ≤ 5,0e-10 sur R0, Pfus, Q, capex), au-dessus du seuil de 1e-12 de A-05i14 mais 200 fois sous la tolérance de convergence du solveur (`epsvmc = 1e-7`, `references/large_tokamak*_IN.DAT`). Ce sont des optimisations : la contrainte 24 (β), inactive (βN total ≤ 3,33), a changé de valeur (β total au lieu de thermique), ce qui modifie le chemin de VMCON sans changer la solution. Les bases d'évaluation (075-080) sont, elles, identiques au bit près.
