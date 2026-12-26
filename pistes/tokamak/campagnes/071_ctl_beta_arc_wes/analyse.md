# Analyse — 071_ctl_beta_arc_wes (A-05i14, contrôle de base)

Question : la base `references/arc_wes_IN.DAT`, qui écrit maintenant `i_beta_norm_max = 1` (valeur par défaut de PROCESS v3.4.2), redonne-t-elle les résultats de la campagne d'origine ?

Comparaison à la campagne d'origine (`calculs/a05i14_controle_beta/compare.txt`) :

- 071_ctl_beta_arc_wes/pub_q7_2 : identique (R0_m 3.3, Pfus_MW 223.06208932505055, Q 6.4448446528502865, capex_MUSD1990 3147.8761478337706)
- 071_ctl_beta_arc_wes/q95_5_6 : identique (R0_m 3.3, Pfus_MW 445.0271139864873, Q 9.297950287675354, capex_MUSD1990 3406.59460284725)

Comparaison à tous les calculs antérieurs de la même configuration (même base, mêmes paramètres, même départ ; `calculs/a05i14_controle_beta/compare_historique.txt`) :

- 071/pub_q7_2 : 1 calculs anterieurs, 1 valeurs distinctes ; identique au bit pres a 1 d'entre eux (055) ; ecart relatif max aux valeurs anterieures 0.0e+00
- 071/q95_5_6 : 1 calculs anterieurs, 1 valeurs distinctes ; identique au bit pres a 1 d'entre eux (055) ; ecart relatif max aux valeurs anterieures 0.0e+00

Conclusion : voir `calculs/a05i14_controle_beta/README.md` (bilan des 16 points). Le changement d'écriture de la base n'a pas d'effet : tout écart est au niveau du bruit de calcul déjà observé avant le changement.
