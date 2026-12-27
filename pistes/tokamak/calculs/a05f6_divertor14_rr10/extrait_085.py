"""A-05f6 : extrait de la campagne 085 (marges au plafond). Usage : python -I extrait_085.py <resultats.jsonl>"""
import json, sys
lignes = [json.loads(x) for x in open(sys.argv[1])]
ids = ["ineq_con015", "ineq_con068", "ineq_con033", "ineq_con036", "ineq_con062", "ineq_con013", "ineq_con034"]
court = {"ineq_con015": "PsepPLH", "ineq_con068": "div", "ineq_con033": "Jc_TF", "ineq_con036": "Tmarg_TF",
         "ineq_con062": "tau_a", "ineq_con013": "burn", "ineq_con034": "Vdump"}
garde = ("k12", "k14", "c14_139", "c14_14", "j14_14", "g14_14", "c14_1470", "e12_1295", "e14_1385")
print("nom depart faisable ifail R0 B0 Pnet Pinj H coe c_tf_kA " + " ".join(court[i] for i in ids) + " | bornes")
for l in sorted(lignes, key=lambda l: l["nom"]):
    if not l["nom"].startswith(garde):
        continue
    m = {c["id"]: c["marge"] for c in l.get("contraintes", [])}
    f = lambda v, n=4: "nan" if v is None else f"{v:.{n}f}"
    print(l["nom"], l.get("depart_de"), l["faisable"], l.get("ifail"), f(l["R0_m"], 5), f(l["B0_T"]),
          f(l["Pnet_MW"], 2), f(l["Pinj_MW"], 2), f(l["H"]), f(l["coe_mUSD_kWh_1990"], 3), f(l["c_tf_turn_A"] / 1e3, 1),
          " ".join(f(m.get(i)) for i in ids), "|", l.get("bornes_atteintes"))
