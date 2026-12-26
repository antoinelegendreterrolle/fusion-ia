# Analyse — 068_ctl_beta_iter (A-05i14, contrôle de base)

Question : la base `references/iter_IN.DAT`, qui écrit maintenant `i_beta_norm_max = 1` (valeur par défaut de PROCESS v3.4.2), redonne-t-elle les résultats de la campagne d'origine ?

Comparaison à la campagne d'origine (`calculs/a05i14_controle_beta/compare.txt`) :

- 068_ctl_beta_iter/q95_2_8 : DIFFERENT statut ok->ok ; Pfus_MW 687.6468920437342 -> 687.6468920437343 ; Q 13.132453336675185 -> 13.132453336675187 ; coe_mUSD_kWh_1990 1655.6128664664827 -> 1655.6128664664814
- 068_ctl_beta_iter/ref : DIFFERENT statut ok->ok ; coe_mUSD_kWh_1990 1963.6774833849709 -> 1963.6774833849727

Comparaison à tous les calculs antérieurs de la même configuration (même base, mêmes paramètres, même départ ; `calculs/a05i14_controle_beta/compare_historique.txt`) :

- 068/ref : 1 calculs anterieurs, 1 valeurs distinctes ; identique au bit pres a 1 d'entre eux (012) ; ecart relatif max aux valeurs anterieures 0.0e+00
- 068/q95_2_8 : 1 calculs anterieurs, 1 valeurs distinctes ; identique au bit pres a 0 d'entre eux (-) ; ecart relatif max aux valeurs anterieures 1.7e-16

Conclusion : voir `calculs/a05i14_controle_beta/README.md` (bilan des 16 points). Le changement d'écriture de la base n'a pas d'effet : tout écart est au niveau du bruit de calcul déjà observé avant le changement.
