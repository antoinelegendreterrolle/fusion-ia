"""A-04g : decomposition du H98 d'ARC (relecture d'A-04) et betaN thermique (A-04c), refaites sur la base
Wesson (campagne 055, references/arc_wes_IN.DAT, i_alphaj 1). Le residu reste-t-il ~1 ?

Calcul a la main, sans simulation. Memes formules que :
  - ../a04_relecture/terme_confinement.py (IPB98(y,2) avec n ligne = 1,1378 n vol, M 2,5, kappa_a = V/(2 pi^2 R a^2) ;
    coefficients de memoire [a verifier], controles a 0,11 % contre PROCESS sur 049) ;
  - ../a04c_arc_pfus_beta/bilan.py (profils paraboliques an 0,38, aT 0,93, Bosch & Hale 1992, He 5 %, O 0,18 %).
Point publie : Sorbom et al. 2015, arXiv:1409.3540, tableau 1 (Ip 7,8 MA, <n> 1,3e20, <T> 14 keV, Pfus 525 MW,
Pext 38,6 MW, H98 1,8, betaN 2,59, V 141 m3).
Lancer : python3 -I decomposition.py > decomposition.txt
"""
import json
import math
from pathlib import Path

ICI = Path(__file__).resolve().parent
CAMP = ICI.parents[1] / "campagnes"
R, A_MIN, B0 = 3.3, 1.13, 9.2
EPS = A_MIN / R
AN, AT = 0.38, 0.93
KEV = 1.602176634e-16
MU0 = 4e-7 * math.pi
LIGNE_SUR_VOL = (1 + AN) * (math.sqrt(math.pi) / 2) * math.gamma(AN + 1) / math.gamma(AN + 1.5)
PA_PUB = 525 * 3.5 / 17.589
P_PUB = PA_PUB + 38.6  # Palpha + Pext publies, sans rayonnement soustrait


def tau98(ip, p, n_vol, vol, m=2.5):
    kap = vol / (2 * math.pi**2 * R * A_MIN**2)
    n19 = n_vol / 1e19 * LIGNE_SUR_VOL
    return 0.0562 * ip**0.93 * B0**0.15 * p**-0.69 * n19**0.41 * m**0.19 * R**1.97 * EPS**0.58 * kap**0.78


def h_requis(w_mj, p_mw, ip, vol, n_vol):
    return (w_mj / p_mw) / tau98(ip, p_mw, n_vol, vol)


def moyenne(f, n=4000):
    return sum(f((i + 0.5) / n) * 2 * (i + 0.5) / n / n for i in range(n))


def p_thermique(ne_moy, t_moy, f_he=0.05, f_o=0.0018):
    n0, t0 = ne_moy * (1 + AN), t_moy * (1 + AT)
    f_ions = (1 - 2 * f_he - 8 * f_o) + f_he + f_o
    nt = moyenne(lambda r: n0 * (1 - r * r) ** AN * t0 * (1 - r * r) ** AT)
    return (1 + f_ions) * nt * KEV


def charger(camp):
    pts = {}
    for l in open(CAMP / camp / "resultats.jsonl"):
        d = json.loads(l)
        if d.get("faisable"):
            pts[d["nom"]] = d
    return pts


def interp(a, b, cle, cible, cles):
    x = (cible - a[cle]) / (b[cle] - a[cle])
    return {k: a[k] + x * (b[k] - a[k]) for k in cles}, x


CLES = ["H", "Pfus_MW", "Te_keV", "Ploss_MW", "W_J", "Pinj_MW", "Palpha_MW", "Prad_coeur_soustrait_MW", "ne_m3",
        "V_m3", "Ip_MA", "betaN", "Q"]
P55, P49 = charger("055_arc_wesson_base"), charger("049_arc_calage_h98")

print("1) Controle d'IPB98(y,2) a la main sur 055 (tau98 = tauE/H de PROCESS)")
ec = [tau98(d["Ip_MA"], d["Ploss_MW"], d["ne_m3"], d["V_m3"]) / (d["tauE_s"] / d["H"]) - 1 for d in P55.values()]
print(f"   {len(ec)} points : ecart {min(ec):+.3%} .. {max(ec):+.3%}")


