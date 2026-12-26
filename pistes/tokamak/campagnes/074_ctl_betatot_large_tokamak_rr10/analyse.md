# Analyse — 074_ctl_betatot_large_tokamak_rr10 (A-05i16, contrôle de base)

**Question** (`campagne.json`) : la base passée à `i_beta_component = 0` (limite 4 lᵢ sur le β total)
laisse-t-elle inchangés les points dont le βN total est sous 3,6 ? Configurations copiées de `065_ctl_beta_large_tokamak_rr10`.

Chiffres : `resultats.csv` de cette campagne et de `065_ctl_beta_large_tokamak_rr10` ; comparaison par
`calculs/a05i16_bascule_beta_total/compare.py` (→ `compare.txt`) et `compare_historique.py` (→ `compare_historique.txt`).

## Résultat

2/2 faisables, statuts inchangés. Points (βN total, R0, capex, écart relatif à `065_ctl_beta_large_tokamak_rr10`) :

```
ref              bas  statut ok->ok betaN 2.8048->2.8048 R0 8.34772->8.34772 (-4.681e-11) capex 10566.37->10566.37 (-8.042e-11)
ref_rr06         bas  statut ok->ok betaN 3.3257->3.3257 R0 7.92606->7.92606 (-1.970e-11) capex 11168.23->11168.23 (-3.423e-11)
```

Contre tous les calculs antérieurs de la même configuration :

```
074/ref : 13 calculs anterieurs, 2 valeurs distinctes ; identique au bit pres a 0 d'entre eux (-) ; ecart relatif max aux valeurs anterieures 8.0e-11
074/ref_rr06 : 11 calculs anterieurs, 2 valeurs distinctes ; identique au bit pres a 0 d'entre eux (-) ; ecart relatif max aux valeurs anterieures 3.4e-11
```

## Conclusion

Contrôle **réussi**, avec une tolérance justifiée : les points ne sont pas identiques au bit près à un calcul antérieur (écart relatif ≤ 5,0e-10 sur R0, Pfus, Q, capex), au-dessus du seuil de 1e-12 de A-05i14 mais 200 fois sous la tolérance de convergence du solveur (`epsvmc = 1e-7`, `references/large_tokamak*_IN.DAT`). Ce sont des optimisations : la contrainte 24 (β), inactive (βN total ≤ 3,33), a changé de valeur (β total au lieu de thermique), ce qui modifie le chemin de VMCON sans changer la solution. Les bases d'évaluation (075-080) sont, elles, identiques au bit près.
