"""A-06b : côté bas du confinement (campagne 092). Lit resultats.csv (092, 091, 089), écrit prix.txt.

Gain = (config − ref) / ref, en %, pour R0 et coe_mUSD_kWh_1990 ; ref = contrôle de 092.
Comparaison au côté haut (091, hfact 1,38) et à l'extrapolation linéaire du prix de 089
(hfact +10 %). Usage : python -I prix.py (depuis n'importe quel dossier).
"""
import csv, pathlib
ici = pathlib.Path(__file__).resolve().parent
lit = lambda d: {r["nom"]: r for r in csv.DictReader(open(ici.parent / d / "resultats.csv"))}
R, Q, P = lit("092_hfact_bas_effort_egal"), lit("091_prix_effort_egal"), lit("089_prix_des_verrous")
out = []; p = out.append
g = lambda c, b, k: 100 * (float(c[k]) / float(b[k]) - 1)
ref = R["ref"]
p(f"ref 092 : R0 {float(ref['R0_m']):.9f} m, coe {float(ref['coe_mUSD_kWh_1990']):.6f} ; "
  f"ref 091 : R0 {float(Q['ref']['R0_m']):.9f} m, coe {float(Q['ref']['coe_mUSD_kWh_1990']):.6f} ; "
  f"identiques : {ref['R0_m'] == Q['ref']['R0_m'] and ref['coe_mUSD_kWh_1990'] == Q['ref']['coe_mUSD_kWh_1990']}")
p(f"faisables : {sum(r['faisable'] == 'True' for r in R.values())}/{len(R)}")
a89 = (g(P["r_b_hfact_max"], P["ref"], "R0_m"), g(P["r_b_hfact_max"], P["ref"], "coe_mUSD_kWh_1990"))
p(f"089 hfact +10 % : dR0 {a89[0]:+.2f} %, dcoe {a89[1]:+.2f} %")
p("")
p(f"{'config':8s} {'depart':8s} {'H':>6s} {'R0 m':>9s} {'coe':>9s} {'dR0 %':>7s} {'dcoe %':>7s} {'lin dR0':>8s} {'lin dcoe':>8s} {'duree s':>7s}")
for n in sorted(R, key=lambda n: (-float(R[n]['H']), n)):
    r = R[n]; k = (float(r["H"]) / 1.2 - 1) / 0.10
    p(f"{n:8s} {r['depart_de'] or 'froid':8s} {float(r['H']):6.3f} {float(r['R0_m']):9.5f} {float(r['coe_mUSD_kWh_1990']):9.3f} "
      f"{g(r, ref, 'R0_m'):+7.2f} {g(r, ref, 'coe_mUSD_kWh_1990'):+7.2f} {k*a89[0]:+8.2f} {k*a89[1]:+8.2f} {float(r['duree_s']):7.1f}")
p("")
for c in ("02", "05"):
    a, b = R[f"r_h1_{c}"], R[f"d_h1_{c}"]
    p(f"hfact 1,{c} : chaîne vs direct, écart R0 {g(a, b, 'R0_m'):+.4f} %, coe {g(a, b, 'coe_mUSD_kWh_1990'):+.4f} %")
p(f"hfact 1,02 : chaîne vs froid, écart R0 {g(R['r_h1_02'], R['f_h1_02'], 'R0_m'):+.4f} %")
p(f"hfact 1,10 : 092 r_ vs 091 r_h1_10 (froid), écart R0 {g(R['r_h1_10'], Q['r_h1_10'], 'R0_m'):+.4f} %")
h = Q["r_h1_38"]; lo = R["r_h1_02"]
up = (g(h, Q['ref'], 'R0_m'), g(h, Q['ref'], 'coe_mUSD_kWh_1990')); dn = (g(lo, ref, 'R0_m'), g(lo, ref, 'coe_mUSD_kWh_1990'))
p(f"±15 % : +15 % (091 r_h1_38) dR0 {up[0]:+.2f} / dcoe {up[1]:+.2f} ; −15 % (092 r_h1_02) dR0 {dn[0]:+.2f} / dcoe {dn[1]:+.2f}")
p(f"asymétrie |−15 %| / |+15 %| : R0 {abs(dn[0]/up[0]):.2f}, coe {abs(dn[1]/up[1]):.2f}")
p("Pinj (MW) : " + ", ".join(f"{n} {float(r['Pinj_MW']):.2f}" for n, r in sorted(R.items())))
p("Actives/bornes identiques à ref partout : " +
  str(all(r["actives"] == ref["actives"] and r["bornes_atteintes"] == ref["bornes_atteintes"] for r in R.values())))
txt = "\n".join(out); (ici / "prix.txt").write_text(txt + "\n"); print(txt)
