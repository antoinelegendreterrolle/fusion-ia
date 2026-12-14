"""Tableaux de l'analyse de la campagne 041 (A-05i5). Lancer : python -I tables_analyse.py"""
import csv, json, ast
from pathlib import Path
ICI = Path(__file__).resolve().parent
rows = {r["nom"]: r for r in csv.DictReader(open(ICI / "resultats.csv"))}
r040 = {r["nom"]: r for r in csv.DictReader(open(ICI.parent / "040_hfact_plancher_bobines_rr10" / "resultats.csv"))}
js = {}
for l in open(ICI / "resultats.jsonl"):
    d = json.loads(l); js[d["nom"]] = d
def lit(x): return ast.literal_eval(x) if isinstance(x, str) else x
def sol(n): return lit(js[n]["solution"])
def marges(n): return {x["id"]: x["marge"] for x in lit(js[n]["contraintes"])}
f = lambda n, k: float(rows[n][k])

communs = [k for k in rows if k in r040]
diff = [k for k in communs if any(rows[k][c] != r040[k][c] for c in ("R0_m", "coe_mUSD_kWh_1990", "Pfus_MW", "Pinj_MW", "Pnet_MW"))]
print(f"configs communes avec 040 : {len(communs)}, différentes : {diff}")
print("faisables :", sum(r["faisable"] == "True" for r in rows.values()), "/", len(rows))
print("nd_c049 :", rows["nd_c049"]["R0_m"], rows["nd_c049"]["coe_mUSD_kWh_1990"])

R, C = f("ref_h", "R0_m"), f("ref_h", "coe_mUSD_kWh_1990")
def table(noms, refn):
    Rr, Cr = f(refn, "R0_m"), f(refn, "coe_mUSD_kWh_1990")
    print(f"\n| config | départ | hfact | faisable | R0 (m) | ΔR0 vs {refn} | ΔR0 vs ref_h | coût | Δcoût vs {refn} | Δcoût vs ref_h | Pfus (MW) | Pinj (MW) | B0 (T) | dr_cs | c_tf_turn (kA) | dr_tf_wp | ifail | durée (s) |")
    print("|" + "---|" * 18)
    for n in noms:
        s = sol(n)
        print(f"| {n} | {rows[n]['depart_de']} | {f(n,'H'):.4f} | {rows[n]['faisable']} | {f(n,'R0_m'):.5f} | {100*(f(n,'R0_m')/Rr-1):+.2f} % | {100*(f(n,'R0_m')/R-1):+.2f} % | {f(n,'coe_mUSD_kWh_1990'):.2f} | {100*(f(n,'coe_mUSD_kWh_1990')/Cr-1):+.2f} % | {100*(f(n,'coe_mUSD_kWh_1990')/C-1):+.2f} % | {f(n,'Pfus_MW'):.1f} | {f(n,'Pinj_MW'):.2f} | {f(n,'B0_T'):.3f} | {s['dr_cs']:.4f} | {s['c_tf_turn']/1e3:.2f} | {s['dr_tf_wp_with_insulation']:.4f} | {js[n]['ifail']:.0f} | {js[n]['duree_s']:.1f} |")

print("\n## (1) prix de la borne dr_cs (e_ vs chaîne t_/r_)")
for e, t in (("e_c055", "r_c055"), ("e_c053", "t_c053"), ("e_c052", "t_c052")):
    s, st = sol(e), sol(t)
    print(f"  {e} vs {t} : faisable {rows[e]['faisable']}, R0 {100*(f(e,'R0_m')/f(t,'R0_m')-1):+.3f} %, coût {100*(f(e,'coe_mUSD_kWh_1990')/f(t,'coe_mUSD_kWh_1990')-1):+.2f} %, capex {100*(f(e,'capex_MUSD1990')/f(t,'capex_MUSD1990')-1):+.2f} %, dr_cs {st['dr_cs']:.4f} -> {s['dr_cs']:.4f}, dr_tf_wp {st['dr_tf_wp_with_insulation']:.4f} -> {s['dr_tf_wp_with_insulation']:.4f}, boîtier {st['dr_tf_nose_case']:.4f} -> {s['dr_tf_nose_case']:.4f}")

print("\n## (2) chaîne c_ et q_")
ch = ["nd_c049", "c_c049", "c_c0485", "c_c048", "c_c047", "c_c046", "c_c045", "c_c044", "c_c043", "c_c042", "c_c041", "c_c040", "q_c047", "q_c045", "q_c043", "q_c041"]
table(ch, "nd_c049")
print("\nPas successifs, chaîne c_ :")
cc = ["nd_c049", "c_c049", "c_c048", "c_c047", "c_c046", "c_c045", "c_c044", "c_c043", "c_c042"]
for a, b in zip(cc, cc[1:]):
    print(f"  {a} -> {b} : R0 {100*(f(b,'R0_m')/f(a,'R0_m')-1):+.2f} %, coût {100*(f(b,'coe_mUSD_kWh_1990')/f(a,'coe_mUSD_kWh_1990')-1):+.2f} %, capex {100*(f(b,'capex_MUSD1990')/f(a,'capex_MUSD1990')-1):+.2f} %")
print("\nq_ vs c_ au même hfact :")
for q in ("q_c047", "q_c045", "q_c043"):
    c = "c" + q[1:]
    print(f"  {q} vs {c} : R0 {100*(f(q,'R0_m')/f(c,'R0_m')-1):+.5f} %, coût {100*(f(q,'coe_mUSD_kWh_1990')/f(c,'coe_mUSD_kWh_1990')-1):+.4f} %")

def ecart(a, b):
    sa, sb = sol(a), sol(b)
    return max(abs(sa[k]/sb[k]-1) for k in sa if k != "hfact" and sb[k] != 0)
print("\nÉchecs :")
for n, ref in (("c_c041", "c_c042"), ("q_c041", "q_c043"), ("c_c040", "c_c041")):
    neg = [(x["nom"], f"{x['marge']:.2e}") for x in lit(js[n]["contraintes"]) if x["marge"] < -1e-6]
    print(f"  {n} (depuis {rows[n]['depart_de']}, {js[n]['duree_s']:.1f} s, ifail {js[n]['ifail']}, R0 {f(n,'R0_m'):.4f}, Pnet {f(n,'Pnet_MW'):.2f}, Pinj {f(n,'Pinj_MW'):.2f}, écart vecteur vs {ref} {ecart(n, ref):.2e}) : {neg}")
    print("     bornes :", rows[n]["bornes_atteintes"])
print("\nActives / bornes :")
for n in ("nd_c049", "c_c049", "c_c045", "c_c042", "q_c043"):
    m = marges(n)
    print(f"  {n} : τα/τE {m.get('ineq_con062'):.4f}, Psep>PLH {m.get('ineq_con015'):.2e}, densité {m.get('ineq_con005'):.4f}, combustion {m.get('ineq_con013'):.4f}, Jc TF {m.get('ineq_con033', float('nan')):.4f}")
    print("     actives :", rows[n]["actives"])
    print("     bornes  :", rows[n]["bornes_atteintes"])
