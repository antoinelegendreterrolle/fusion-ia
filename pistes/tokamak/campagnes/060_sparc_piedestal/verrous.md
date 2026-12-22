# Verrous — 060_sparc_piedestal

_A-02c, question 2. Le calcul a la main (calculs/a02c_sparc_portee/profils_piedestal.txt) montre qu'a <T> 7,3 keV volumique, nu_ni 1,33 et nu_Te 2,5 publies (Creely 2020, doi:10.1017/S0022377820001257), 485 formes a piedestal regulieres (forme PROCESS) donnent a la fois H98 = 1 +-5 % (P_loss = W/tau_E, 0,7 a 4,6 MW de rayonnement de coeur) et Pfus 140 MW +-5 %. Question : avec ces formes (6 choisies par choix_060.py : rho_ped 0,90 / 0,94, T_ped 1,5 a 3,7 keV), PROCESS, qui calcule lui-meme <T> par le bilan de puissance, retrouve-t-il Pfus 140 MW et Q 11 au calage d'Ip (q95 3,44, Ip 8,705 MA) ? Est-il toujours 11-13 % plus froid et tau_E +15 % (campagne 057) ? q95 3,3 = sensibilite au calage. Controle ctrl_an33_q3_44 = 057/an33_q3_44 (parabolique, alphan 0,33). f_c_plasma_non_inductive 0,25 et 0,30 au lieu de 0,2 pour les formes a piedestal (sinon bootstrap > 0,2 et division par zero dans le bloc de CD, test local ; 0,4 ajoutait 10 MW de CD) : effet mesure par ctrl_an33_q3_44_fni25/30 ; lire Pinj et corriger Q (garder la plus petite fni qui converge). rr 1,0, mode evaluation, i_nd_plasma_pedestal_separatrix 0 (densites absolues, comme 027). Limite : PROCESS n'a qu'un profil de densite (forme ionique nu 1,33 ici). A lire : Pfus, Q, Te, tauE, W, Ploss, H98, ne0/<ne>, te0/<te>._

Configurations : 27 · faisables : 27 · saturée : marge normalisée < 0.001 · proche : < 0.02

| Contrainte | Saturée (nb configs) | Proche (nb configs) | Part saturée |
|---|---|---|---|
