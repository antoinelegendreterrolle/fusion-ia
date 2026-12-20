"""A-04e : chiffres de analyse.md, recalculés depuis resultats.csv (052) et ../049_arc_calage_h98/resultats.csv.
python -I verif_052.py > verif_052.txt"""
import csv
from pathlib import Path

ICI = Path(__file__).resolve().parent
PFUS, Q, PINJ, FBS, BN, TE = 525.0, 525.0 / 38.6, 38.6, 0.63, 2.59, 14.0  # Sorbom 2015, tableau 1
R = {r["nom"]: r for r in csv.DictReader((ICI / "resultats.csv").open())}
R49 = {r["nom"]: r for r in csv.DictReader((ICI.parent / "049_arc_calage_h98" / "resultats.csv").open())}
COLS = ["Pfus_MW", "Q", "Pinj_MW", "fBS", "betaN", "Te_keV", "Ip_MA"]


def f(r, k):
    return float(r[k])


def ec(v, ref):
    return f"{100 * (v / ref - 1):+.1f} %"


print("Cible : Pfus 525 MW, Q 13,601, Pinj 38,6 MW, fBS 0,63, betaN 2,59, <T> 14 keV")
print("\n1. Controle ctl_h1_80 contre 049/a_h1_80 (colonnes communes, ecart relatif max) :")
c, a = R["ctl_h1_80"], R49["a_h1_80"]
communes = [k for k in a if k in c and k not in ("nom", "duree_s", "depart_de")]
num = []
for k in communes:
    try:
        num.append(abs(float(c[k]) / float(a[k]) - 1) if float(a[k]) else abs(float(c[k])))
    except ValueError:
        if c[k] != a[k]:
            print("   texte different :", k)
print(f"   {len(communes)} colonnes, ecart numerique max {max(num):.2e}")
print("   faisables :", sum(r["faisable"] == "True" for r in R.values()), "/", len(R))

print("\n2. Toutes les configurations (ecarts a la cible) :")
for n, r in sorted(R.items()):
    print(f"   {n:12s} H {f(r,'H'):.2f} Pfus {f(r,'Pfus_MW'):8.2f} ({ec(f(r,'Pfus_MW'),PFUS)}) Q {f(r,'Q'):6.3f} ({ec(f(r,'Q'),Q)}) "
          f"Pinj {f(r,'Pinj_MW'):6.2f} ({ec(f(r,'Pinj_MW'),PINJ)}) fBS {f(r,'fBS'):.4f} ({ec(f(r,'fBS'),FBS)}) "
          f"betaN {f(r,'betaN'):.3f} Te {f(r,'Te_keV'):.2f} alphaj {f(r,'alphaj'):.4f} "
          f"dans+-15% {abs(f(r,'Pfus_MW')/PFUS-1)<=0.15 and abs(f(r,'Q')/Q-1)<=0.15}")

print("\n3. Interpolation lineaire en H98 au point Pfus = 525 MW :")
SERIES = {"aj": ("aj_h", R), "wes": ("wes_h", R), "he3aj": ("he3aj_h", R), "sau": ("sau_h", R), "049/a": ("a_h", R49)}
for s, (pre, src) in SERIES.items():
    pts = sorted((f(r, "H"), r) for n, r in src.items() if n.startswith(pre) and not (s == "aj" and n.startswith("ajx")))
    if s == "049/a":
        pts = [(h, r) for h, r in pts if r["nom"].startswith("a_h")]
    ok = False
    for (h1, r1), (h2, r2) in zip(pts, pts[1:]):
        p1, p2 = f(r1, "Pfus_MW"), f(r2, "Pfus_MW")
        if p1 <= PFUS <= p2:
            t = (PFUS - p1) / (p2 - p1)
            v = {k: f(r1, k) + t * (f(r2, k) - f(r1, k)) for k in COLS + ["H"] if k in r1}
            fb = f"fBS {v['fBS']:.4f} ({ec(v['fBS'], FBS)})" if "fBS" in v else ""
            print(f"   {s:6s} H98 {v['H']:.3f} : Q {v['Q']:.3f} ({ec(v['Q'], Q)}), Pinj {v['Pinj_MW']:.2f} ({ec(v['Pinj_MW'], PINJ)}), "
                  f"{fb} betaN {v['betaN']:.3f} ({ec(v['betaN'], BN)}), Te {v['Te_keV']:.2f} ({ec(v['Te_keV'], TE)})")
            ok = True
    if not ok:
        print(f"   {s:6s} Pfus 525 MW non atteint sur la plage calculee (max {max(f(r,'Pfus_MW') for _, r in pts):.2f} MW)")

print("\n4. Fenetre H98 ou Pfus et Q sont tous deux a +-15 % (bornes par interpolation lineaire) :")
for s, (pre, src) in SERIES.items():
    pts = sorted((f(r, "H"), r) for n, r in src.items() if n.startswith(pre))
    hs = []
    for (h1, r1), (h2, r2) in zip(pts, pts[1:]):
        for k in range(101):
            t = k / 100
            p = f(r1, "Pfus_MW") + t * (f(r2, "Pfus_MW") - f(r1, "Pfus_MW"))
            q = f(r1, "Q") + t * (f(r2, "Q") - f(r1, "Q"))
            if abs(p / PFUS - 1) <= 0.15 and abs(q / Q - 1) <= 0.15:
                hs.append(h1 + t * (h2 - h1))
    print(f"   {s:6s} " + (f"{min(hs):.3f} - {max(hs):.3f}" if hs else "vide") + f" (plage calculee {pts[0][0]:.2f}-{pts[-1][0]:.2f})")

print("\n5. Effet du bootstrap a H98 egal (1,80) :")
for n in ["ctl_h1_80", "aj_h1_80", "wes_h1_80", "sau_h1_80"]:
    r = R[n]
    print(f"   {n:10s} fBS {f(r,'fBS'):.4f} Pinj {f(r,'Pinj_MW'):.2f} Pfus {f(r,'Pfus_MW'):.2f} ({ec(f(r,'Pfus_MW'), f(R['ctl_h1_80'],'Pfus_MW'))} vs ctl) Q {f(r,'Q'):.3f}")
print("\n6. Contraintes violees signalees (identiques au controle ?) :")
for n, r in sorted(R.items()):
    print(f"   {n:12s} {r['violees']}")