def decomposer(titre, pt, base=None):
    w, v, ip, n = pt["W_J"] / 1e6, pt["V_m3"], pt["Ip_MA"], pt["ne_m3"]
    p_proc = pt["Ploss_MW"]
    p_sans_rad = P_PUB - pt["Prad_coeur_soustrait_MW"]
    h1 = h_requis(w, P_PUB, ip, v, n)
    h2 = h_requis(w, p_sans_rad, ip, v, n)
    h3 = h_requis(w, p_proc, ip, v, n)
    f_def, f_rad, f_ch = h1 / 1.8, h2 / h1, h3 / h2
    prod = 1.8 * f_def * f_rad * f_ch
    print(f"\n{titre}")
    print(f"   PROCESS : H98 {pt['H']:.4f}, Pfus {pt['Pfus_MW']:.2f} MW, <Te> {pt['Te_keV']:.3f} keV, W {w:.2f} MJ, V {v:.2f} m3,"
          f" <ne> {n/1e20:.4f}e20, Ip {ip:.3f} MA")
    print(f"   P_loss {p_proc:.2f} MW = Palpha {pt['Palpha_MW']:.2f} + Pinj {pt['Pinj_MW']:.2f} - Prad soustrait "
          f"{pt['Prad_coeur_soustrait_MW']:.2f} (+ Pohm, - alpha perdus ; reste {p_proc - pt['Palpha_MW'] - pt['Pinj_MW'] + pt['Prad_coeur_soustrait_MW']:+.2f})")
    print(f"   x {f_def:.4f} definition (P = Palpha + Pext publies = {P_PUB:.1f} MW : H98 requis {h1:.4f} au lieu de 1,8)")
    print(f"   x {f_rad:.4f} rayonnement de coeur soustrait ({P_PUB:.1f} -> {p_sans_rad:.1f} MW)")
    print(f"   x {f_ch:.4f} chauffage ({p_sans_rad:.1f} -> {p_proc:.1f} MW ; (P ratio)^-0,31 = {(p_proc/p_sans_rad)**-0.31:.4f})")
    print(f"   produit 1,8 x ... = {prod:.4f} ; H98 PROCESS {pt['H']:.4f} ; residu H98 PROCESS / produit = {pt['H']/prod:.4f}")
    if base:
        print(f"   (relecture d'A-04, 049 : 1,009 x 1,053 x 1,055 = 1,121 ; produit 2,018 ; H98 2,024 ; residu 1,003)")
    # betaN thermique (methode A-04c)
    p_th = p_thermique(n, pt["Te_keV"])
    w_mod = 1.5 * p_th * v / 1e6
    return {"f_def": f_def, "f_rad": f_rad, "f_ch": f_ch, "residu": pt["H"] / prod, "w_mod": w_mod}


# a) meme convention que la relecture : <Te> 14 keV
a90, a95 = P55["a_h1_90"], P55["a_h1_95"]
pt14, _ = interp(a90, a95, "Te_keV", 14.0, CLES)
r14 = decomposer("2) Base Wesson a <Te> 14 keV (interpolation lineaire a_h1_90 / a_h1_95)", pt14, base=True)
# controle : meme calcul sur 049 (doit redonner la relecture)
pt49, _ = interp(P49["a_h2_00"], P49["a_h2_05"], "Te_keV", 14.0, CLES)
r49 = decomposer("   Controle : meme calcul sur 049 a <Te> 14 keV (a_h2_00 / a_h2_05)", pt49)
# b) au point Pfus 525 MW (convention de 055)
pt525, _ = interp(P55["a_h2_00"], P55["a_h2_05"], "Pfus_MW", 525.0, CLES)
r525 = decomposer("3) Base Wesson a Pfus 525 MW (interpolation lineaire a_h2_00 / a_h2_05)", pt525)
fw = pt525["W_J"] / pt14["W_J"]
print(f"   le facteur definition se separe en {r525['f_def']/fw:.4f} (definition, comme au 2) x {fw:.4f} (W {pt525['W_J']/1e6:.2f} / "
      f"{pt14['W_J']/1e6:.2f} MJ : <Te> {pt525['Te_keV']:.2f} au lieu de 14 keV pour 525 MW a V 138,06 m3, He 5 %, A-04c)")

print("\n4) betaN thermique (methode A-04c : betaN x beta_thermique_modele / beta_total PROCESS)")
print("   nom        H     Te     Pfus    W PROCESS  W modele  betaN   betaN_th  part non thermique")
part = {}
for nom in ["a_h1_80", "a_h1_90", "a_h1_95", "a_h2_00", "a_h2_05", "a_h2_10", "a_h2_20"]:
    d = P55[nom]
    f_he = d["params"].get("f_nd_alpha_thermal_electron", 0.05)
    p_th = p_thermique(d["ne_m3"], d["Te_keV"], f_he)
    bt = d["solution"]["beta_total_vol_avg"]
    bn_th = d["betaN"] * (2 * MU0 * p_th / B0**2) / bt
    part[nom] = (d["betaN"], bn_th)
    print(f"   {nom:9s} {d['H']:.2f} {d['Te_keV']:6.3f} {d['Pfus_MW']:7.2f} {d['W_J']/1e6:9.2f} {1.5*p_th*d['V_m3']/1e6:9.2f}"
          f"  {d['betaN']:.3f}  {bn_th:.3f}   {100*(1-bn_th/d['betaN']):.1f} %")
a, b = P55["a_h2_00"], P55["a_h2_05"]
x = (525 - a["Pfus_MW"]) / (b["Pfus_MW"] - a["Pfus_MW"])
bn525 = part["a_h2_00"][0] + x * (part["a_h2_05"][0] - part["a_h2_00"][0])
bnth525 = part["a_h2_00"][1] + x * (part["a_h2_05"][1] - part["a_h2_00"][1])
print(f"   a Pfus 525 MW (interpolation) : betaN {bn525:.3f} ({bn525/2.59-1:+.1%}), betaN thermique {bnth525:.3f} ({bnth525/2.59-1:+.1%} sur 2,59)")
print(f"   (055/analyse.md estimait 2,66-2,76 ; A-04c : 525 MW a V 141 m3 demandent 2,640)")
