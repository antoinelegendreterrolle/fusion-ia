"""Vérification reproductible des chiffres de analyse.md (campagne 050, A-05a5).
Usage : python -I verif_050.py  (lit resultats.csv / resultats.jsonl du même dossier)."""
import csv, json, os
ici = os.path.dirname(os.path.abspath(__file__))
R = {r["nom"]: r for r in csv.DictReader(open(os.path.join(ici, "resultats.csv")))}
J = {d["nom"]: d for d in map(json.loads, open(os.path.join(ici, "resultats.jsonl")))}
f = lambda n, k: float(R[n][k])
pc = lambda a, b: 100 * (a - b) / b
print("faisables :", sum(r["faisable"] == "True" for r in R.values()), "/", len(R))
print(f"ref R0 {f('ref','R0_m'):.6f} m ; écart vs A-05h (8,34772) {pc(f('ref','R0_m'), 8.34772):+.4f} %")
ordre = ["ref", "r14", "r15", "r20", "e6", "e4", "i120", "i150", "i200", "ie_6", "ie_4",
         "w35", "w30", "iw35", "iw30", "iew35", "iew30", "t35", "t30", "t30_dir", "t25", "t20",
         "t30_p14", "t30_p16", "t20_p14"]
print("config | R0 | dR0 vs r20 % | B0 | B_pk | B_pk_sym | marge c25 | dr_tf_wp | c_tf_turn kA | acier mm | coût | dcoût vs r20 % | bornes")
for n in ordre:
    m25 = [c["marge"] for c in J[n]["contraintes"] if c["id"] == "ineq_con025"][0]
    print(f"{n} | {f(n,'R0_m'):.4f} | {pc(f(n,'R0_m'), f('r20','R0_m')):+.2f} | {f(n,'B0_T'):.3f} | "
          f"{f(n,'B_pk_T'):.3f} | {f(n,'B_pk_sym_T'):.3f} | {m25:.4f} | {f(n,'dr_tf_wp_m'):.4f} | "
          f"{f(n,'c_tf_turn_A')/1e3:.1f} | {f(n,'dx_tf_turn_steel_m')*1e3:.2f} | "
          f"{f(n,'coe_mUSD_kWh_1990'):.2f} | {pc(f(n,'coe_mUSD_kWh_1990'), f('r20','coe_mUSD_kWh_1990')):+.2f} | {R[n]['bornes_atteintes']}")
act = {n: R[n]["actives"] for n in ordre}
print("mêmes contraintes actives partout :", len(set(act.values())) == 1)
print("t20_p14 vs t20 : dR0 %.2e %%" % pc(f('t20_p14','R0_m'), f('t20','R0_m')))
print("t30_p16 vs t30_p14 : dR0 %.2e %%" % pc(f('t30_p16','R0_m'), f('t30_p14','R0_m')))
print("t30_dir vs t30 : dR0 %+.4f %%" % pc(f('t30_dir','R0_m'), f('t30','R0_m')))
print("t20 vs r20 : dB_pk %+.2f %%, dB0 %+.2f %%, dPfus %+.2f %%" % (
    pc(f('t20','B_pk_T'), f('r20','B_pk_T')), pc(f('t20','B0_T'), f('r20','B0_T')), pc(f('t20','Pfus_MW'), f('r20','Pfus_MW'))))
print("contrôle B_pk = 20*(1-marge25) pour t20 :", 20 * (1 - [c['marge'] for c in J['t20']['contraintes'] if c['id']=='ineq_con025'][0]))
for n in ("r20", "t20"):
    print(n, "marges > 1e-3 :", [(c["id"], round(c["marge"], 4)) for c in J[n]["contraintes"] if c["marge"] > 1e-3])
