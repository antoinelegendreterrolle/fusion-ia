"""A-04, point 1 de la PR #1 : d'ou vient le tauE publie d'ARC (0,64 s) ?
Calcul a la main, sans simulation. Donnees : Sorbom et al. 2015, tableau 1 (arXiv:1409.3540,
02DesignOverview.tex). Hypothese testee : tauE = <p>V / P_heat (sans le facteur 3/2 de W = 3/2 <p>V).
Lancer : python3 -I tau_e_publie.py > tau_e_publie.txt"""
import math

MU0 = 4e-7 * math.pi
R, A, B0, IP, KAP, V = 3.3, 1.13, 9.2, 7.8, 1.84, 141.0   # tableau 1
BETA_N, BETA_T_TAB, Q95 = 2.59, 1.9, 7.2                  # tableau 1 (betaT en %)
PF, PLH, PIC = 525.0, 25.0, 13.6                          # MW, tableau 1
H89, H98, TAU_PUB = 2.8, 1.8, 0.64
PA = PF / 5

print("Hypothese : tauE publie = <p>V / P_heat (facteur 3/2 de W = 3/2 <p>V omis)")
for lab, bt in [("betaT du tableau (1,9 %)", BETA_T_TAB), ("betaT deduit de betaN 2,59", BETA_N * IP / (A * B0))]:
    p = bt / 100 * B0**2 / (2 * MU0)
    pv = p * V / 1e6
    w = 1.5 * pv
    print(f"{lab} : betaT {bt:.3f} %, <p> {p/1e3:.0f} kPa, <p>V {pv:.1f} MJ, W = 3/2 <p>V {w:.1f} MJ")
    for plab, pw in [("P_alpha + P_LH + P_IC", PA + PLH + PIC), ("P_alpha + P_LH", PA + PLH)]:
        print(f"   {plab:22s} {pw:6.1f} MW : W/P = {w/pw:.3f} s ; <p>V/P = {pv/pw:.3f} s (publie {TAU_PUB} s)")

# ITER89-P : coefficients de memoire [a verifier] (Yushmanov et al., Nucl. Fusion 30 (1990) 1999)
tau89 = 0.048 * 2.5**0.5 * IP**0.85 * R**1.2 * A**0.3 * KAP**0.5 * 1.3**0.1 * B0**0.2 * (PA + PLH + PIC) ** -0.5
print(f"ITER89-P a 143,6 MW : tau89 = {tau89:.3f} s ; H89 2,8 -> tauE = {H89*tau89:.3f} s ; H89(0,64 s) = {TAU_PUB/tau89:.2f}")
print(f"Gain G = betaN H / q95^2 : G89 = {BETA_N*H89/Q95**2:.3f} (publie 0,14) ; G98 = {BETA_N*H98/Q95**2:.3f} (publie 0,08) ;"
      f" H98 qui donne G98 0,08 : {0.08*Q95**2/BETA_N:.2f}")
