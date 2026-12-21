"""A-05g2 (2026-12-21) : pourquoi le tau_E de SPARC dans PROCESS (IPB98(y,2), H = 1) depasse-t-il de
14 % le tau_E publie (0,77 s), et pourquoi <Te> est-il a -14 % alors que W est a +12 % ?

Calcul a la main, sans simulation. Donnees PROCESS : ../../campagnes/031_sparc_rr10/resultats.jsonl
(PROCESS v3.4.2, base references/sparc_IN.DAT, point de calage q3_44_rr10 et les 7 autres points).
Point publie : Creely et al., J. Plasma Phys. 86, 865860502 (2020), doi:10.1017/S0022377820001257,
tableau 1 (R0 1,85 m, a 0,57 m, B0 12,2 T), tableau 2 (Ip 8,7 MA, Pfus 140 MW, P_RF 11,1 MW, P_ohm 1,7 MW,
tau_E 0,77 s, <Te> = <Ti> = 7,3 keV, <ne> 3,1e20, <ni> 2,7e20 m^-3, P_sep B0/R0 191 MW T/m), texte :
kappa_a 1,75 (valeurs deja utilisees par ../../campagnes/031_sparc_rr10/verif_bilan_sparc.py).
IPB98(y,2) : ITER Physics Basis, Nucl. Fusion 39 (1999) 2175, coefficients de memoire [a verifier],
identiques a ../a04_relecture/terme_confinement.py et controles ci-dessous par l'accord avec PROCESS.
Reactivite D-T : Bosch & Hale 1992, comme ../a04c_arc_pfus_beta/bilan.py.

Lancer : python3 -I decomposition.py > decomposition.txt
"""
import json
import math
from pathlib import Path

ICI = Path(__file__).resolve().parent
JSONL = ICI.parents[1] / "campagnes" / "031_sparc_rr10" / "resultats.jsonl"
KEV = 1.602176634e-16
E_DT = 17.589 * 1e3 * KEV
R0, A_MIN, B0 = 1.85, 0.57, 12.2
EPS = A_MIN / R0
AN, AT = 0.53, 1.5                   # sparc_IN.DAT (profils paraboliques, sans piedestal)
F_HE, F_O, F_W = 0.06, 0.0055, 1.5e-5  # sparc_IN.DAT : f_nd_alpha_thermal_electron, impuretes 6 (O) et 14 (W)
# publie
PUB = dict(ip=8.7, tau=0.77, te=7.3, ne=3.1e20, ni=2.7e20, pfus=140.0, prf=11.1, pohm=1.7, kappa_a=1.75,
           psep=191.0 * R0 / B0)


def tau98(ip, p, n19, kappa, m):
    return 0.0562 * ip**0.93 * B0**0.15 * p**-0.69 * n19**0.41 * m**0.19 * R0**1.97 * EPS**0.58 * kappa**0.78


def sigv_dt(t):
    bg, mrc2 = 34.3827, 1124656.0
    c = [1.17302e-9, 1.51361e-2, 7.51886e-2, 4.60643e-3, 1.35000e-2, -1.06750e-4, 1.36600e-5]
    theta = t / (1 - t * (c[1] + t * (c[3] + t * c[5])) / (1 + t * (c[2] + t * (c[4] + t * c[6]))))
    xi = (bg ** 2 / (4 * theta)) ** (1 / 3)
    return c[0] * theta * math.sqrt(xi / (mrc2 * t ** 3)) * math.exp(-3 * xi) * 1e-6


def moyenne(f, n=4000):
    s = 0.0
    for i in range(n):
        r = (i + 0.5) / n
        s += f(r) * 2 * r / n
    return s


def composition(zeff):
    """Charge effective du tungstene deduite de Zeff (neutralite + definition de Zeff)."""
    # Zeff = f_fuel + 4 f_he + 64 f_o + Zw^2 f_w avec f_fuel = 1 - 2 f_he - 8 f_o - Zw f_w
    a, b, c = F_W, -F_W, 1 - 2 * F_HE - 8 * F_O + 4 * F_HE + 64 * F_O - zeff
    zw = (-b + math.sqrt(b * b - 4 * a * c)) / (2 * a)
    f_fuel = 1 - 2 * F_HE - 8 * F_O - zw * F_W
    return zw, f_fuel, f_fuel + F_HE + F_O + F_W


