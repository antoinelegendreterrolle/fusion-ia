"""A-04f : chiffres de analyse.md, recalculés depuis resultats.csv (055), ../052_arc_bootstrap_cale/resultats.csv
et ../049_arc_calage_h98/resultats.csv.   python -I verif_055.py > verif_055.txt"""
import csv
from pathlib import Path

ICI = Path(__file__).resolve().parent
PFUS, Q, PINJ, FBS, BN, TE, V = 525.0, 525.0 / 38.6, 38.6, 0.63, 2.59, 14.0, 141.0  # Sorbom 2015, tableau 1
R = {r["nom"]: r for r in csv.DictReader((ICI / "resultats.csv").open())}
R52 = {r["nom"]: r for r in csv.DictReader((ICI.parent / "052_arc_bootstrap_cale" / "resultats.csv").open())}
R49 = {r["nom"]: r for r in csv.DictReader((ICI.parent / "049_arc_calage_h98" / "resultats.csv").open())}


def f(r, k):
    return float(r[k])


def ec(v, ref):
    return f"{100 * (v / ref - 1):+.1f} %"


def ecart_max(c, a):
    communes = [k for k in a if k in c and k not in ("nom", "duree_s", "depart_de")]
    num, txt = [], []
    for k in communes:
        try:
            x, y = float(c[k]), float(a[k])
            num.append(abs(x / y - 1) if y else abs(x))
        except ValueError:
            if c[k] != a[k]:
                txt.append(k)
    return len(communes), max(num), txt


print("Cible : Pfus 525 MW, Q 13,601, Pinj 38,6 MW, fBS 0,63, betaN 2,59, <T> 14 keV, V 141 m3")
print("faisables :", sum(r["faisable"] == "True" for r in R.values()), "/", len(R))

print("\n1. Controles contre 052/wes_* (colonnes communes, ecart relatif max) :")
for n55, n52 in [("q95_5_6", "wes_h1_80"), ("a_h1_80", "wes_h1_80"), ("a_h1_90", "wes_h1_90"),
                 ("a_h2_00", "wes_h2_00"), ("a_h2_10", "wes_h2_10")]:
    n, m, t = ecart_max(R[n55], R52[n52])
    print(f"   {n55:8s} vs 052/{n52:9s} : {n} colonnes, ecart max {m:.2e}, texte different {t}")

print("\n2. Toutes les configurations :")
for n, r in sorted(R.items()):
    print(f"   {n:10s} H {f(r,'H'):.2f} Ip {f(r,'Ip_MA'):.3f} V {f(r,'V_m3'):.2f} Pfus {f(r,'Pfus_MW'):7.2f} ({ec(f(r,'Pfus_MW'),PFUS)}) "
          f"Q {f(r,'Q'):6.3f} ({ec(f(r,'Q'),Q)}) Pinj {f(r,'Pinj_MW'):5.2f} ({ec(f(r,'Pinj_MW'),PINJ)}) "
          f"fBS {f(r,'fBS'):.4f} ({ec(f(r,'fBS'),FBS)}) bN {f(r,'betaN'):.3f} ({ec(f(r,'betaN'),BN)}) "
          f"Te {f(r,'Te_keV'):.2f} alphaj {f(r,'alphaj'):.4f} ok15 {abs(f(r,'Pfus_MW')/PFUS-1)<=0.15 and abs(f(r,'Q')/Q-1)<=0.15}")

print("\n3. Interpolation lineaire en H98 au point Pfus = 525 MW :")
COLS = ["Q", "Pinj_MW", "fBS", "betaN", "Te_keV", "alphaj", "V_m3", "Ip_MA"]
REF = {"Q": Q, "Pinj_MW": PINJ, "fBS": FBS, "betaN": BN, "Te_keV": TE, "V_m3": V}
for s in ["a_h", "k_h", "t_h", "he3_h"]:
    pts = sorted((f(r, "H"), r) for n, r in R.items() if n.startswith(s))
    for (h1, r1), (h2, r2) in zip(pts, pts[1:]):
        p1, p2 = f(r1, "Pfus_MW"), f(r2, "Pfus_MW")
        if p1 <= PFUS <= p2:
            w = (PFUS - p1) / (p2 - p1)
            h = h1 + w * (h2 - h1)
            out = [f"H98 {h:.3f} ({ec(h,1.8)})"]
            for k in COLS:
                v = f(r1, k) + w * (f(r2, k) - f(r1, k))
                out.append(f"{k} {v:.4g}" + (f" ({ec(v,REF[k])})" if k in REF else ""))
            print(f"   {s[:-2]:4s} entre {r1['nom']} et {r2['nom']} : " + ", ".join(out))
            break
    else:
        print(f"   {s[:-2]:4s} : 525 MW hors plage ({pts[0][1]['nom']} {f(pts[0][1],'Pfus_MW'):.2f} MW)")

print("\n4. Fenetre H98 ou Pfus et Q sont a +-15 % (interpolation lineaire, pas 0,001) :")
for s in ["a_h", "k_h", "t_h", "he3_h"]:
    pts = sorted((f(r, "H"), r) for n, r in R.items() if n.startswith(s))
    hs = []
    for (h1, r1), (h2, r2) in zip(pts, pts[1:]):
        for i in range(0, 1001):
            w = i / 1000
            p = f(r1, "Pfus_MW") + w * (f(r2, "Pfus_MW") - f(r1, "Pfus_MW"))
            q = f(r1, "Q") + w * (f(r2, "Q") - f(r1, "Q"))
            if abs(p / PFUS - 1) <= 0.15 and abs(q / Q - 1) <= 0.15:
                hs.append(h1 + w * (h2 - h1))
    print(f"   {s[:-2]:4s} : " + (f"{min(hs):.3f} - {max(hs):.3f} (plage calculee {pts[0][0]:.2f}-{pts[-1][0]:.2f})" if hs else "vide"))

print("\n5. Effet de Wesson par lecture, a H98 egal (055 contre 049, alphaj 1,0 par defaut) :")
for n in sorted(R):
    if n in R49 and R49[n]["statut"] == "ok":
        a, b = R[n], R49[n]
        print(f"   {n:10s} Pfus {f(b,'Pfus_MW'):.2f} -> {f(a,'Pfus_MW'):.2f} ({ec(f(a,'Pfus_MW'),f(b,'Pfus_MW'))}), "
              f"Q {f(b,'Q'):.3f} -> {f(a,'Q'):.3f}, Pinj {f(b,'Pinj_MW'):.2f} -> {f(a,'Pinj_MW'):.2f}, "
              f"V {f(b,'V_m3'):.2f} -> {f(a,'V_m3'):.2f}")

print("\n6. Contraintes violees (nombre de configurations) :")
cpt = {}
for r in R.values():
    for c in [x.strip() for x in r["violees"].split("|") if x.strip()]:
        cpt[c] = cpt.get(c, 0) + 1
for c, k in sorted(cpt.items(), key=lambda x: -x[1]):
    print(f"   {k:2d}  {c}")
