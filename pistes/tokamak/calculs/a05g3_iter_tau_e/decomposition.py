"""A-05g3 (2026-12-23) : ITER, scenario inductif 2. Pourquoi tau_E PROCESS (IPB98(y,2), H = 1) vaut-il
3,437 s contre 3,7 s publies (-7 %), et quelle est la convention de densite (ligne ou volumique) ?
Meme demarche que ../a05g2_sparc_tau_e/decomposition.py (SPARC).

Calcul a la main, sans simulation. Donnees PROCESS : ../../campagnes/028_iter_rr10_robustesse/resultats.jsonl
(PROCESS v3.4.2, base references/iter_pub_IN.DAT + profils a piedestal de 027 ; rr10 = 027/ped_rr10, point de A-03).
Point publie : ITER Technical Basis (IAEA 2002), scenario 2, reproduit au tableau 1 d'arXiv 2408.14404
(https://arxiv.org/pdf/2408.14404) : R0 6,2 m, a 2,0 m, V 831 m3, kappa95 1,70, B 5,3 T, Ip 15 MA,
<ne> 10,1e19 m-3 « volume-averaged », <Ti> 8,0 keV, <Te> 8,8 keV « volume-averaged », Pfus 400 MW, Paux 40 MW,
tau_E 3,7 s, fHe 3,2 %, fBe 2,0 %, fAr 0,12 %, Zeff 1,66, Prad 47 MW. Le tableau ne donne ni W ni H98.
Profils a piedestal : formules de PROCESS v3.4.2 (process/models/physics/profiles.py, NeProfile/TeProfile :
n = n_ped + (n0 - n_ped)(1 - (r/r_ped)^2)^an a l'interieur, lineaire jusqu'a n_sep ; T idem avec (r/r_ped)^tbeta ;
moyenne volumique 2 int r f dr ; densite ligne = int_0^1 n dr (plasma_profiles.py, pedestal_parameterisation)).
IPB98(y,2) et Bosch & Hale : comme ../a05g2_sparc_tau_e/decomposition.py (coefficients controles par l'accord avec PROCESS).

Lancer : python3 -I decomposition.py > decomposition.txt
"""
import json
import math
from pathlib import Path

ICI = Path(__file__).resolve().parent
JSONL = ICI.parents[1] / "campagnes" / "028_iter_rr10_robustesse" / "resultats.jsonl"
KEV = 1.602176634e-16
E_DT = 17.589 * 1e3 * KEV
R0, A_MIN, B0 = 6.2, 2.0, 5.3
EPS = A_MIN / R0
F_HE, F_BE, F_AR = 0.032, 0.02, 0.0012
PUB = dict(ip=15.0, tau=3.7, te=8.8, ti=8.0, ne=1.01e20, pfus=400.0, paux=40.0, prad=47.0, vol=831.0)
N = 4001
RHO = [i / (N - 1) for i in range(N)]


def simpson(y):
    h = 1.0 / (N - 1)
    return h / 3 * (y[0] + y[-1] + 4 * sum(y[1:-1:2]) + 2 * sum(y[2:-1:2]))


def vol_moy(y):
    return simpson([2 * r * v for r, v in zip(RHO, y)])


def profil_n(c, nmoy, prm):
    rp, an, nped, nsep = prm["radius_plasma_pedestal_density_norm"], prm["alphan"], \
        prm["nd_plasma_pedestal_electron"], prm["nd_plasma_separatrix_electron"]
    f = lambda n0: [nped + (n0 - nped) * (1 - (r / rp) ** 2) ** an if r <= rp else
                    nsep + (nped - nsep) * (1 - r) / (1 - rp) for r in RHO]
    return f(resoudre(lambda n0: vol_moy(f(n0)) - nmoy, nped, 3 * nmoy))


def profil_t(tmoy, prm):
    rp, at, tb, tped, tsep = prm["radius_plasma_pedestal_temp_norm"], prm["alphat"], prm["tbeta"], \
        prm["temp_plasma_pedestal_kev"], prm["temp_plasma_separatrix_kev"]
    f = lambda t0: [tped + (t0 - tped) * (1 - (r / rp) ** tb) ** at if r <= rp else
                    tsep + (tped - tsep) * (1 - r) / (1 - rp) for r in RHO]
    return f(resoudre(lambda t0: vol_moy(f(t0)) - tmoy, tped, 6 * tmoy))


def resoudre(g, a, b):
    for _ in range(80):
        m = 0.5 * (a + b)
        if g(a) * g(m) <= 0:
            b = m
        else:
            a = m
    return 0.5 * (a + b)


def tau98(ip, p, n19, kappa, m=2.5):
    return 0.0562 * ip**0.93 * B0**0.15 * p**-0.69 * n19**0.41 * m**0.19 * R0**1.97 * EPS**0.58 * kappa**0.78