def modele(ne, te_vol, vol, f_fuel, f_ions):
    n0, t0 = ne * (1 + AN), te_vol * (1 + AT)
    pr = lambda r: 1 - r * r
    rr = moyenne(lambda r: (f_fuel * n0 * pr(r) ** AN / 2) ** 2 * sigv_dt(t0 * pr(r) ** AT))
    nt = moyenne(lambda r: n0 * pr(r) ** AN * t0 * pr(r) ** AT)
    return {"Pfus": rr * E_DT * vol / 1e6, "W": 1.5 * (1 + f_ions) * nt * KEV * vol / 1e6, "nT": nt}


pts = {}
for l in open(JSONL):
    d = json.loads(l)
    if d.get("faisable"):
        pts[d["nom"]] = d
p = pts["q3_44_rr10"]

# facteurs de profil
pic_nT = (1 + AN) * (1 + AT) / (1 + AN + AT)   # <nT>/(<n><T>)
ligne_vol = (1 + AN) * (math.sqrt(math.pi) / 2) * math.gamma(AN + 1) / math.gamma(AN + 1.5)

print("1) Pression et fusion : modele a la main contre PROCESS (031, 8 points)")
zw, f_fuel, f_ions = composition(p["Zeff"])
print(f"   composition (q3_44_rr10, Zeff {p['Zeff']:.4f}) : Z_W {zw:.1f}, n_DT/ne {f_fuel:.4f}, ni/ne {f_ions:.4f}"
      f" -> ni {f_ions*3.1:.3f}e20 (publie 2,7e20)")
print(f"   {'nom':12s} {'Te':>6s} {'W P':>7s} {'W m':>7s} {'ecart':>7s} {'Pfus P':>7s} {'Pfus m':>7s} {'ecart':>7s}")
for nom, d in pts.items():
    zw_d, ff, fi = composition(d["Zeff"])
    m = modele(d["ne_m3"], d["Te_keV"], d["V_m3"], ff, fi)
    print(f"   {nom:12s} {d['Te_keV']:6.3f} {d['W_J']/1e6:7.3f} {m['W']:7.3f} {m['W']/(d['W_J']/1e6)-1:+7.2%}"
          f" {d['Pfus_MW']:7.2f} {m['Pfus']:7.2f} {m['Pfus']/d['Pfus_MW']-1:+7.2%}")

print()
print("2) Definitions de <T> et de W")
print(f"   profils de la base : <nT>/(<n><T>) = (1+an)(1+aT)/(1+an+aT) = {pic_nT:.4f}")
t_n = p["Te_keV"] * pic_nT
print(f"   PROCESS : <Te> volumique {p['Te_keV']:.3f} keV ; <Te> ponderee en densite <nT>/<n> = {t_n:.3f} keV"
      f" ({t_n/PUB['te']-1:+.1%} sur 7,3)")
w_pub_plat = 1.5 * (PUB["ne"] + PUB["ni"]) * PUB["te"] * KEV * p["V_m3"] / 1e6
w_pub_vol = w_pub_plat * pic_nT
print(f"   W publie reconstruit au V de PROCESS ({p['V_m3']:.2f} m3) :")
print(f"     si 7,3 keV est ponderee en densite (W = 1,5 (ne+ni) <T> V) : {w_pub_plat:.2f} MJ"
      f" -> W/tau_E {w_pub_plat/PUB['tau']:.2f} MW (P_sep publie {PUB['psep']:.2f})")
print(f"     si 7,3 keV est volumique avec les profils de la base       : {w_pub_vol:.2f} MJ"
      f" -> W/tau_E {w_pub_vol/PUB['tau']:.2f} MW")
