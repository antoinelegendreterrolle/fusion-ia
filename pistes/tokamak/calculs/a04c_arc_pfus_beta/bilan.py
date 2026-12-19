"""A-04c : d'ou vient l'ecart de Pfus/betaN^2 entre ARC publie (Sorbom 2015) et PROCESS (049) ?

Calcul a la main, sans PROCESS :
  profils paraboliques n = n0 (1-rho^2)^an, T = T0 (1-rho^2)^aT (an 0,38, aT 0,93, Ti = Te),
  volume dV = V 2 rho drho, reactivite D-T de Bosch & Hale 1992 (Nucl. Fusion 32 611),
  composition de la base references/arc_IN.DAT (He 5 %, O 0,18 %, Zeff 1,2008).
Etape 1 : le modele doit redonner Pfus, W et Palpha de PROCESS sur les 19 points de 049.
Etape 2 : il evalue le point publie (<n> 1,3e20, <T> 14 keV, V 141 m3) et decompose l'ecart.
Lancer : python3 -I bilan.py > bilan.txt
"""
import json
import math
from pathlib import Path

ICI = Path(__file__).resolve().parent
JSONL = ICI.parents[1] / "campagnes" / "049_arc_calage_h98" / "resultats.jsonl"
KEV = 1.602176634e-16  # J
MU0 = 4e-7 * math.pi
E_DT = 17.589e3 * KEV  # J par reaction (17,589 MeV)
E_ALPHA = 3.5e3 * KEV
AN, AT = 0.38, 0.93      # arc_IN.DAT (tableau 1 de Sorbom 2015)
A_MIN, B0 = 1.13, 9.2    # tableau 1 de Sorbom 2015


def sigv_dt(t):
    """<sigma v> D-T en m3/s, Bosch & Hale 1992 (t en keV, valable 0,2-100 keV)."""
    bg, mrc2 = 34.3827, 1124656.0
    c = [1.17302e-9, 1.51361e-2, 7.51886e-2, 4.60643e-3, 1.35000e-2, -1.06750e-4, 1.36600e-5]
    theta = t / (1 - t * (c[1] + t * (c[3] + t * c[5])) / (1 + t * (c[2] + t * (c[4] + t * c[6]))))
    xi = (bg ** 2 / (4 * theta)) ** (1 / 3)
    return c[0] * theta * math.sqrt(xi / (mrc2 * t ** 3)) * math.exp(-3 * xi) * 1e-6


def moyenne(f, n=4000):
    """<f> volumique = int_0^1 f(rho) 2 rho drho (milieux)."""
    s = 0.0
    for i in range(n):
        r = (i + 0.5) / n
        s += f(r) * 2 * r / n
    return s


def point(ne_moy, t_moy, vol, f_he=0.05, f_o=0.0018, ti_te=1.0):
    n0, t0 = ne_moy * (1 + AN), t_moy * (1 + AT)
    f_fuel = 1 - 2 * f_he - 8 * f_o          # neutralite : ne = n_DT + 2 n_He + 8 n_O
    f_ions = f_fuel + f_he + f_o
    prof = lambda r: (1 - r * r)
    rr = moyenne(lambda r: (f_fuel * n0 * prof(r) ** AN / 2) ** 2 * sigv_dt(ti_te * t0 * prof(r) ** AT))
    pfus = rr * E_DT * vol / 1e6
    nt = moyenne(lambda r: n0 * prof(r) ** AN * t0 * prof(r) ** AT)  # <ne Te> en m-3 keV
    p_th = (1 + f_ions * ti_te) * nt * KEV                           # Pa
    return {"Pfus": pfus, "Palpha": pfus * 3.5 / 17.589, "W": 1.5 * p_th * vol / 1e6, "p_th": p_th,
            "f_fuel": f_fuel, "f_ions": f_ions}


def beta_n(p, ip_ma, b2=B0 ** 2):
    return 100 * 2 * MU0 * p / b2 * A_MIN * B0 / ip_ma


