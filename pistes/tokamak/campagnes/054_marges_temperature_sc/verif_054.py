"""Vérification reproductible des chiffres de analyse.md (campagne 054, A-05a8).
Usage : python -I verif_054.py  (lit resultats.csv / resultats.jsonl du même dossier)."""
import csv, json, os
ici = os.path.dirname(os.path.abspath(__file__))
R = {r["nom"]: r for r in csv.DictReader(open(os.path.join(ici, "resultats.csv")))}
J = {d["nom"]: d for d in map(json.loads, open(os.path.join(ici, "resultats.jsonl")))}
f = lambda n, k: float(R[n][k])
s = lambda n, k: J[n]["solution"][k]
p = lambda n, k: J[n]["params"][k]
pc = lambda a, b: 100 * (a - b) / b
IDS = {"ineq_con036": "c36", "ineq_con060": "c60", "ineq_con072": "c72", "ineq_con030": "c30", "ineq_con025": "c25"}
def marges(n):
    return {IDS[c["id"]]: c["marge"] for c in J[n]["contraintes"] if c["id"] in IDS}
print("faisables :", sum(r["faisable"] == "True" for r in R.values()), "/", len(R))
REF053 = {"ctl": 8.162017, "t150": 7.960237, "q25": 7.610629}
for n, v in REF053.items():
    print(f"contrôle {n} : R0 {f(n,'R0_m'):.6f} m ; écart vs 053 {pc(f(n,'R0_m'), v):+.4f} %")
X = ["150", "135", "120", "105", "075"]
for pre, ctl in (("cs", "ctl"), ("tf", "ctl"), ("mb", "ctl"), ("tb", "t150"), ("qb", "q25")):
    print(f"\n== chaîne {pre} (contrôle {ctl}) ==")
    print("config | Tmin TF | Tmin CS | R0 | dR0 % | B0 | B_pk | dr_tf_wp | dr_cs | Pinj | coe | dcoe % | capex | c36 | c60 | c72 | c30")
    for x in X:
        n = ctl if x == "150" else f"{pre}_{x}"
        m = marges(n)
        print(f"{n} | {p(n,'temp_tf_superconductor_margin_min')} | {p(n,'temp_cs_superconductor_margin_min')} | "
              f"{f(n,'R0_m'):.4f} | {pc(f(n,'R0_m'), f(ctl,'R0_m')):+.3f} | {f(n,'B0_T'):.4f} | {f(n,'B_pk_T'):.4f} | "
              f"{f(n,'dr_tf_wp_m'):.4f} | {s(n,'dr_cs'):.4f} | {f(n,'Pinj_MW'):.1f} | {f(n,'coe_mUSD_kWh_1990'):.2f} | "
              f"{pc(f(n,'coe_mUSD_kWh_1990'), f(ctl,'coe_mUSD_kWh_1990')):+.3f} | {f(n,'capex_MUSD1990'):.0f} | "
              + " | ".join(f"{m.get(k, float('nan')):.2e}" for k in ("c36", "c60", "c72", "c30")))
print()
print("mb_075_dir vs mb_075 : dR0 %+.2e %%" % pc(f('mb_075_dir','R0_m'), f('mb_075','R0_m')))
print("qb_075_dir vs qb_075 : dR0 %+.4f %%" % pc(f('qb_075_dir','R0_m'), f('qb_075','R0_m')))
print("B_pk max de la campagne : %.4f T (%s)" % max((f(n,'B_pk_T'), n) for n in R))
print("bornes atteintes (toutes configs) :", sorted({R[n]['bornes_atteintes'] for n in R}))
print("Pinj : nb configs à Pinj >= 199 MW :", sum(f(n,'Pinj_MW') >= 199 for n in R))
# Marge réelle du CS quand c60 n'est plus saturée : la marge normalisée vaut (valeur - min) / min
# (les trois points cs_120, cs_105, cs_075, qui ont la même solution, donnent la même valeur).
for n in ("cs_120", "cs_105", "cs_075", "mb_120", "mb_105", "mb_075", "tb_075", "qb_075"):
    tmin = p(n, "temp_cs_superconductor_margin_min")
    print(f"{n} : marge réelle du CS = {tmin * (1 + marges(n)['c60']):.4f} K (min saisi {tmin} K)")
print("coe qb_075 vs ctl : %+.2f %%" % pc(f('qb_075','coe_mUSD_kWh_1990'), f('ctl','coe_mUSD_kWh_1990')))
print("R0 qb_075 vs ctl : %+.2f %%" % pc(f('qb_075','R0_m'), f('ctl','R0_m')))
print("contraintes actives cs_075 :", J['cs_075']['actives'])
