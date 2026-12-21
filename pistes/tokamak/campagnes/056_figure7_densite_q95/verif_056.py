"""A-05i10, campagne 056 : lecture de resultats.csv et resultats.jsonl (pas une simulation).
1) Controles : ref, c7, f7_q2_* et p7_dn2_00 contre 048.
2) Pour chaque point : R0, B0, capex, ecart a c7, q95 effectif (solution), marge <beta>, bornes TF atteintes.
3) Additivite des leviers densite x2,0 et q95.
Lancer : python3 -I verif_056.py"""
import csv
import json
from pathlib import Path

ICI = Path(__file__).resolve().parent
r56 = {r["nom"]: r for r in csv.DictReader(open(ICI / "resultats.csv"))}
j56 = {d["nom"]: d for d in map(json.loads, open(ICI / "resultats.jsonl"))}
r48 = {r["nom"]: r for r in csv.DictReader(open(ICI.parent / "048_figure7_leviers" / "resultats.csv"))}
g = lambda r, c: float(r[c])

print("1) Controles 056 vs 048 (R0, capex) :")
for n in ["ref", "c7", "f7_q2_90", "f7_q2_50", "f7_q2_30", "p7_dn2_00"]:
    a, b = r56[n], r48[n]
    print(f"   {n:10s} R0 {a['R0_m']} / {b['R0_m']} ; capex {g(a,'capex_MUSD1990'):.4f} / {g(b,'capex_MUSD1990'):.4f}"
          f" ; ecart {g(a,'capex_MUSD1990')/g(b,'capex_MUSD1990')-1:+.4%}")
c7 = g(r56["c7"], "capex_MUSD1990")


def marge(n, nom):
    for c in j56[n]["contraintes"]:
        if c["nom"] == nom:
            return c["marge"]
    return float("nan")


print("2) Points (capex relatif a c7 = %.2f)" % c7)
print("   nom               fais  R0     B0     capex    ecart    q95eff  betaN  marge<b>   ne/1e20 bornes")
for n in sorted(r56):
    r = r56[n]
    q = j56[n]["solution"].get("q95", float("nan"))
    b = [x for x in r["bornes_atteintes"].split(" | ") if x and x != "hfact (max)"]
    print(f"   {n:17s} {r['faisable'][:1]}  {g(r,'R0_m'):.4f} {g(r,'B0_T'):.3f} {g(r,'capex_MUSD1990'):8.2f} "
          f"{g(r,'capex_MUSD1990')/c7-1:+7.2%}  {q:.4f}  {g(r,'betaN'):.3f} {marge(n,'⟨β⟩ upper limit'):9.2e} "
          f"{g(r,'ne_m3')/1e20:.4f}  {', '.join(b)}")

print("3) Additivite (gains relatifs a c7) :")
gd = g(r56["p7_dn2_00"], "capex_MUSD1990") / c7
gq = g(r56["d_q2_00"], "capex_MUSD1990") / c7
best = min((g(r56[n], "capex_MUSD1990"), n) for n in r56)
print(f"   densite x2,0 seule (p7_dn2_00) : {gd-1:+.2%} ; q95 2,0 seul (d_q2_00) : {gq-1:+.2%}")
print(f"   produit attendu : {c7*gd*gq:.2f} ({gd*gq-1:+.2%}) ; meilleur point : {best[1]} {best[0]:.2f} ({best[0]/c7-1:+.2%})")
print(f"   gain du levier q95 a densite x2,0 : {best[0]/g(r56['p7_dn2_00'],'capex_MUSD1990')-1:+.2%}"
      f" (contre {gq-1:+.2%} a densite x1,0)")