def sigv_dt(t):
    bg, mrc2 = 34.3827, 1124656.0
    c = [1.17302e-9, 1.51361e-2, 7.51886e-2, 4.60643e-3, 1.35000e-2, -1.06750e-4, 1.36600e-5]
    theta = t / (1 - t * (c[1] + t * (c[3] + t * c[5])) / (1 + t * (c[2] + t * (c[4] + t * c[6]))))
    xi = (bg ** 2 / (4 * theta)) ** (1 / 3)
    return c[0] * theta * math.sqrt(xi / (mrc2 * t ** 3)) * math.exp(-3 * xi) * 1e-6


def composition(zeff):
    """Charge effective de l'argon deduite de Zeff (neutralite + definition de Zeff), He et Be complets."""
    a, b = F_AR, -F_AR
    c = 1 - 2 * F_HE - 4 * F_BE + 4 * F_HE + 16 * F_BE - zeff
    z = (-b + math.sqrt(b * b - 4 * a * c)) / (2 * a)
    f_fuel = 1 - 2 * F_HE - 4 * F_BE - z * F_AR
    return z, f_fuel, f_fuel + F_HE + F_BE + F_AR


pts = {}
for l in open(JSONL):
    d = json.loads(l)
    if d.get("statut") == "ok":
        pts[d["nom"]] = d
p = pts["rr10"]
prm = p["params"]
tie = prm.get("f_temp_plasma_ion_electron", 0.909)

print("1) Profils a piedestal de PROCESS reconstruits (028/rr10 = 027/ped_rr10)")
ne = profil_n(None, p["ne_m3"], prm)
te = profil_t(p["Te_keV"], prm)
z_ar, f_fuel, f_ions = composition(p["Zeff"])
nl = simpson(ne)
te_n = vol_moy([a * b for a, b in zip(ne, te)]) / vol_moy(ne)
print(f"   n0 {ne[0]/1e20:.4f}e20, <n> {vol_moy(ne)/1e20:.4f}e20, n ligne {nl/1e20:.4f}e20 -> n_ligne/<n> = {nl/vol_moy(ne):.4f}")
print(f"   T0 {te[0]:.3f} keV, <Te> volumique {vol_moy(te):.3f} keV, <Te> ponderee en densite {te_n:.3f} keV"
      f" (rapport {te_n/vol_moy(te):.4f})")
print(f"   composition (Zeff {p['Zeff']:.4f}) : Z_Ar {z_ar:.2f}, n_DT/ne {f_fuel:.4f}, ni/ne {f_ions:.4f}")
w_th = 1.5 * vol_moy([n * t * (1 + f_ions * tie) for n, t in zip(ne, te)]) * KEV * p["V_m3"] / 1e6
rr = vol_moy([(f_fuel * n / 2) ** 2 * sigv_dt(tie * t) for n, t in zip(ne, te)])
pf = rr * E_DT * p["V_m3"] / 1e6
print(f"   W thermique a la main {w_th:.2f} MJ ; W_J de PROCESS {p['W_J']/1e6:.2f} MJ (rapport {p['W_J']/1e6/w_th:.4f},"
      f" le reste = alphas rapides, beta total) ")
print(f"   Pfus a la main {pf:.2f} MW ; PROCESS {p['Pfus_MW']:.2f} MW ({pf/p['Pfus_MW']-1:+.2%})")

print()
print("2) tau98 de PROCESS (tau_E/H) contre IPB98(y,2) a la main, 16 points de 028")
print(f"   {'nom':12s} {'n_l/<n>':>8s} {'tau/H P':>8s} {'n ligne':>8s} {'n vol':>8s}")
ec_l, ec_v = [], []
for nom, d in pts.items():
    nn = profil_n(None, d["ne_m3"], d["params"])
    lv = simpson(nn) / vol_moy(nn)
    k_a = d["V_m3"] / (2 * math.pi**2 * R0 * A_MIN**2)
    tp = d["tauE_s"] / d["H"]
    tl = tau98(d["Ip_MA"], d["Ploss_MW"], d["ne_m3"] / 1e19 * lv, k_a)
    tv = tau98(d["Ip_MA"], d["Ploss_MW"], d["ne_m3"] / 1e19, k_a)
    ec_l.append(tl / tp - 1)
    ec_v.append(tv / tp - 1)
    print(f"   {nom:12s} {lv:8.4f} {tp:8.4f} {tl/tp-1:+8.3%} {tv/tp-1:+8.3%}")
print(f"   n ligne : ecart {min(ec_l):+.3%} .. {max(ec_l):+.3%} ; n volumique : {min(ec_v):+.3%} .. {max(ec_v):+.3%}")
print("   (M 2,5 et kappa_a = V/(2 pi^2 R a^2), comme pour SPARC et ARC)")