pa_pub = PUB["pfus"] * 3.5 / 17.589
print(f"   chauffage publie Palpha + P_RF + P_ohm = {pa_pub + PUB['prf'] + PUB['pohm']:.2f} MW")
w_pr = p["W_J"] / 1e6
print(f"   W PROCESS {w_pr:.3f} MJ = W publie (pondere) x {w_pr/w_pub_plat:.4f}, decompose en :")
f_t = t_n / PUB["te"]
f_ni = (1 + f_ions) * 3.1 / (3.1 + 2.7)
print(f"     temperature ponderee {t_n:.3f}/7,3 = {f_t:.4f} ; ions (1+{f_ions:.4f})/(1+2,7/3,1) = {f_ni:.4f} ;"
      f" produit {f_t*f_ni:.4f} (residu {w_pr/w_pub_plat/(f_t*f_ni):.4f})")
# a quel <Te> volumique PROCESS aurait-il la temperature ponderee publiee ?
print(f"   <Te> volumique PROCESS qui donne <Te>_n = 7,3 keV : {PUB['te']/pic_nT:.3f} keV")

print()
print("3) tau98 de PROCESS (tau_E/H) contre IPB98(y,2) a la main")
f_m = lambda fi_, ff_, zw_: (ff_ * 2.5 + F_HE * 4.0 + F_O * 16.0 + F_W * 183.8) / fi_
variantes = []
for vlab, vfac in [("n vol", 1.0), ("n ligne", ligne_vol)]:
    for mlab in ["M 2,5", "M moyen"]:
        for klab in ["k 1,97", "k95", "k_a=V/(2pi2Ra2)", "k_a publie 1,75"]:
            ec = []
            for nom, d in pts.items():
                zw_d, ff, fi = composition(d["Zeff"])
                m = 2.5 if mlab == "M 2,5" else f_m(fi, ff, zw_d)
                kap = {"k 1,97": 1.97, "k95": d["kappa95"], "k_a=V/(2pi2Ra2)": d["V_m3"] / (2 * math.pi**2 * R0 * A_MIN**2),
                       "k_a publie 1,75": 1.75}[klab]
                t_m = tau98(d["Ip_MA"], d["Ploss_MW"], d["ne_m3"] / 1e19 * vfac, kap, m)
                ec.append(t_m / (d["tauE_s"] / d["H"]) - 1)
            variantes.append((max(abs(e) for e in ec), vlab, mlab, klab, min(ec), max(ec)))
variantes.sort()
for v in variantes[:8]:
    print(f"   {v[1]:8s} {v[2]:8s} {v[3]:16s} ecart {v[4]:+.3%} .. {v[5]:+.3%}")
RET = ("n ligne", "M 2,5", "k_a=V/(2pi2Ra2)")
v_ret = [v for v in variantes if v[1:4] == RET][0]
print(f"   -> retenu : {RET} (ecart {v_ret[4]:+.3%}), la variante d'ARC (049, 055 : -0,11 % constant) ;")
print(f"      ici la masse et le volume sont fixes sur les 8 points : la variante (n ligne, M moyen, kappa_a 1,75)"
      f" ({variantes[0][4]:+.3%}) n'est pas separable, mais elle ne marche pas pour ARC (kappa_a 1,75 est propre a SPARC)")
print(f"   n_ligne/n_vol (an 0,53) = {ligne_vol:.4f} ; M moyen (q3_44_rr10) = {f_m(f_ions, f_fuel, zw):.4f}")
k_a_pr = p["V_m3"] / (2 * math.pi**2 * R0 * A_MIN**2)
print(f"   kappa_a de PROCESS = V/(2 pi^2 R a^2) = {k_a_pr:.4f} (publie 1,75)")

print()
print("4) H98 implicite du point publie et decomposition de tau_E PROCESS / tau_E publie")
n_pr = p["ne_m3"] / 1e19 * ligne_vol
for plab, ppub in [("P = W_pond/tau_E", w_pub_plat / PUB["tau"]), ("P = P_sep publie", PUB["psep"])]:
    for nlab, npub in [("n ligne", 31 * ligne_vol), ("n vol", 31.0)]:
        for mlab, mpub in [("M 2,5", 2.5), ("M moyen", f_m(f_ions, f_fuel, zw))]:
            t = tau98(PUB["ip"], ppub, npub, PUB["kappa_a"], mpub)
            print(f"   {plab:18s} ({ppub:5.2f} MW) {nlab:8s} {mlab:8s} kappa_a 1,75 : tau98 {t:.4f} s -> H98 implicite {PUB['tau']/t:.4f}")
