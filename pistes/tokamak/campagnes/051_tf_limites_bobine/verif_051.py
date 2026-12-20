"""Vérification reproductible des chiffres de analyse.md (campagne 051, A-05a6).
Usage : python -I verif_051.py  (lit resultats.csv / resultats.jsonl du même dossier)."""
import csv, json, os
ici = os.path.dirname(os.path.abspath(__file__))
R = {r["nom"]: r for r in csv.DictReader(open(os.path.join(ici, "resultats.csv")))}
J = {d["nom"]: d for d in map(json.loads, open(os.path.join(ici, "resultats.jsonl")))}
f = lambda n, k: float(R[n][k])
pc = lambda a, b: 100 * (a - b) / b
TF = {"ineq_con031": "c31", "ineq_con032": "c32", "ineq_con033": "c33", "ineq_con034": "c34",
      "ineq_con035": "c35", "ineq_con036": "c36", "ineq_con025": "c25"}
def marges(n):
    return {TF[c["id"]]: c["marge"] for c in J[n]["contraintes"] if c["id"] in TF}
print("faisables :", sum(r["faisable"] == "True" for r in R.values()), "/", len(R))
print(f"t20 R0 {f('t20','R0_m'):.6f} m ; écart vs 050/t20 (8,253959) {pc(f('t20','R0_m'), 8.253959):+.6f} %")
ordre = ["t20"] + [f"{s}_{p}" for s in ("c31", "c33", "c34", "c35", "c3435", "tout") for p in (105, 110, 120, 130)] + ["tout_130_dir", "tout_130_p14"]
print("config | R0 | dR0 vs t20 % | B0 | B_pk | dr_tf_wp | c_tf_turn kA | acier mm | coût | dcoût % | marges c25 c31 c32 c33 c34 c35 c36 | bornes")
for n in ordre:
    m = marges(n)
    ms = " ".join(f"{k}={m.get(k, float('nan')):.4f}" for k in ("c25", "c31", "c32", "c33", "c34", "c35", "c36"))
    print(f"{n} | {f(n,'R0_m'):.4f} | {pc(f(n,'R0_m'), f('t20','R0_m')):+.3f} | {f(n,'B0_T'):.3f} | "
          f"{f(n,'B_pk_T'):.3f} | {f(n,'dr_tf_wp_m'):.4f} | {f(n,'c_tf_turn_A')/1e3:.1f} | "
          f"{f(n,'dx_tf_turn_steel_m')*1e3:.2f} | {f(n,'coe_mUSD_kWh_1990'):.2f} | "
          f"{pc(f(n,'coe_mUSD_kWh_1990'), f('t20','coe_mUSD_kWh_1990')):+.3f} | {ms} | {R[n]['bornes_atteintes']}")
print("tout_130_dir vs tout_130 : dR0 %+.4f %%" % pc(f('tout_130_dir','R0_m'), f('tout_130','R0_m')))
print("tout_130_p14 vs tout_130 : dR0 %+.2e %%, B_pk %.3f T" % (pc(f('tout_130_p14','R0_m'), f('tout_130','R0_m')), f('tout_130_p14','B_pk_T')))
print("Pnet / Pfus / Q t20 :", R['t20']['Pnet_MW'], R['t20']['Pfus_MW'], R['t20']['Q'])
R50 = {r["nom"]: r for r in csv.DictReader(open(os.path.join(ici, "..", "050_tf_borne_wp", "resultats.csv")))}
r20 = lambda k: float(R50["r20"][k])
print("tout_130 vs 050/r20 : dR0 %+.3f %%, dcoût %+.3f %%, dB_pk %+.3f %%" % (
    pc(f('tout_130','R0_m'), r20('R0_m')), pc(f('tout_130','coe_mUSD_kWh_1990'), r20('coe_mUSD_kWh_1990')), pc(f('tout_130','B_pk_T'), r20('B_pk_T'))))
print("B_pk max sur la campagne : %.3f T (%s)" % max((f(n,'B_pk_T'), n) for n in R))
sat = {n: R[n]["actives"] for n in R}
print("contraintes saturées partout (27/27) :", sorted(set.intersection(*[set(v.split(" | ")) for v in sat.values()])))
