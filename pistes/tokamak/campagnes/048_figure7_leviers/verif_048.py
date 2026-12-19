"""A-05i9 / A-05e, campagne 048 : lecture de resultats.csv (pas une simulation).
1) Controles : ref et c7 contre 045 (R0, capex, egalite exacte des chaines).
2) Pour chaque levier, capex de la figure 7 (048) contre la figure R0 (044), meme valeur du levier :
   chaine f7_* (depart du pas precedent) et depart parallele p7_* depuis c7.
Lancer : python3 -I verif_048.py"""
import csv
from pathlib import Path

ICI = Path(__file__).resolve().parent
lit = lambda d: {r["nom"]: r for r in csv.DictReader(open(ICI.parent / d / "resultats.csv"))}
r48, r45, r44 = lit("048_figure7_leviers"), lit("045_figure_merite_cout"), lit("044_hfact_q95_densite_branche_basse")
print("1) Controles 048 vs 045 :")
for n in ["ref", "c7"]:
    print(f"   {n} : R0 {r48[n]['R0_m']} / {r45[n]['R0_m']} ; capex {r48[n]['capex_MUSD1990']} / {r45[n]['capex_MUSD1990']}")
print("2) Leviers : capex 048 (figure 7) vs 044 (figure R0), Pnet 400 MWe")
print("   levier      | 048 nom      R0     capex    Pinj  | 044 nom     R0     capex    Pinj  | ecart capex")
paires = []
for v in [1.05, 1.10, 1.15, 1.20, 1.25, 1.30, 1.35, 1.40, 1.50, 1.60, 1.70, 1.80, 1.90, 2.00]:
    s = f"{v:.2f}".replace(".", "_")
    paires.append((f"dn x{v:.2f}", f"f7_dn{s}", f"l_dn{s}"))
    if v in (1.25, 1.50, 2.00):
        paires.append((f"dn x{v:.2f}", f"p7_dn{s}", f"l_dn{s}"))
for v in [2.90, 2.80, 2.70, 2.60, 2.50, 2.45, 2.40, 2.35, 2.30, 2.25, 2.20, 2.15, 2.10, 2.05, 2.00]:
    s = f"{v:.2f}".replace(".", "_")
    paires.append((f"q95 {v:.2f}", f"f7_q{s}", f"l_q{s}"))
    if v in (2.50, 2.25, 2.00):
        paires.append((f"q95 {v:.2f}", f"p7_q{s}", f"l_q{s}"))
for i in range(118, 85, -2):
    paires.append((f"H {i/100:.2f}", f"f7_h{i:03d}", f"l_c{i:03d}"))
g = lambda r, c: float(r[c]) if r and r.get(c) else float("nan")
for lab, a, b in paires:
    A, B = r48.get(a), r44.get(b)
    if A is None or A["faisable"] != "True":
        print(f"   {lab:12s} | {a:12s} {A['statut'] if A else 'absent'}")
        continue
    ca, cb = g(A, "capex_MUSD1990"), g(B, "capex_MUSD1990")
    print(f"   {lab:12s} | {a:12s} {g(A,'R0_m'):.4f} {ca:8.2f} {g(A,'Pinj_MW'):6.2f} | {b:10s} {g(B,'R0_m'):.4f} {cb:8.2f} {g(B,'Pinj_MW'):6.2f} | {ca/cb-1:+.2%}")
c7 = g(r48["c7"], "capex_MUSD1990")
print("3) Gains de capex relatifs a c7 (10552,59) :")
for n in ["f7_dn1_20", "f7_dn1_90", "p7_dn2_00", "f7_q2_60", "f7_q2_25", "f7_q2_00", "p7_q2_00", "f7_h100", "f7_h086"]:
    print(f"   {n:10s} capex {g(r48[n],'capex_MUSD1990'):8.2f} ({g(r48[n],'capex_MUSD1990')/c7-1:+.2%}) R0 {g(r48[n],'R0_m'):.4f} B0 {g(r48[n],'B0_T'):.3f}")
