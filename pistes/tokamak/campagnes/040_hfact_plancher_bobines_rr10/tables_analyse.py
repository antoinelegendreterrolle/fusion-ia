"""Tableaux de l'analyse de la campagne 040 (A-05i4). Lancer : python -I tables_analyse.py"""
import csv, json, ast
from pathlib import Path
ICI = Path(__file__).resolve().parent
rows = {r["nom"]: r for r in csv.DictReader(open(ICI / "resultats.csv"))}
r039 = {r["nom"]: r for r in csv.DictReader(open(ICI.parent / "039_hfact_plancher_rr10" / "resultats.csv"))}
js = {}
for l in open(ICI / "resultats.jsonl"):
    d = json.loads(l); js[d["nom"]] = d
def lit(x): return ast.literal_eval(x) if isinstance(x, str) else x
def sol(n): return lit(js[n]["solution"])
def marges(n): return {x["id"]: x["marge"] for x in lit(js[n]["contraintes"])}
f = lambda n, k: float(rows[n][k])

communs = [k for k in rows if k in r039]
diff = [k for k in communs if any(rows[k][c] != r039[k][c] for c in ("R0_m", "coe_mUSD_kWh_1990", "Pfus_MW", "Pinj_MW", "Pnet_MW"))]
print(f"configs communes avec 039 : {len(communs)}, différentes : {diff}")
print("faisables :", sum(r["faisable"] == "True" for r in rows.values()), "/", len(rows))

R, C = f("ref_h", "R0_m"), f("ref_h", "coe_mUSD_kWh_1990")
R51, C51 = f("t_c051", "R0_m"), f("t_c051", "coe_mUSD_kWh_1990")
print("\n| config | départ | hfact | faisable | R0 (m) | ΔR0 vs t_c051 | coût | Δcoût vs t_c051 | Δcoût vs ref_h | capex | Pfus | dr_tf_nose_case | dr_cs | c_tf_turn (kA) | dr_tf_wp | ifail |")
print("|" + "---|" * 16)
for n in ["t_c052", "t_c051", "u_c0505", "u_c050", "v_c050", "n_c050", "d_c050", "nd_c051", "nd_c050", "nd_c049", "nd_c048", "nd_c047"]:
    s = sol(n)
    print(f"| {n} | {rows[n]['depart_de']} | {f(n,'H'):.4f} | {rows[n]['faisable']} | {f(n,'R0_m'):.5f} | {100*(f(n,'R0_m')/R51-1):+.2f} % | {f(n,'coe_mUSD_kWh_1990'):.2f} | {100*(f(n,'coe_mUSD_kWh_1990')/C51-1):+.2f} % | {100*(f(n,'coe_mUSD_kWh_1990')/C-1):+.2f} % | {f(n,'capex_MUSD1990'):.0f} | {f(n,'Pfus_MW'):.1f} | {s['dr_tf_nose_case']:.4f} | {s['dr_cs']:.4f} | {s['c_tf_turn']/1e3:.2f} | {s['dr_tf_wp_with_insulation']:.4f} | {js[n]['ifail']:.0f} |")

def ecart(a, b):
    sa, sb = sol(a), sol(b)
    return max(abs(sa[k]/sb[k]-1) for k in sa if k != "hfact" and sb[k] != 0)
print("\nÉcart relatif max du vecteur solution (hors hfact) :")
for a, b in (("u_c050", "u_c0505"), ("v_c050", "t_c051"), ("n_c050", "t_c051"), ("nd_c048", "nd_c049"), ("d_c050", "nd_c050")):
    print(f"  {a} vs {b} : {ecart(a, b):.2e}")
print(f"  d_c050 vs nd_c050 : R0 {100*(f('d_c050','R0_m')/f('nd_c050','R0_m')-1):+.5f} %, coût {100*(f('d_c050','coe_mUSD_kWh_1990')/f('nd_c050','coe_mUSD_kWh_1990')-1):+.4f} %")

print("\nPas successifs, branche nd_ :")
ch = ["nd_c051", "nd_c050", "nd_c049"]
for a, b in zip(ch, ch[1:]):
    print(f"  {a} -> {b} : R0 {100*(f(b,'R0_m')/f(a,'R0_m')-1):+.2f} %, coût {100*(f(b,'coe_mUSD_kWh_1990')/f(a,'coe_mUSD_kWh_1990')-1):+.2f} %, capex {100*(f(b,'capex_MUSD1990')/f(a,'capex_MUSD1990')-1):+.2f} %")
print(f"  t_c052 -> nd_c051 : R0 {100*(f('nd_c051','R0_m')/f('t_c052','R0_m')-1):+.2f} %, coût {100*(f('nd_c051','coe_mUSD_kWh_1990')/f('t_c052','coe_mUSD_kWh_1990')-1):+.2f} %")

print("\nMarges négatives des échecs :")
for n in ("u_c050", "v_c050", "n_c050", "nd_c048", "nd_c047"):
    neg = [(x["nom"], f"{x['marge']:.2e}") for x in lit(js[n]["contraintes"]) if x["marge"] < -1e-6]
    print(f"  {n} ({js[n]['duree_s']:.1f} s, Pnet {f(n,'Pnet_MW'):.2f}) : {neg}")
print("\nActives / bornes :")
for n in ("t_c051", "nd_c051", "nd_c049"):
    m = marges(n)
    print(f"  {n} : τα/τE {m.get('ineq_con062'):.4f}, Psep>PLH {m.get('ineq_con015'):.2e}, densité {m.get('ineq_con005'):.4f}, combustion {m.get('ineq_con013'):.4f}")
    print("     actives :", rows[n]["actives"])
    print("     bornes  :", rows[n]["bornes_atteintes"])
