"""A-06c : prix de chaque verrou au point 700 MWe (campagne 090). Lit resultats.csv (et ceux de 086, 089), écrit prix.txt.

Gain = (config − r700) / r700, en %, pour R0 et coe_mUSD_kWh_1990 ; s_ = départ r700.
Les f_ (démarrages à froid) sont listés à part : tous non faisables.
Colonne 089 : gain de la même limite à 400 MWe, départ ref (r_ de 089).
Usage : python -I prix.py (depuis n'importe quel dossier).
"""
import csv, pathlib
ici = pathlib.Path(__file__).resolve().parent
R = {r["nom"]: r for r in csv.DictReader(open(ici / "resultats.csv"))}
P = {r["nom"]: r for r in csv.DictReader(open(ici.parent / "089_prix_des_verrous" / "resultats.csv"))}
C = {r["nom"]: r for r in csv.DictReader(open(ici.parent / "086_plafond_div14_pas1" / "resultats.csv"))}
def g(c, b, k): return 100 * (float(c[k]) / float(b[k]) - 1)
def ens(r):
    s = set(x.strip() for x in r["actives"].split("|") if x.strip())
    return s | set("borne " + x.strip() for x in r["bornes_atteintes"].split("|") if x.strip())
out = []; p = out.append
b = R["r700"]
p(f"Contrôle : r700 090 R0 {b['R0_m']} m, coe {b['coe_mUSD_kWh_1990']} ; r700 086 R0 {C['r700']['R0_m']} m, coe {C['r700']['coe_mUSD_kWh_1990']}"
  f" ; identiques : {b['R0_m'] == C['r700']['R0_m'] and b['coe_mUSD_kWh_1990'] == C['r700']['coe_mUSD_kWh_1990']}")
p(f"p400 (= ref 089) : R0 {float(R['p400']['R0_m']):.6f} m, coe {float(R['p400']['coe_mUSD_kWh_1990']):.3f} ; r700 : hfact (H) {float(b['H']):.4f}, Pinj {float(b['Pinj_MW']):.1f} MW")
fs = [n for n in R if n.startswith("f_")]
p(f"Démarrages à froid : {sum(R[n]['faisable'] == 'True' for n in fs)}/{len(fs)} faisables ; R0 rendus : {sorted(set(R[n]['R0_m'] for n in fs))}, Pnet : {sorted(set(R[n]['Pnet_MW'][:6] for n in fs))}")
p("")
p(f"{'limite':26s} | {'dR0':>7s} {'dcoe':>7s} | {'H':>6s} {'Pinj':>6s} | 089 400 MWe dR0 dcoe | relais")
lignes = []
for n in R:
    if not n.startswith("s_"): continue
    c = R[n]; assert c["faisable"] == "True", n
    L = n[2:]
    plus = sorted(ens(c) - ens(b)); moins = sorted(ens(b) - ens(c))
    q = P.get("r_" + L)
    d89 = (g(q, P["ref"], "R0_m"), g(q, P["ref"], "coe_mUSD_kWh_1990")) if q else (float("nan"),) * 2
    lignes.append((g(c, b, "coe_mUSD_kWh_1990"), L, g(c, b, "R0_m"), float(c["H"]), float(c["Pinj_MW"]), d89, plus, moins))
for dc, L, dr, H, pi, d89, plus, moins in sorted(lignes):
    rel = ("+" + ", +".join(plus) if plus else "") + ((" ; −" + ", −".join(moins)) if moins else "")
    p(f"{L:26s} | {dr:+7.2f} {dc:+7.2f} | {H:6.4f} {pi:6.1f} | {d89[0]:+7.2f} {d89[1]:+7.2f} | {rel}")
p("")
s = sum(l[2] for l in lignes if l[1] not in ("c16_pnet_objectif", "tout"))
t = [l[2] for l in lignes if l[1] == "tout"][0]
p(f"Somme des gains isolés de R0 (hors c16, tout) : {s:+.2f} % ; tout : {t:+.2f} %")
txt = "\n".join(out)
(ici / "prix.txt").write_text(txt + "\n"); print(txt)
