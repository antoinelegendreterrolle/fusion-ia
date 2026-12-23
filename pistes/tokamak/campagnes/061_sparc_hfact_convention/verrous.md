# Verrous — 061_sparc_hfact_convention

_A-02e. A-02d (calculs/a02d_convention_popcon/conventions_q.txt, provisoire) predit a la main qu'en convention coherente (W integre sur les profils, densite ligne dans IPB98, comme PROCESS) le point publie de SPARC (Creely 2020, doi:10.1017/S0022377820001257 : Pfus 140 MW, Q 11) demande H98 1,082 avec alphan 0,33 et 1,057 avec alphan 0,43 (P_RF 11,1 MW), parce que le POPCON publie calcule W ~ <n><T> (Body, Hasse & Creely 2023, arXiv:2311.05016). Question : a quel hfact PROCESS redonne-t-il Pfus 140 MW et Q 11 au calage d'Ip (q95 3,44, rr 1,0 comme 057), et l'ecart a la prediction est-il < 0,02 ? Balayage hfact 1,00 a 1,15 par 0,025 pour alphan 0,33 et 0,43 ; controles an33/an43 hfact 1,00 = 057 (an33_q3_44, an43_q3_44). Variantes fni 0,25 a hfact 1,10 et 1,15 : secours si la CD divise par zero quand le bootstrap depasse fni 0,2 (060). Mode evaluation._

Configurations : 18 · faisables : 13 · saturée : marge normalisée < 0.001 · proche : < 0.02

| Contrainte | Saturée (nb configs) | Proche (nb configs) | Part saturée |
|---|---|---|---|

## Configurations sans solution faisable

- an33_h1125
- an33_h1150
- an43_h1100
- an43_h1125
- an43_h1150
