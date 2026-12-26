# Analyse — 067_ctl_beta_sparc_rr10 (A-05i14, contrôle de base)

Question : la base `references/sparc_rr10_IN.DAT`, qui écrit maintenant `i_beta_norm_max = 1` (valeur par défaut de PROCESS v3.4.2), redonne-t-elle les résultats de la campagne d'origine ?

Comparaison à la campagne d'origine (`calculs/a05i14_controle_beta/compare.txt`) :

- 067_ctl_beta_sparc_rr10/base : identique (R0_m 1.85, Pfus_MW 136.2755212740203, Q 10.369331376186228, capex_MUSD1990 2185.4315570348344)
- 067_ctl_beta_sparc_rr10/q3_44 : identique (R0_m 1.85, Pfus_MW 129.16322270710458, Q 9.815139694488156, capex_MUSD1990 2178.579930190272)

Comparaison à tous les calculs antérieurs de la même configuration (même base, mêmes paramètres, même départ ; `calculs/a05i14_controle_beta/compare_historique.txt`) :

- 067/base : 1 calculs anterieurs, 1 valeurs distinctes ; identique au bit pres a 1 d'entre eux (036) ; ecart relatif max aux valeurs anterieures 0.0e+00
- 067/q3_44 : 1 calculs anterieurs, 1 valeurs distinctes ; identique au bit pres a 1 d'entre eux (036) ; ecart relatif max aux valeurs anterieures 0.0e+00

Conclusion : voir `calculs/a05i14_controle_beta/README.md` (bilan des 16 points). Le changement d'écriture de la base n'a pas d'effet : tout écart est au niveau du bruit de calcul déjà observé avant le changement.
