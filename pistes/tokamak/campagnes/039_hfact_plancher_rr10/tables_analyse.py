"""Tableaux de l'analyse de la campagne 039 (A-05i3). Lancer : python -I tables_analyse.py"""
import csv, json, ast
from pathlib import Path
ICI = Path(__file__).resolve().parent
rows = {r["nom"]: r for r in csv.DictReader(open(ICI / "resultats.csv"))}
r038 = {r["nom"]: r for r in csv.DictReader(open(ICI.parent / "038_hfact_bas_rr10_r0_libre" / "resultats.csv"))}
js = {}
for l in open(ICI / "resultats.jsonl"):
    d = json.loads(l); js[d["nom"]] = d

communs = [k for k in rows if k in r038]
diff = [k for k in communs if any(rows[k][c] != r038[k][c] for c in ("R0_m", "coe_mUSD_kWh_1990", "Pfus_MW", "Pinj_MW", "Pnet_MW"))]
print(f"configs communes avec 038 : {len(communs)}, différentes : {diff}")

ref = rows["ref_h"]; R, C = float(ref["R0_m"]), float(ref["coe_mUSD_kWh_1990"])
def sol(n):
    s = js[n]["solution"]; return ast.literal_eval(s) if isinstance(s, str) else s
print("\n| config | départ | hfact | R0 (m) | ΔR0 vs ref_h | coût | Δcoût | capex | Pfus | Pinj | dr_tf_nose_case | dr_cs | c_tf_turn (kA) | dr_tf_wp | ifail |")
print("|" + "---|" * 15)
for n in ["r_c055", "t_c054", "p_c053", "t_c053", "t_c052", "p_c051", "t_c051", "t_c050"]:
    r = rows[n]; s = sol(n); f = lambda k: float(r[k])
    print(f"| {n} | {r['depart_de']} | {f('H'):.3f} | {f('R0_m'):.5f} | {100*(f('R0_m')/R-1):+.2f} % | {f('coe_mUSD_kWh_1990'):.2f} | {100*(f('coe_mUSD_kWh_1990')/C-1):+.2f} % | {f('capex_MUSD1990'):.0f} | {f('Pfus_MW'):.1f} | {f('Pinj_MW'):.2f} | {s['dr_tf_nose_case']:.4f} | {s['dr_cs']:.4f} | {s['c_tf_turn']/1e3:.2f} | {s['dr_tf_wp_with_insulation']:.4f} | {js[n]['ifail']:.0f} |")

print("\nPas successifs (chaîne t_c*) :")
ch = ["r_c055", "t_c054", "t_c053", "t_c052", "t_c051"]
for a, b in zip(ch, ch[1:]):
    fa, fb = rows[a], rows[b]
    print(f"  {a} -> {b} : R0 {100*(float(fb['R0_m'])/float(fa['R0_m'])-1):+.2f} %, coût {100*(float(fb['coe_mUSD_kWh_1990'])/float(fa['coe_mUSD_kWh_1990'])-1):+.2f} %, capex {100*(float(fb['capex_MUSD1990'])/float(fa['capex_MUSD1990'])-1):+.2f} %")
print("\nParallèles vs chaîne :")
for p, t in (("p_c053", "t_c053"), ("p_c051", "t_c051")):
    print(f"  {p} vs {t} : R0 {100*(float(rows[p]['R0_m'])/float(rows[t]['R0_m'])-1):+.5f} %, coût {100*(float(rows[p]['coe_mUSD_kWh_1990'])/float(rows[t]['coe_mUSD_kWh_1990'])-1):+.4f} %")

print("\nt_c050 : marges négatives et écart de solution à t_c051")
c = js["t_c050"]["contraintes"]; c = ast.literal_eval(c) if isinstance(c, str) else c
for x in c:
    if x["marge"] < -1e-6: print(f"  {x['nom']} : {x['marge']:.3e}")
s0, s1 = sol("t_c050"), sol("t_c051")
print("  écart relatif max (hors hfact) :", max(abs(s0[k]/s1[k]-1) for k in s0 if k != "hfact"))
print("  hfact :", s0["hfact"], "durée", js["t_c050"]["duree_s"], "s ; Pnet", rows["t_c050"]["Pnet_MW"])
for n in ("t_c051", "t_c052", "t_c054", "r_c055"):
    c = js[n]["contraintes"]; c = ast.literal_eval(c) if isinstance(c, str) else c
    m = {x["id"]: x["marge"] for x in c}
    print(f"  {n} : marge τα/τE {m.get('ineq_con062'):.4f}, Psep>PLH {m.get('ineq_con015'):.2e}, densité {m.get('ineq_con005'):.4f}, combustion {m.get('ineq_con013'):.4f}")
