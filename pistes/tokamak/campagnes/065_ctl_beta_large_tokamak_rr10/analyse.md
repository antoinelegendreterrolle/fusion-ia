# Analyse — 065_ctl_beta_large_tokamak_rr10 (A-05i14, contrôle de base)

Question : la base `references/large_tokamak_rr10_IN.DAT`, qui écrit maintenant `i_beta_norm_max = 1` (valeur par défaut de PROCESS v3.4.2), redonne-t-elle les résultats de la campagne d'origine ?

Comparaison à la campagne d'origine (`calculs/a05i14_controle_beta/compare.txt`) :

- 065_ctl_beta_large_tokamak_rr10/ref : DIFFERENT statut ok->ok ; R0_m 8.347724027103178 -> 8.347724027103258 ; Pfus_MW 1624.8961876141257 -> 1624.896187614121 ; Q 21.391337112931907 -> 21.391337112936604 ; capex_MUSD1990 10566.369257628878 -> 10566.369257628901 ; coe_mUSD_kWh_1990 535.5196284286498 -> 535.5196284286185
- 065_ctl_beta_large_tokamak_rr10/ref_rr06 : DIFFERENT statut ok->ok ; R0_m 7.926059464884246 -> 7.926059464884241 ; Pfus_MW 2142.971732552439 -> 2142.9717325524352 ; Q 10.683878540172868 -> 10.683878540172865 ; capex_MUSD1990 11168.226532582139 -> 11168.226532582117 ; coe_mUSD_kWh_1990 565.1138841315179 -> 565.1138841315176 ; betaN 3.325709862743301 -> 3.3257098627433024

Comparaison à tous les calculs antérieurs de la même configuration (même base, mêmes paramètres, même départ ; `calculs/a05i14_controle_beta/compare_historique.txt`) :

- 065/ref : 11 calculs anterieurs, 2 valeurs distinctes ; identique au bit pres a 7 d'entre eux (035, 037, 042, 043, 044, 048, 058) ; ecart relatif max aux valeurs anterieures 2.2e-13
- 065/ref_rr06 : 10 calculs anterieurs, 2 valeurs distinctes ; identique au bit pres a 8 d'entre eux (037, 038, 039, 040, 041, 042, 043, 044) ; ecart relatif max aux valeurs anterieures 2.0e-15

Conclusion : voir `calculs/a05i14_controle_beta/README.md` (bilan des 16 points). Le changement d'écriture de la base n'a pas d'effet : tout écart est au niveau du bruit de calcul déjà observé avant le changement.
