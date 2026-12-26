# Analyse — 069_ctl_beta_iter_pub (A-05i14, contrôle de base)

Question : la base `references/iter_pub_IN.DAT`, qui écrit maintenant `i_beta_norm_max = 1` (valeur par défaut de PROCESS v3.4.2), redonne-t-elle les résultats de la campagne d'origine ?

Comparaison à la campagne d'origine (`calculs/a05i14_controle_beta/compare.txt`) :

- 069_ctl_beta_iter_pub/rr10 : identique (R0_m 6.2, Pfus_MW 415.6927954985158, Q 9.927448166565506, capex_MUSD1990 7285.912026743277)
- 069_ctl_beta_iter_pub/rr10_at13 : identique (R0_m 6.2, Pfus_MW 384.1595556991245, Q 9.159507001769349, capex_MUSD1990 7268.000810794676)

Comparaison à tous les calculs antérieurs de la même configuration (même base, mêmes paramètres, même départ ; `calculs/a05i14_controle_beta/compare_historique.txt`) :

- 069/rr10 : 2 calculs anterieurs, 2 valeurs distinctes ; identique au bit pres a 1 d'entre eux (028) ; ecart relatif max aux valeurs anterieures 1.4e-15
- 069/rr10_at13 : 1 calculs anterieurs, 1 valeurs distinctes ; identique au bit pres a 1 d'entre eux (028) ; ecart relatif max aux valeurs anterieures 0.0e+00

Conclusion : voir `calculs/a05i14_controle_beta/README.md` (bilan des 16 points). Le changement d'écriture de la base n'a pas d'effet : tout écart est au niveau du bruit de calcul déjà observé avant le changement.
