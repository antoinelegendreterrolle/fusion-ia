# Analyse — 066_ctl_beta_sparc (A-05i14, contrôle de base)

Question : la base `references/sparc_IN.DAT`, qui écrit maintenant `i_beta_norm_max = 1` (valeur par défaut de PROCESS v3.4.2), redonne-t-elle les résultats de la campagne d'origine ?

Comparaison à la campagne d'origine (`calculs/a05i14_controle_beta/compare.txt`) :

- 066_ctl_beta_sparc/ctrl_rr1_an33_h1050 : identique (R0_m 1.85, Pfus_MW 133.29822623290056, Q 10.157799421639222, capex_MUSD1990 2182.430419258338)
- 066_ctl_beta_sparc/rr0_an33_h1000 : identique (R0_m 1.85, Pfus_MW 142.94097695300323, Q 11.224879637747952, capex_MUSD1990 2187.3016319461253)

Comparaison à tous les calculs antérieurs de la même configuration (même base, mêmes paramètres, même départ ; `calculs/a05i14_controle_beta/compare_historique.txt`) :

- 066/rr0_an33_h1000 : 1 calculs anterieurs, 1 valeurs distinctes ; identique au bit pres a 1 d'entre eux (063) ; ecart relatif max aux valeurs anterieures 0.0e+00
- 066/ctrl_rr1_an33_h1050 : 2 calculs anterieurs, 1 valeurs distinctes ; identique au bit pres a 2 d'entre eux (061, 063) ; ecart relatif max aux valeurs anterieures 0.0e+00

Conclusion : voir `calculs/a05i14_controle_beta/README.md` (bilan des 16 points). Le changement d'écriture de la base n'a pas d'effet : tout écart est au niveau du bruit de calcul déjà observé avant le changement.
