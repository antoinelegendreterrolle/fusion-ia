"""A-04b / campagne 049 : lecture de resultats.csv (pas une simulation).
1) Controle : a_h1_80 contre q95_5_6 de 047 (colonnes communes, egalite exacte).
2) Pour chaque lecture (a, k, t, he3) : ecarts a la cible (Pfus 525 MW, Q 13,6 ; Sorbom 2015, tableau 1),
   H98 interpole lineairement ou Pfus = 525 MW, Q et <Te> en ce point, fenetre de H98 ou Pfus ET Q sont a +-15 %.
3) fBS deduit de Pinj par la relation de la base (references/arc_IN.DAT, l. 132-134) :
   P_CD = Pinj - 0,1 MW = (1 - fBS) Ip n20 R0 / gamma_CD, gamma_CD = 0,32, n20 = 1,3, R0 = 3,3 m.
   C'est une deduction, pas une sortie de PROCESS.
Lancer : python3 -I verif_049.py"""
import csv
from pathlib import Path

ICI = Path(__file__).resolve().parent
PF, Q0, TOL = 525.0, 525.0 / 38.6, 0.15
rows = {r["nom"]: r for r in csv.DictReader(open(ICI / "resultats.csv"))}
r047 = {r["nom"]: r for r in csv.DictReader(open(ICI.parent / "047_arc_eval_v2" / "resultats.csv"))}


def f(r, c):
    return float(r[c])


print("1) Controle a_h1_80 vs 047/q95_5_6 :")
diff = [c for c in rows["a_h1_80"] if c in r047["q95_5_6"] and c not in ("nom", "depart_de", "duree_s")
        and rows["a_h1_80"][c] != r047["q95_5_6"][c]]
print("   colonnes differentes :", diff or "aucune")


def fbs(r):
    return 1 - (f(r, "Pinj_MW") - 0.1) * 0.32 / (f(r, "Ip_MA") * 1.3 * 3.3)


def interp(x0, x1, y0, y1, y):
    return x0 + (y - y0) * (x1 - x0) / (y1 - y0)


print(f"2) Cible Pfus {PF} MW, Q {Q0:.3f}, <T> 14 keV, betaN 2,59, fBS 0,63")
for pre in ["a", "k", "t", "he3"]:
    pts = sorted([r for n, r in rows.items() if n.startswith(pre + "_")], key=lambda r: f(r, "H"))
    print(f"   lecture {pre} :")
    for r in pts:
        print(f"     H {f(r,'H'):.2f} Pfus {f(r,'Pfus_MW'):7.2f} ({f(r,'Pfus_MW')/PF-1:+6.1%}) Q {f(r,'Q'):6.2f} "
              f"({f(r,'Q')/Q0-1:+6.1%}) Te {f(r,'Te_keV'):6.2f} betaN {f(r,'betaN'):.3f} Pinj {f(r,'Pinj_MW'):6.2f} fBS {fbs(r):.3f}")
    for a, b in zip(pts, pts[1:]):
        if (f(a, "Pfus_MW") - PF) * (f(b, "Pfus_MW") - PF) <= 0:
            h = interp(f(a, "H"), f(b, "H"), f(a, "Pfus_MW"), f(b, "Pfus_MW"), PF)
            t = (h - f(a, "H")) / (f(b, "H") - f(a, "H"))
            lin = lambda c: f(a, c) + t * (f(b, c) - f(a, c))
            print(f"     -> Pfus = 525 MW a H98 = {h:.3f} : Q {lin('Q'):.2f} ({lin('Q')/Q0-1:+.1%}), Te {lin('Te_keV'):.2f} keV, "
                  f"betaN {lin('betaN'):.3f} ({lin('betaN')/2.59-1:+.1%}), Pinj {lin('Pinj_MW'):.2f} MW")
    # fenetre : Pfus >= (1-TOL) PF et Q <= (1+TOL) Q0 (les deux croissent avec H)
    lo = hi = None
    for a, b in zip(pts, pts[1:]):
        if lo is None and f(a, "Pfus_MW") < (1 - TOL) * PF <= f(b, "Pfus_MW"):
            lo = interp(f(a, "H"), f(b, "H"), f(a, "Pfus_MW"), f(b, "Pfus_MW"), (1 - TOL) * PF)
        if hi is None and f(a, "Q") <= (1 + TOL) * Q0 < f(b, "Q"):
            hi = interp(f(a, "H"), f(b, "H"), f(a, "Q"), f(b, "Q"), (1 + TOL) * Q0)
    if lo is None and f(pts[0], "Pfus_MW") >= (1 - TOL) * PF:
        lo = f"<= {f(pts[0], 'H'):.2f}"
    print(f"     -> fenetre Pfus et Q a +-15 % : H98 de {lo if isinstance(lo, str) or lo is None else f'{lo:.3f}'} "
          f"a {hi if hi is None else f'{hi:.3f}'}" + ("  (VIDE)" if isinstance(lo, float) and hi is not None and lo > hi else ""))
