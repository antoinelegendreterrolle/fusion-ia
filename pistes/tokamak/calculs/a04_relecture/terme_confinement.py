"""A-04, relecture (2026-12-19) : quel terme porte l'ecart de <T> d'ARC (H98 1,8 -> 12,37 keV dans PROCESS,
14 keV publie ; 14 keV demande H98 ~2,02 dans PROCESS, A-04c) ?

Calcul a la main, sans simulation :
1) IPB98(y,2) (ITER Physics Basis, Nucl. Fusion 39 (1999) 2175 ; coefficients de memoire [a verifier], deja
   utilises dans 026 et 047) : on cherche les entrees (kappa, M, n moyenne ligne ou volume) qui redonnent
   le tau98 = tauE/H de PROCESS sur les points de 049.
2) Au point publie (Sorbom 2015, tableau 1, arXiv:1409.3540 : <n> 1,3e20, <T> 14 keV, Ip 7,8 MA, Pfus 525 MW,
   Pext 38,6 MW ; P_heat 125 MW du texte), H98 necessaire = (W/P)/tau98(P) pour plusieurs definitions de P.
   W thermique = 137,8 MJ (V 141 m3) ou 134,9 MJ (V 138,06 m3), calcul A-04c (calculs/a04c_arc_pfus_beta/bilan.txt).
3) Decomposition H98 1,8 (publie) -> ~2,02 (PROCESS a 14 keV) en facteurs : P (via H ~ P^-0,31), W, Ip.
Lancer : python3 -I terme_confinement.py > terme_confinement.txt
"""
import json
import math
from pathlib import Path

ICI = Path(__file__).resolve().parent
JSONL = ICI.parents[1] / "campagnes" / "049_arc_calage_h98" / "resultats.jsonl"
R, A_MIN, B0 = 3.3, 1.13, 9.2
EPS = A_MIN / R
AN = 0.38


def tau98(ip, p, n19, kappa, m):
    return 0.0562 * ip**0.93 * B0**0.15 * p**-0.69 * n19**0.41 * m**0.19 * R**1.97 * EPS**0.58 * kappa**0.78


# densite moyenne ligne / volume pour n = n0 (1-rho^2)^AN
ligne_sur_vol = (1 + AN) * (math.sqrt(math.pi) / 2) * math.gamma(AN + 1) / math.gamma(AN + 1.5)
# masse ionique moyenne (He 5 %, O 0,18 % de ne ; D-T 50/50) ponderee par les densites ioniques
f_he, f_o = 0.05, 0.0018
f_fuel = 1 - 2 * f_he - 8 * f_o
m_moy = (f_fuel * 2.5 + f_he * 4.0 + f_o * 16.0) / (f_fuel + f_he + f_o)

pts = {}
for l in open(JSONL):
    d = json.loads(l)
    if d.get("faisable"):
        pts[d["nom"]] = d

print("1) tau98 de PROCESS (tauE/H) contre IPB98(y,2) a la main")
print(f"   n_ligne/n_vol (alphan 0,38) = {ligne_sur_vol:.4f} ; M moyen (He 5 %, O 0,18 %) = {m_moy:.3f}")
variantes = []
for vlab, vfac in [("n vol", 1.0), ("n ligne", ligne_sur_vol)]:
    for mlab, m in [("M 2,5", 2.5), (f"M {m_moy:.2f}", m_moy)]:
        for klab, kfun in [("k 1,84", lambda d: 1.84), ("k95 1,643", lambda d: d["kappa95"]),
                           ("k_a=V/(2pi2Ra2)", lambda d: d["V_m3"] / (2 * math.pi**2 * R * A_MIN**2))]:
            ec = []
            for nom, d in pts.items():
                t_pr = d["tauE_s"] / d["H"]
                t_m = tau98(d["Ip_MA"], d["Ploss_MW"], d["ne_m3"] / 1e19 * vfac, kfun(d), m)
                ec.append(t_m / t_pr - 1)
            variantes.append((max(abs(e) for e in ec), vlab, mlab, klab, min(ec), max(ec)))
variantes.sort()
for v in variantes:
    print(f"   {v[1]:8s} {v[2]:7s} {v[3]:16s} ecart {v[4]:+.2%} .. {v[5]:+.2%}")
best = variantes[0]
print(f"   -> retenu : {best[1]}, {best[2]}, {best[3]} (ecart max {best[0]:.2%})")
vfac = ligne_sur_vol if best[1] == "n ligne" else 1.0
m_b = m_moy if best[2] != "M 2,5" else 2.5
k_a = lambda v: v / (2 * math.pi**2 * R * A_MIN**2)
kap = {"k 1,84": lambda v: 1.84, "k95 1,643": lambda v: 1.84 / 1.12, "k_a=V/(2pi2Ra2)": k_a}[best[3]]


