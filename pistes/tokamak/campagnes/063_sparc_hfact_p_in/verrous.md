# Verrous — 063_sparc_hfact_p_in

_A-02g, question 2. La loi d'echelle IPB98 doit-elle recevoir P_in ou P_in - P_rad ? A-02d (calculs/a02d_convention_popcon/variante_p_in.txt) predit a la main H98 1,10 au point publie de SPARC (Creely 2020, doi:10.1017/S0022377820001257 : Pfus 140 MW, Q 11) avec P_in - P_rad, et 0,985 avec P_in (convention de cfsPOPCON actuel, arXiv:2311.05016). La campagne 061 (rr 1,0, rayonnement de coeur retire de P_loss) trouve hfact 1,042-1,068. Question : avec f_p_plasma_core_rad_reduction 0 (aucun rayonnement retire, P_loss = P_in), quel hfact PROCESS redonne-t-il Pfus 140 MW et Q 11 aux piquages publies (alphan 0,33 et 0,43, q95 3,44), et le rapport hfact(rr 0)/hfact(rr 1) vaut-il ~0,985/1,10 = 0,895 comme le predit le modele a la main ? Balayage hfact 0,875 a 1,050 par 0,025 a rr 0 ; controles rr 1,0 hfact 1,050 = 061 (an33_h1050, an43_h1050) au bit pres. Mode evaluation._

Configurations : 18 · faisables : 15 · saturée : marge normalisée < 0.001 · proche : < 0.02

| Contrainte | Saturée (nb configs) | Proche (nb configs) | Part saturée |
|---|---|---|---|

## Configurations sans solution faisable

- rr0_an33_h1050
- rr0_an43_h1025
- rr0_an43_h1050
