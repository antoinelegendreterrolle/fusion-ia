"""A-06b : prix à effort égal (campagne 091). Lit resultats.csv (et celui de 089), écrit prix.txt.

Gain = (config − ref) / ref, en %, pour R0 et coe_mUSD_kWh_1990 ; ref = contrôle de 091.
Comparaison au prix pour 10 % de 089 (même base, même ref) et extrapolation linéaire
du prix de 089 à l'écart publié (contrôle de linéarité).
Usage : python -I prix.py (depuis n'importe quel dossier).
"""
import csv, pathlib
ici = pathlib.Path(__file__).resolve().parent
R = {r["nom"]: r for r in csv.DictReader(open(ici / "resultats.csv"))}
P = {r["nom"]: r for r in csv.DictReader(open(ici.parent / "089_prix_des_verrous" / "resultats.csv"))}
out = []; p = out.append
def g(c, b, k): return 100 * (float(c[k]) / float(b[k]) - 1)
ref = R["ref"]
p(f"ref 091 : R0 {float(ref['R0_m']):.6f} m, coe {float(ref['coe_mUSD_kWh_1990']):.3f} ; "
  f"ref 089 : R0 {float(P['ref']['R0_m']):.6f} m, coe {float(P['ref']['coe_mUSD_kWh_1990']):.3f}")
p("")
p("Configs non faisables : " + ", ".join(f"{n} ({r['statut']}, {r['duree_s']} s)" for n, r in sorted(R.items()) if r["faisable"] != "True"))
p("")
# (nom 091, libellé, déplacement relatif publié / 10 %, nom 089 équivalent)
cas = [("h1_38", "hfact 1,2 → 1,38 (+15 %)", 1.5, "b_hfact_max"),
       ("h1_10", "hfact 1,2 → 1,10 (−8,3 %)", -0.8333, "b_hfact_max"),
       ("v20kv", "tension de décharge 10 → 20 kV (+100 %)", 10.0, "c34_tension_decharge"),
       ("boitier660", "boîtier TF 750 → 660 MPa (−12 %)", -1.2, "c31_boitier_tf"),
       ("demo_a", "20 kV et 660 MPa ensemble", None, None)]
p(f"{'cas':42s} | {'dR0 r':>7s} {'dR0 f':>7s} | {'dcoe r':>7s} {'dcoe f':>7s} | 089 pour 10 % (r) : dR0 dcoe | extrapolé linéaire dR0 dcoe")
for c, lib, k, c89 in cas:
    vals = []
    for pre in "rf":
        n = f"{pre}_{c}"
        if n in R and R[n]["faisable"] == "True":
            vals.append((g(R[n], ref, "R0_m"), g(R[n], ref, "coe_mUSD_kWh_1990")))
        else:
            vals.append((float("nan"), float("nan")))
    s = f"{lib:42s} | {vals[0][0]:+7.2f} {vals[1][0]:+7.2f} | {vals[0][1]:+7.2f} {vals[1][1]:+7.2f}"
    if c89:
        a = P["r_" + c89]; d0, d1 = g(a, P["ref"], "R0_m"), g(a, P["ref"], "coe_mUSD_kWh_1990")
        s += f" | {d0:+7.2f} {d1:+7.2f} | {k*d0:+7.2f} {k*d1:+7.2f}"
    p(s)
p("")
p("r_h1_10 est parti à froid (son départ r_h1_15 a échoué) : libellé r_, calcul à froid.")
p("Somme 20 kV + 660 MPa isolés (r) vs ensemble :")
s = sum(g(R[f"r_{c}"], ref, "R0_m") for c in ("v20kv", "boitier660"))
p(f"  somme {s:+.2f} %, ensemble {g(R['r_demo_a'], ref, 'R0_m'):+.2f} %")
p("Pinj (MW) : " + ", ".join(f"{n} {float(r['Pinj_MW']):.1f}" for n, r in sorted(R.items()) if r["faisable"] == "True"))
p("Actives/bornes identiques à ref pour toutes les faisables : " +
  str(all(r["actives"] == ref["actives"] and r["bornes_atteintes"] == ref["bornes_atteintes"] for r in R.values() if r["faisable"] == "True")))
txt = "\n".join(out)
(ici / "prix.txt").write_text(txt + "\n"); print(txt)
