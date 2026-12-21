"""A-05g2, relecture de la PR #2 (2026-12-21) : H98 et <T> du point publie de SPARC avec les conventions ecrites dans Creely 2020.
Creely et al., J. Plasma Phys. 86, 865860502 (2020), doi:10.1017/S0022377820001257 :
 - eq. (4.1) : IPB98(y,2) avec n_e,19 = densite moyenne LIGNE, P_loss sans rayonnement, kappa_a = S/(pi a^2) ;
 - legende de la fig. 4 : "Temperature and density are the volume-averaged values" ;
 - tableau 2 (H-mode pleine puissance) : tau_E 0,77 s, H98 1,0, <Te>=<Ti> 7,3 keV, <ne> 3,1e20, <ni> 2,7e20,
   nu_Te 2,5, nu_ni 1,33 (pic / moyenne volumique), P_sep B0/R0 191 MW T/m, P_RF 11,1, P_ohm 1,7, Pfus 140 MW.
Profils supposes paraboliques (1-rho^2)^alpha, alpha = nu - 1 (hypothese : la forme n'est pas publiee).
Lancer : python3 -I relecture_creely.py > relecture_creely.txt"""
import math

R0, A, B0, IP, KA, M = 1.85, 0.57, 12.2, 8.7, 1.75, 2.5
EPS = A / R0
KEV = 1.602176634e-16
V = 21.12  # volume de PROCESS (031), m3, comme decomposition.py
TAU, TE, NE, NI = 0.77, 7.3, 3.1e20, 2.7e20
PSEP = 191 * R0 / B0
PHEAT = 140 / 5 + 11.1 + 1.7


def tau98(ip, p, n19):
    return 0.0562 * ip**0.93 * B0**0.15 * p**-0.69 * n19**0.41 * M**0.19 * R0**1.97 * EPS**0.58 * KA**0.78


def ligne_sur_vol(al):  # profil (1-rho^2)^al : moyenne ligne / moyenne volumique
    return math.sqrt(math.pi) * math.gamma(al + 1) / (2 * math.gamma(al + 1.5)) * (1 + al)


def facteur_nT(an, at):  # <nT>/(<n><T>)
    return (1 + an) * (1 + at) / (1 + an + at)


print(f"P_sep publie {PSEP:.2f} MW ; Palpha + P_RF + P_ohm = {PHEAT:.2f} MW")
for lab, an in [("nu_ni 1,33 publie (alpha_n 0,33)", 0.33), ("base PROCESS (alpha_n 0,53)", 0.53)]:
    r = ligne_sur_vol(an)
    nl = NE * r / 1e19
    fnt = facteur_nT(an, 1.5)
    w = 1.5 * (NE + NI) * TE * KEV * V * fnt / 1e6      # <T> 7,3 keV lu comme VOLUMIQUE
    w_pond = 1.5 * (NE + NI) * TE * KEV * V / 1e6       # <T> 7,3 keV lu comme PONDERE en densite
    print(f"\n{lab} : n_ligne/n_vol = {r:.4f}, <nT>/(<n><T>) = {fnt:.4f}")
    for plab, p in [("P = P_sep publie", PSEP), ("P = W_vol/tau_E", w / TAU), ("P = W_pond/tau_E", w_pond / TAU)]:
        print(f"   {plab:18s} {p:6.2f} MW : H98 (n ligne) = {TAU/tau98(IP,p,nl):.3f} ; H98 (n vol) = {TAU/tau98(IP,p,NE/1e19):.3f}")
    print(f"   W si 7,3 keV volumique : {w:.2f} MJ -> W/tau_E {w/TAU:.2f} MW ; si pondere : {w_pond:.2f} MJ -> {w_pond/TAU:.2f} MW")
    # P_loss qui donne H98 = 1 exactement avec n ligne
    p1 = (0.0562 * IP**0.93 * B0**0.15 * nl**0.41 * M**0.19 * R0**1.97 * EPS**0.58 * KA**0.78 / TAU) ** (1 / 0.69)
    print(f"   P_loss qui donne H98 = 1,000 avec n ligne : {p1:.2f} MW")