print("Etape 1 : modele a la main contre PROCESS (049, 19 points)")
print(f"{'nom':10s} {'Te':>7s} {'Pfus P':>8s} {'Pfus m':>8s} {'ecart':>7s} {'W P':>7s} {'W m':>7s} {'ecart':>7s}"
      f" {'bN P':>6s} {'bN th':>6s} {'part non thermique':>18s}")
ecarts = []
for ligne in JSONL.read_text().splitlines():
    d = json.loads(ligne)
    f_he = d["params"].get("f_nd_alpha_thermal_electron", 0.05)
    m = point(d["ne_m3"], d["Te_keV"], d["V_m3"], f_he=f_he)
    ep = m["Pfus"] / d["Pfus_MW"] - 1
    ew = m["W"] / (d["W_J"] / 1e6) - 1
    ecarts.append((abs(ep), abs(ew)))
    # beta total PROCESS (iteration) / beta thermique du modele, meme champ
    bt_proc = d["solution"]["beta_total_vol_avg"]
    bn_th = d["betaN"] * (2 * MU0 * m["p_th"] / B0 ** 2) / bt_proc  # betaN si seule la pression thermique comptait (champ PROCESS)
    print(f"{d['nom']:10s} {d['Te_keV']:7.3f} {d['Pfus_MW']:8.2f} {m['Pfus']:8.2f} {100*ep:+6.2f}% "
          f"{d['W_J']/1e6:7.2f} {m['W']:7.2f} {100*ew:+6.2f}% {d['betaN']:6.3f} {bn_th:6.3f} "
          f"{100*(1-bn_th/d['betaN']):17.1f}%")
print(f"ecart max |Pfus| {100*max(e[0] for e in ecarts):.2f} %, |W| {100*max(e[1] for e in ecarts):.2f} %")

print("\nEtape 2 : point publie (Sorbom 2015, tableau 1 : <n> 1,3e20, <T> 14 keV, V 141 m3, Ip 7,8 MA, Pfus 525 MW, betaN 2,59)")
cas = [
    ("PROCESS a <T> 14 keV, V 138,06 (base, He 5 %)", 1.3e20, 14.0, 138.06, 0.05, 0.0018, 1.0),
    ("idem, V 141 publie", 1.3e20, 14.0, 141.0, 0.05, 0.0018, 1.0),
    ("V 141, He 3 %", 1.3e20, 14.0, 141.0, 0.03, 0.0018, 1.0),
    ("V 141, D-T pur (Zeff 1)", 1.3e20, 14.0, 141.0, 0.0, 0.0, 1.0),
    ("V 141, He 5 %, Ti/Te 1,1", 1.3e20, 14.0, 141.0, 0.05, 0.0018, 1.1),
]
for nom, n, t, v, fhe, fo, tr in cas:
    m = point(n, t, v, fhe, fo, tr)
    print(f"  {nom:45s} Pfus {m['Pfus']:7.1f} MW ({100*(m['Pfus']/525-1):+5.1f} %)  W {m['W']:6.1f} MJ  "
          f"betaN thermique {beta_n(m['p_th'], 7.8):5.3f}  Pfus/betaN_th^2 {m['Pfus']/beta_n(m['p_th'], 7.8)**2:5.1f} MW  f_DT {m['f_fuel']:.4f}")

# Etape 3 : a quel <T> le modele (= PROCESS) donne-t-il 525 MW a V 141 ?
lo, hi = 12.0, 18.0
for _ in range(60):
    mid = (lo + hi) / 2
    lo, hi = (mid, hi) if point(1.3e20, mid, 141.0)["Pfus"] < 525 else (lo, mid)
print(f"\nEtape 3 : 525 MW a V 141 m3, He 5 % : <T> = {lo:.3f} keV (publie 14)")
m = point(1.3e20, lo, 141.0)
print(f"  W {m['W']:.1f} MJ, betaN thermique {beta_n(m['p_th'], 7.8):.3f}")
