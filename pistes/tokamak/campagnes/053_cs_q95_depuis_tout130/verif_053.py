"""Vérification reproductible des chiffres de analyse.md (campagne 053, A-05a7).
Usage : python -I verif_053.py  (lit resultats.csv / resultats.jsonl du même dossier)."""
import csv, json, os
ici = os.path.dirname(os.path.abspath(__file__))
R = {r["nom"]: r for r in csv.DictReader(open(os.path.join(ici, "resultats.csv")))}
J = {d["nom"]: d for d in map(json.loads, open(os.path.join(ici, "resultats.jsonl")))}
f = lambda n, k: float(R[n][k])
s = lambda n, k: J[n]["solution"][k]
pc = lambda a, b: 100 * (a - b) / b
IDS = {"ineq_con025": "c25", "ineq_con036": "c36", "ineq_con060": "c60", "ineq_con072": "c72", "ineq_con030": "c30"}
def marges(n):
    return {IDS[c["id"]]: c["marge"] for c in J[n]["contraintes"] if c["id"] in IDS}
print("faisables :", sum(r["faisable"] == "True" for r in R.values()), "/", len(R))
print(f"ctl R0 {f('ctl','R0_m'):.6f} m ; écart vs 051/tout_130 (8,162054) {pc(f('ctl','R0_m'), 8.162054):+.6f} %")
ordre = (["ctl"] + [f"{p}_{x}" for p in ("c72", "c60", "cs") for x in (110, 120, 130, 150)]
         + [f"q2_{d}" for d in (9, 8, 7, 6, 5)] + [f"csq2_{d}" for d in (9, 8, 7, 6, 5)] + ["csq2_5_dir"])
print("config | R0 | dR0 vs ctl % | B0 | B_pk | Ip | fNI | Pinj | Pfus | betaN | dr_cs | dr_bore | f_acier_CS | coût | dcoût % | marges c25 c36 c60 c72 | bornes")
for n in ordre:
    m = marges(n)
    ms = " ".join(f"{k}={m.get(k, float('nan')):.2e}" for k in ("c25", "c36", "c60", "c72"))
    print(f"{n} | {f(n,'R0_m'):.4f} | {pc(f(n,'R0_m'), f('ctl','R0_m')):+.3f} | {f(n,'B0_T'):.3f} | {f(n,'B_pk_T'):.3f} | "
          f"{f(n,'Ip_MA'):.2f} | {s(n,'f_c_plasma_non_inductive'):.3f} | {f(n,'Pinj_MW'):.1f} | {f(n,'Pfus_MW'):.0f} | "
          f"{f(n,'betaN'):.2f} | {s(n,'dr_cs'):.4f} | {s(n,'dr_bore'):.4f} | {s(n,'f_a_cs_turn_steel'):.3f} | "
          f"{f(n,'coe_mUSD_kWh_1990'):.2f} | {pc(f(n,'coe_mUSD_kWh_1990'), f('ctl','coe_mUSD_kWh_1990')):+.3f} | {ms} | {R[n]['bornes_atteintes']}")
print("c60_150 vs ctl : dR0 %+.2e %% (chaîne de la marge du CS sans effet)" % pc(f('c60_150','R0_m'), f('ctl','R0_m')))
print("cs_150 vs c72_150 : dR0 %+.2e %%" % pc(f('cs_150','R0_m'), f('c72_150','R0_m')))
print("csq2_5_dir vs csq2_5 : dR0 %+.4f %%" % pc(f('csq2_5_dir','R0_m'), f('csq2_5','R0_m')))
print("B_pk max de la campagne : %.3f T (%s)" % max((f(n,'B_pk_T'), n) for n in R))
print("PROCESS v3.4.2 core/init.py : si tmargmin > 1e-4, temp_cs_superconductor_margin_min est remplacé par tmargmin ;")
print("base large_tokamak_rr10_IN.DAT : tmargmin = 1.5 -> la marge CS saisie dans 053 est ignorée.")
