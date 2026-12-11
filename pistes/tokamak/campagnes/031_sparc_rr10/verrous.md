# Verrous — 031_sparc_rr10

_A-05g (SPARC avec rr 1,0). Question : la reproduction 0D de SPARC (A-02 : Pfus 147,8 MW, +5,6 % ; Q 11,88, +8,0 % au point de calage q95 = 3,44, rr 0,6 hérité) tient-elle avec f_p_plasma_core_rad_reduction = 1,0 ? Creely 2020 définit P_loss sans aucun rayonnement (fraction retirée = 1) ; bilan publié (verif_bilan_sparc.py) : chauffage 40,82 MW - W/tau_E 27,44 MW = 13,4 MW retirés, P_sep publié 28,96 MW. Mode évaluation (pas de depart_de). rr 0,6 (contrôle = 006), 0,8, 1,0 à q95 3,44 et 3,4 ; q95 3,3 et 3,5 à rr 1,0 (sensibilité au calage d'Ip). À lire : Pfus, Q, Ip, Te, tauE, Prad, Prad_coeur_soustrait, Ploss, W comparés à 140 MW, 11, 8,7 MA, 7,3 keV, 0,77 s, ~13 MW retirés, W ~21 MJ._

Configurations : 8 · faisables : 8 · saturée : marge normalisée < 0.001 · proche : < 0.02

| Contrainte | Saturée (nb configs) | Proche (nb configs) | Part saturée |
|---|---|---|---|
