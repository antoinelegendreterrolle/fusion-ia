# Verrous — 027_iter_profils_piedestal

_A-03 reprise 3 (ITER, mode évaluation, provisoire). Question : la surestimation de 026 (Pfus 598 MW, Q 14,6 contre 400 MW et 10 publiés, scénario inductif 2, IAEA 2002) vient-elle de la forme parabolique des profils ? Ici les profils à piédestal de PROCESS (i_plasma_pedestal 1) sont ajustés à la figure 3a d'arXiv 2408.14404 par campagnes/026_iter_entrees_publiees/ajuste_piedestal.py (Te : rho_ped 0,96, T_ped 3,2 keV, T_sep 1,0 keV, alphat 1,5, tbeta 1,5, écart 0,12 keV ; ne : rho_ped 0,97, n_ped 9,34e19, n_sep 6,53e19, alphan 0,26, mis à l'échelle de <ne> = 10,1e19). Test local (3 configurations) : ped Pfus 464 MW, Q 11,4 ; ped_rr10 (f_p_plasma_core_rad_reduction 1,0 = défaut PROCESS, au lieu de 0,6 dans la base) Pfus 416 MW, Q 9,93. Séries : rayonnement soustrait (rr, rayon de cœur), incertitude de lecture (T_ped, alphat, tbeta, rho_ped, n_ped, alphan), Ti/Te, calage d'Ip (q95), hfact ±5 %, chauffage 50 MW._

Configurations : 21 · faisables : 21 · saturée : marge normalisée < 0.001 · proche : < 0.02

| Contrainte | Saturée (nb configs) | Proche (nb configs) | Part saturée |
|---|---|---|---|