def h_requis(w_mj, p_mw, ip, vol, n20=1.3):
    return (w_mj / p_mw) / tau98(ip, p_mw, n20 * 10 * vfac, kap(vol), m_b)


print()
print("2) Bilan de puissance de PROCESS (049, Ip 7,77 MA), MW")
print("   nom        H     <Te>  Palpha  Pinj  Prad_coeur_soustrait  Ploss   tauE   W/MJ")
for nom in ["a_h1_80", "a_h2_00", "a_h2_05", "a_h2_10"]:
    d = pts[nom]
    print(f"   {nom:9s} {d['H']:.2f} {d['Te_keV']:6.2f} {d['Palpha_MW']:7.2f} {d['Pinj_MW']:6.2f} {d['Prad_coeur_soustrait_MW']:12.2f}"
          f"         {d['Ploss_MW']:7.2f} {d['tauE_s']:6.3f} {d['W_J']/1e6:7.2f}")
# point PROCESS a <Te> 14 keV : interpolation lineaire entre a_h2_00 et a_h2_05
a, b = pts["a_h2_00"], pts["a_h2_05"]
x = (14 - a["Te_keV"]) / (b["Te_keV"] - a["Te_keV"])
it = lambda k: a[k] + x * (b[k] - a[k])
h14, p14, w14, pinj14, prad14, pa14 = it("H"), it("Ploss_MW"), it("W_J") / 1e6, it("Pinj_MW"), it("Prad_coeur_soustrait_MW"), it("Palpha_MW")
print(f"   PROCESS interpole a <Te> 14 keV : H98 {h14:.3f}, Ploss {p14:.2f}, W {w14:.2f} MJ, Pinj {pinj14:.2f}, "
      f"Prad soustrait {prad14:.2f}, Palpha {pa14:.2f}")
print(f"   controle : H requis par la formule a la main avec ces valeurs = {h_requis(w14, p14, 7.77, 138.06):.3f}")

print()
print("3) H98 necessaire au point publie (Ip 7,8 MA, <n> 1,3e20, <T> 14 keV)")
pa_pub = 525 * 3.5 / 17.589
cas = [("P_heat du texte 125 MW", 125.0), (f"Palpha + Pext = {pa_pub:.1f} + 38,6", pa_pub + 38.6),
       ("Palpha + Pext - Prad soustrait comme PROCESS (22,3 MW)", pa_pub + 38.6 - prad14),
       (f"Ploss de PROCESS a 14 keV ({p14:.1f})", p14)]
for lab, p in cas:
    print(f"   {lab:55s} P {p:6.1f} MW : H98 = {h_requis(137.8, p, 7.8, 141):.3f} (W 137,8, V 141) ;"
          f" {h_requis(134.9, p, 7.8, 138.06):.3f} (W 134,9, V 138,06)")

print()
print("4) Decomposition de H98 PROCESS a 14 keV / H98 publie 1,8")
h_pub_texte = h_requis(137.8, 125.0, 7.8, 141)
h_meme_P = h_requis(w14, 125.0, 7.77, 138.06)
print(f"   (a) point publie lui-meme (W 137,8, P_heat 125)      : H98 {h_pub_texte:.3f} = 1,8 x {h_pub_texte/1.8:.3f}")
print(f"   (b) W, V et Ip de PROCESS, meme P 125 MW              : H98 {h_meme_P:.3f} (x {h_meme_P/h_pub_texte:.3f})")
print(f"   (c) P de PROCESS ({p14:.1f} MW au lieu de 125)        : H98 {h14:.3f} (x {h14/h_meme_P:.3f} ; (P/125)^-0,31 = {(p14/125)**-0.31:.3f})")
print(f"   produit : 1,8 x {h_pub_texte/1.8:.3f} x {h_meme_P/h_pub_texte:.3f} x {h14/h_meme_P:.3f} = {1.8*(h_pub_texte/1.8)*(h_meme_P/h_pub_texte)*(h14/h_meme_P):.3f}")
print(f"   deficit de puissance de PROCESS a 14 keV par rapport a 125 MW : {p14-125:+.1f} MW, dont")
print(f"     Pinj {pinj14:.2f} au lieu de 38,6 : {pinj14-38.6:+.1f} MW ; Palpha (x0,95 depose ?) {pa14:.2f} au lieu de {pa_pub:.1f} : {pa14-pa_pub:+.1f} MW ;"
      f" rayonnement soustrait : {-prad14:+.1f} MW ; le texte (125 MW) = 500/5 + 25 n'inclut ni P_IC 13,6 ni rayonnement")
