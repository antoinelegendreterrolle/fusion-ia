# Analyse — 064_ctl_beta_large_tokamak (A-05i14, contrôle de base)

Question : la base `references/large_tokamak_IN.DAT`, qui écrit maintenant `i_beta_norm_max = 1` (valeur par défaut de PROCESS v3.4.2), redonne-t-elle les résultats de la campagne d'origine ?

Comparaison à la campagne d'origine (`calculs/a05i14_controle_beta/compare.txt`) :

- 064_ctl_beta_large_tokamak/p400 : DIFFERENT statut ok->ok ; R0_m 7.926059466159953 -> 7.92605946615999 ; Pfus_MW 2142.9717327324797 -> 2142.9717327324834 ; capex_MUSD1990 11168.226535639176 -> 11168.226535639282 ; coe_mUSD_kWh_1990 565.113884244791 -> 565.1138842447957 ; betaN 3.3257098624121424 -> 3.3257098624121375
- 064_ctl_beta_large_tokamak/p400_rr08 : DIFFERENT statut ok->ok ; R0_m 8.098488472180218 -> 8.098488472180211 ; Pfus_MW 2149.1300002230505 -> 2149.1300002230455 ; Q 10.71076009970556 -> 10.710760099705528 ; capex_MUSD1990 11497.980856708304 -> 11497.980856708291 ; coe_mUSD_kWh_1990 581.8422943127474 -> 581.84229431275 ; betaN 3.150982651844031 -> 3.1509826518440325

Comparaison à tous les calculs antérieurs de la même configuration (même base, mêmes paramètres, même départ ; `calculs/a05i14_controle_beta/compare_historique.txt`) :

- 064/p400 : 8 calculs anterieurs, 2 valeurs distinctes ; identique au bit pres a 6 d'entre eux (021, 022, 023, 029, 030, 032) ; ecart relatif max aux valeurs anterieures 9.4e-15
- 064/p400_rr08 : 5 calculs anterieurs, 2 valeurs distinctes ; identique au bit pres a 3 d'entre eux (029, 030, 032) ; ecart relatif max aux valeurs anterieures 3.0e-15

Conclusion : voir `calculs/a05i14_controle_beta/README.md` (bilan des 16 points). Le changement d'écriture de la base n'a pas d'effet : tout écart est au niveau du bruit de calcul déjà observé avant le changement.