print()
print("3) H98 implicite du point publie (tableau 1 : n volumique 10,1e19, kappa_a de V 831 m3)")
k_pub = PUB["vol"] / (2 * math.pi**2 * R0 * A_MIN**2)
lv = nl / vol_moy(ne)
pa = PUB["pfus"] * 3.52 / 17.59
w_moy = 1.5 * (PUB["ne"] * PUB["te"] + f_ions * PUB["ne"] * PUB["ti"]) * KEV * PUB["vol"] / 1e6
print(f"   kappa_a publie (V 831 m3) = {k_pub:.4f} ; PROCESS (V {p['V_m3']:.1f} m3) = {p['V_m3']/(2*math.pi**2*R0*A_MIN**2):.4f}")
print(f"   W tire des moyennes du tableau 1,5 (<ne><Te> + <ni><Ti>) V = {w_moy:.1f} MJ (le tableau ne donne pas W ;"
      f" a la ponderation des profils pres, c = {te_n/vol_moy(te):.4f})")
pertes = [("W_moy/tau_E", w_moy / PUB["tau"]),
          ("Palpha+Paux-Prad (tout le rayonnement)", pa + PUB["paux"] - PUB["prad"]),
          ("Palpha+Paux (aucun rayonnement)", pa + PUB["paux"])]
for plab, pp in pertes:
    for nlab, nf in [("n volumique", 1.0), ("n ligne (profil 027)", lv)]:
        t = tau98(PUB["ip"], pp, PUB["ne"] / 1e19 * nf, k_pub)
        print(f"   P_loss {plab:40s} {pp:6.2f} MW, {nlab:22s} : tau98 {t:.4f} s -> H98 implicite {PUB['tau']/t:.4f}")

print()
print("4) Decomposition tau_E PROCESS / tau_E publie (entrees publiees : n ligne, P_loss = W_moy/tau_E)")
k_pr = p["V_m3"] / (2 * math.pi**2 * R0 * A_MIN**2)
pp = w_moy / PUB["tau"]
t_pub = tau98(PUB["ip"], pp, PUB["ne"] / 1e19 * lv, k_pub)
h_imp = PUB["tau"] / t_pub
fac = [(f"Ip ({p['Ip_MA']:.3f}/15)^0,93", (p["Ip_MA"] / PUB["ip"]) ** 0.93),
       (f"kappa_a ({k_pr:.4f}/{k_pub:.4f})^0,78", (k_pr / k_pub) ** 0.78),
       (f"P_loss ({p['Ploss_MW']:.2f}/{pp:.2f})^-0,69", (p["Ploss_MW"] / pp) ** -0.69),
       ("1/H98 implicite", 1 / h_imp)]
prod = 1.0
for lab, f in fac:
    prod *= f
    print(f"     {lab:34s} x {f:.4f}")
print(f"   produit {prod:.4f} ; tau_E PROCESS / publie = {p['tauE_s']/PUB['tau']:.4f} (residu {p['tauE_s']/PUB['tau']/prod:.4f})")
print(f"   P_loss PROCESS {p['Ploss_MW']:.2f} MW = Palpha {p['Palpha_MW']:.2f} + Pinj {p['Pinj_MW']:.2f} + Pohm {p['Pohm_MW']:.2f}"
      f" - rayonnement de coeur retire {p['Prad_coeur_soustrait_MW']:.2f} - alphas perdus ;"
      f" publie : Palpha {pa:.2f} + Paux 40")
print(f"   P_loss qui redonne tau_E 3,7 s a H 1 (entrees PROCESS, n ligne) : "
      f"{p['Ploss_MW'] * (PUB['tau']/p['tauE_s']) ** (-1/0.69):.2f} MW")

print()
print("5) <Te> : convention")
print(f"   tableau 1 : 8,8 keV « volume-averaged » ; PROCESS volumique {p['Te_keV']:.3f} keV ({p['Te_keV']/PUB['te']-1:+.2%}) ;"
      f" pondere en densite {te_n:.3f} keV ({te_n/PUB['te']-1:+.2%})")
print(f"   Pfus a <Te> 8,8 keV volumique, profils de 027 (a la main) : ", end="")
te88 = profil_t(PUB["te"], prm)
rr = vol_moy([(f_fuel * n / 2) ** 2 * sigv_dt(tie * t) for n, t in zip(ne, te88)])
print(f"{rr*E_DT*p['V_m3']/1e6:.2f} MW (V PROCESS {p['V_m3']:.1f}) ; {rr*E_DT*PUB['vol']/1e6:.2f} MW (V 831)")

print()
print("6) W « publie » 321 MJ : moyennes du tableau sans ponderation ; avec la ponderation des profils de 027")
c = te_n / vol_moy(te)
w_prof = w_moy * c
pp2 = w_prof / PUB["tau"]
t2 = tau98(PUB["ip"], pp2, PUB["ne"] / 1e19 * lv, k_pub)
print(f"   W = {w_moy:.1f} x {c:.4f} = {w_prof:.1f} MJ -> P_loss {pp2:.2f} MW -> H98 implicite {PUB['tau']/t2:.4f} (n ligne)")
for lab, pl in [("W_moy", w_moy / PUB["tau"]), ("W profils", pp2)]:
    ret = pa + PUB["paux"] - pl
    print(f"   rayonnement retire implicite ({lab}) : {pa:.2f} + 40 - {pl:.2f} = {ret:.2f} MW = {ret/PUB['prad']:.1%} de Prad 47 MW")
