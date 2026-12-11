"""Bilan de puissance publié de SPARC (A-05g) : quelle part du rayonnement la publication
retire-t-elle de la puissance de perte ? Même démarche que
../027_iter_profils_piedestal/verif_bilan_puissance.py pour ITER.

Source : Creely et al., J. Plasma Phys. 86, 865860502 (2020), doi:10.1017/S0022377820001257,
tableau 2 (H-mode pleine performance) et texte du § 4 (lus le 2026-12-11 sur cambridge.org) :
  Pfus 140 MW, P_RF 11,1 MW, P_ohm 1,7 MW, tau_E 0,77 s, <Te> = <Ti> = 7,3 keV,
  <ne> 3,1e20, <ni> 2,7e20 m^-3, P_sep*B0/R0 = 191 MW T/m ; tableau 1 : R0 1,85 m, a 0,57 m,
  B0 12,2 T ; texte : kappa_a = 1,75 ; « P_loss is the power lost through the separatrix via
  plasma transport (this term does not include radiated power) » (définition de tau_E).
Le volume n'est pas publié : V = 2 pi R0 * pi a^2 kappa_a (section elliptique, triangularité
négligée) par défaut ; on peut passer le V de PROCESS en argument (colonne V_m3 de 031).

Usage : python -I verif_bilan_sparc.py [V_m3]
"""
import math
import sys

E = 1.602176634e-19
PFUS, PRF, POHM, TAUE = 140.0, 11.1, 1.7, 0.77
TE = TI = 7.3e3  # eV
NE, NI = 3.1e20, 2.7e20
R0, A, B0, KAPPA_A = 1.85, 0.57, 12.2, 1.75
PSEP_B_R = 191.0
F_ALPHA = 3.52 / 17.59  # part alpha de l'énergie D-T

v_ellipse = 2 * math.pi * R0 * math.pi * A**2 * KAPPA_A
v = float(sys.argv[1]) if len(sys.argv) > 1 else v_ellipse
palpha = F_ALPHA * PFUS
pchauff = palpha + PRF + POHM
w = 1.5 * E * (NE * TE + NI * TI) * v  # J, énergie thermique (alphas rapides négligés)
ploss = w / TAUE / 1e6
psep = PSEP_B_R * R0 / B0
print(f"V = {v:.2f} m3 (ellipse : {v_ellipse:.2f})")
print(f"P_alpha = {palpha:.2f} MW ; chauffage total = {pchauff:.2f} MW")
print(f"W_th = {w/1e6:.2f} MJ ; W/tau_E = {ploss:.2f} MW")
print(f"retiré de la perte (chauffage - W/tau_E) = {pchauff - ploss:.2f} MW")
print(f"P_sep publié (191 x R0/B0) = {psep:.2f} MW ; chauffage - P_sep = {pchauff - psep:.2f} MW")
print("La publication définit P_loss sans aucun rayonnement : fraction retirée = 1 par définition ;")
print("le bilan ci-dessus donne l'ordre de grandeur du rayonnement retiré.")
for dv in (0.95, 1.05):
    print(f"  V x {dv} : retiré {pchauff - 1.5*E*(NE*TE+NI*TI)*v*dv/TAUE/1e6:.2f} MW")
