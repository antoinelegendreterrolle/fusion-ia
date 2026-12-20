"""Génère campagne.json de la campagne 053 (A-05a7). Lancer : python -I generer.py

Départ : solution de `tout_130` de la campagne 051 (les quatre limites de bobine TF à +30 %,
R0 8,1621 m, B_pk 11,335 T), relue dans son resultats.jsonl et injectée comme valeurs de départ
des variables d'itération (même mécanisme que 051).
"""
import json
from pathlib import Path

ICI = Path(__file__).resolve().parent
T130 = next(d for d in map(json.loads, (ICI.parent / "051_tf_limites_bobine" / "resultats.jsonl").read_text().splitlines())
            if d["nom"] == "tout_130")
DEPART = {**T130["params"], **T130["solution"]}

# Contraintes du solénoïde central saturées dans 27/27 configurations de 051 (noms PROCESS v3.4.2,
# core/solver/constraints.py) et valeur de la base `large_tokamak_rr10_IN.DAT` :
#  c72 Tresca du CS : stress_shear_cs_peak <= stress_cs_steel_max (7,5e8 Pa, base)
#  c60 marge en température du CS : temp_cs_superconductor_margin >= temp_cs_superconductor_margin_min (1,5 K, base)
SIG0, MARGE0 = 7.5e8, 1.5
PAS = [1.10, 1.20, 1.30, 1.50]          # Tresca × f ; marge × (2 − f) : 1,35 / 1,2 / 1,05 / 0,75 K
Q95 = [2.9, 2.8, 2.7, 2.6, 2.5]         # borne basse de q95 (boundl(18), 3,0 dans la base)
cfgs = []


def add(nom, depart, extra):
    p = dict(DEPART) if depart is None else dict(T130["params"])
    p.update(extra)
    cfgs.append({"nom": nom, **({"depart_de": depart} if depart else {}), "params": p})


def pc(f):
    return round(f * 100)


add("ctl", None, {})  # contrôle : doit redonner 051/tout_130 (R0 8,162054 m)
prec = "ctl"
for f in PAS:
    add(f"c72_{pc(f)}", prec, {"stress_cs_steel_max": SIG0 * f}); prec = f"c72_{pc(f)}"
prec = "ctl"
for f in PAS:
    add(f"c60_{pc(f)}", prec, {"temp_cs_superconductor_margin_min": round(MARGE0 * (2 - f), 4)}); prec = f"c60_{pc(f)}"
prec = "ctl"
CS = {}
for f in PAS:
    CS = {"stress_cs_steel_max": SIG0 * f, "temp_cs_superconductor_margin_min": round(MARGE0 * (2 - f), 4)}
    add(f"cs_{pc(f)}", prec, CS); prec = f"cs_{pc(f)}"
# q95 seul (CS de la base), puis q95 avec les deux limites du CS relâchées (cs_150)
for tag, dep, extra in [("q", "ctl", {}), ("csq", "cs_150", CS)]:
    prec = dep
    for q in Q95:
        nom = f"{tag}{str(q).replace('.', '_')}"
        add(nom, prec, {**extra, "boundl(18)": q}); prec = nom
# Départ parallèle du dernier point (indépendance au chemin)
add("csq2_5_dir", "ctl", {**CS, "boundl(18)": 2.5})

spec = {
    "base": "references/large_tokamak_rr10_IN.DAT",
    "description": (
        "A-05a7 (Nb3Sn, base rr 1,0, depuis 051/tout_130 : les quatre limites de bobine TF a +30 %, R0 8,1621 m, "
        "B_pk 11,335 T, plafond 20 T). En 051, deux contraintes du solenoide central sont saturees partout : c72 "
        "Tresca (stress_cs_steel_max 750 MPa) et c60 marge en temperature du CS (1,5 K) ; q95 est sur sa borne 3,0. "
        "Question : en relachant le CS (Tresca x1,1-1,5 ; marge 1,35-0,75 K), puis q95 min 3,0 -> 2,5, le champ "
        "crete TF monte-t-il vers 14 T, et combien de R0 cela rend-il ? Si non, la ligne << champ TF >> est close "
        "pour le Nb3Sn sur cette base. Chaines de continuation ; q95 seul et q95 avec CS relache ; depart parallele "
        "csq2_5_dir. Controle : ctl = 051/tout_130. Reponse provisoire."
    ),
    "configs": cfgs,
}
noms = [c["nom"] for c in cfgs]
assert len(noms) == len(set(noms))
(ICI / "campagne.json").write_text(json.dumps(spec, ensure_ascii=False, indent=1) + "\n")
print(len(cfgs), "configurations")