# decomposition principale : entrees publiees les plus proches de celles de PROCESS
m_pr = 2.5
t_pr = tau98(p["Ip_MA"], p["Ploss_MW"], n_pr, k_a_pr, m_pr)
p_pub = w_pub_plat / PUB["tau"]
fac = [("Ip (8,705/8,7)^0,93", (p["Ip_MA"] / PUB["ip"]) ** 0.93),
       (f"kappa_a ({k_a_pr:.4f}/1,75)^0,78", (k_a_pr / PUB["kappa_a"]) ** 0.78),
       (f"P_loss ({p['Ploss_MW']:.2f}/{p_pub:.2f})^-0,69", (p["Ploss_MW"] / p_pub) ** -0.69)]
t_pub_meme = tau98(PUB["ip"], p_pub, n_pr, PUB["kappa_a"], m_pr)
print(f"   tau98 a la main, entrees PROCESS : {t_pr:.4f} s (PROCESS {p['tauE_s']:.4f})")
print(f"   tau98 a la main, entrees publiees (n ligne, M 2,5 comme PROCESS) : {t_pub_meme:.4f} s ; H98 implicite {PUB['tau']/t_pub_meme:.4f}")
prod = 1.0
for lab, f in fac:
    prod *= f
    print(f"     {lab:32s} x {f:.4f}")
h_imp = PUB["tau"] / t_pub_meme
print(f"     1/H98 implicite du point publie  x {1/h_imp:.4f}")
print(f"   produit {prod/h_imp:.4f} ; tau_E PROCESS / tau_E publie = {p['tauE_s']/PUB['tau']:.4f}"
      f" (residu {p['tauE_s']/PUB['tau']/(prod/h_imp):.4f}, = ecart main/PROCESS)")
print(f"   tau_E publie x 1/H98 et P_loss PROCESS : 0,77 / {h_imp:.4f} = {PUB['tau']/h_imp:.4f} s")

print()
print("5) Coherence interne du point publie : W/tau_E contre le chauffage")
for lab, w in [("W pondere", w_pub_plat), ("W volumique", w_pub_vol)]:
    print(f"   {lab:12s} {w:6.2f} MJ : W/tau_E {w/PUB['tau']:6.2f} MW ; P_sep publie {PUB['psep']:.2f} ;"
          f" rayonnement implicite {pa_pub + PUB['prf'] + PUB['pohm'] - w/PUB['tau']:6.2f} MW")
print(f"   PROCESS : chauffage {p['Palpha_MW'] + p['Pinj_MW'] + p['Pohm_MW']:.2f} MW, rayonnement soustrait "
      f"{p['Prad_coeur_soustrait_MW']:.2f}, Prad total {p['Prad_MW']:.2f}, P_loss {p['Ploss_MW']:.2f} MW")

print()
print("6) Fusion a la temperature ponderee publiee (7,3 keV), au V et aux profils de PROCESS")
for lab, ff, fi in [("composition PROCESS (He 6 %, O 0,55 %, W)", f_fuel, f_ions),
                    ("borne : tous les ions publies sont D-T (n_DT/ne = 2,7/3,1)", 2.7 / 3.1, 2.7 / 3.1)]:
    m = modele(3.1e20, PUB["te"] / pic_nT, p["V_m3"], ff, fi)
    print(f"   {lab:58s} : Pfus {m['Pfus']:6.2f} MW ({m['Pfus']/PUB['pfus']-1:+.1%} sur 140), W {m['W']:.2f} MJ")
m = modele(3.1e20, p["Te_keV"], p["V_m3"], 2.7 / 3.1, 2.7 / 3.1)
print(f"   au <Te> de PROCESS ({p['Te_keV']:.3f} keV), n_DT/ne 2,7/3,1 : Pfus {m['Pfus']:.2f} MW ; composition PROCESS {p['Pfus_MW']:.2f} MW")
