"""A-04 / campagne 047 : verifications analytiques (pas une simulation).
1) La loi q95 -> Ip de PROCESS (i_plasma_current 4, loi ITER) s'applique a kappa95 = kappa/1,12 et
   delta95 = delta/1,5 : elle redonne exactement Ip de `pub` (6,043 MA) et de `q95_5_6` (7,770 MA).
   geometrie_arc.py (046) l'avait appliquee a kappa et delta de separatrice (7,83 MA) : erreur de la base.
2) Coherence du triplet publie (Sorbom 2015, tableau 1) tauE 0,64 s / H98 1,8 avec IPB98(y,2) :
   puissance de perte necessaire, a comparer a Palpha + Pext = 105 + 38,6 = 143,6 MW.
3) Ecarts relatifs de resultats.csv a la cible.
Lancer : python3 -I verif_047.py"""
import csv
import math
from pathlib import Path

R, A_MIN, B0 = 3.3, 1.13, 9.2
EPS = A_MIN / R
ICI = Path(__file__).resolve().parent


def ip_iter(q95, k95, d95):
    fq = (1.17 - 0.65 * EPS) / (1 - EPS**2) ** 2 * (1 + k95**2 * (1 + 2 * d95**2 - 1.2 * d95**3)) / 2
    return 5 * A_MIN**2 * B0 / (R * q95) * fq


def tau98(ip, p, n19, kappa, m=2.5):
    return 0.0562 * ip**0.93 * B0**0.15 * p**-0.69 * n19**0.41 * m**0.19 * R**1.97 * EPS**0.58 * kappa**0.78


rows = {r["nom"]: r for r in csv.DictReader(open(ICI / "resultats.csv"))}
print("1) Ip (loi ITER) :")
print(f"   q95 7,2, k95 1,643, d95 0,267 : {ip_iter(7.2, 1.84/1.12, 0.4/1.5):.4f} MA (pub : {float(rows['pub']['Ip_MA']):.4f})")
print(f"   q95 5,6, k95 1,643, d95 0,267 : {ip_iter(5.6, 1.84/1.12, 0.4/1.5):.4f} MA (q95_5_6 : {float(rows['q95_5_6']['Ip_MA']):.4f})")
print(f"   q95 7,2, k 1,84,  d 0,4 (046) : {ip_iter(7.2, 1.84, 0.4):.4f} MA")
print(f"   q95 7,2, k95 1,84, d95 0,267  : {ip_iter(7.2, 1.84, 0.4/1.5):.4f} MA (k95_184 : {float(rows['k95_184']['Ip_MA']):.4f})")
print("2) IPB98(y,2) au point publie (Ip 7,8 MA, B0 9,2 T, n 13e19, M 2,5) :")
for kap, lab in [(1.84, "kappa sep 1,84"), (138.06 / (2 * math.pi**2 * R * A_MIN**2), "kappa_a = V/(2pi2 R a2)")]:
    p_need = (1.8 * tau98(7.8, 1.0, 13, kap) / 0.64) ** (1 / 0.69)
    print(f"   {lab} ({kap:.3f}) : tau98(143,6 MW) = {tau98(7.8, 143.6, 13, kap):.3f} s -> H98(0,64 s) = "
          f"{0.64/tau98(7.8, 143.6, 13, kap):.2f} ; P_loss pour H98 1,8 et tauE 0,64 s = {p_need:.0f} MW")
print(f"   P_heat publie 125 MW (texte, 03PlasmaPhysicsBasis.tex) : tau98 = {tau98(7.8, 125, 13, 1.84):.3f} s -> H98(0,64 s) = {0.64/tau98(7.8, 125, 13, 1.84):.2f}")
W = 3 * 1.3e20 * 14 * 1.602e-16 * 141 / 1e6
print(f"   W = 3 <n> <T> V (ni = ne, <T> 14 keV, V 141 m3) = {W:.0f} MJ ; tauE 0,64 s x P_heat 125 MW = {0.64*125:.0f} MJ ; W/0,64 s = {W/0.64:.0f} MW")
print("3) Ecarts a la cible (Pfus 525 MW, Q 13,6, Ip 7,8 MA, <T> 14 keV) :")
for nom in ["pub", "q95_5_6", "ip_h98_2_0", "ip_tri06", "k95_184_q", "ip_h98_1_6", "ip_h89_2_8"]:
    r = rows[nom]
    pf, q, ip, te = (float(r[k]) for k in ["Pfus_MW", "Q", "Ip_MA", "Te_keV"])
    print(f"   {nom:12s} Pfus {pf:6.1f} ({pf/525-1:+.1%})  Q {q:5.2f} ({q/13.6-1:+.1%})  Ip {ip:5.3f} ({ip/7.8-1:+.1%})  <Te> {te:5.2f} ({te/14-1:+.1%})")
