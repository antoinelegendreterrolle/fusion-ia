# Analyse — 070_ctl_beta_arc (A-05i14, contrôle de base)

Question : la base `references/arc_IN.DAT`, qui écrit maintenant `i_beta_norm_max = 1` (valeur par défaut de PROCESS v3.4.2), redonne-t-elle les résultats de la campagne d'origine ?

Comparaison à la campagne d'origine (`calculs/a05i14_controle_beta/compare.txt`) :

- 070_ctl_beta_arc/aj_h1_80 : identique (R0_m 3.3, Pfus_MW 438.51442347756, Q 9.723535471767002, capex_MUSD1990 3386.0820123690714)
- 070_ctl_beta_arc/ctl_h1_80 : identique (R0_m 3.3, Pfus_MW 418.04331101692367, Q 11.273393410111526, capex_MUSD1990 3325.4931334133594)

Comparaison à tous les calculs antérieurs de la même configuration (même base, mêmes paramètres, même départ ; `calculs/a05i14_controle_beta/compare_historique.txt`) :

- 070/ctl_h1_80 : 2 calculs anterieurs, 1 valeurs distinctes ; identique au bit pres a 2 d'entre eux (049, 052) ; ecart relatif max aux valeurs anterieures 0.0e+00
- 070/aj_h1_80 : 1 calculs anterieurs, 1 valeurs distinctes ; identique au bit pres a 1 d'entre eux (052) ; ecart relatif max aux valeurs anterieures 0.0e+00

Conclusion : voir `calculs/a05i14_controle_beta/README.md` (bilan des 16 points). Le changement d'écriture de la base n'a pas d'effet : tout écart est au niveau du bruit de calcul déjà observé avant le changement.
