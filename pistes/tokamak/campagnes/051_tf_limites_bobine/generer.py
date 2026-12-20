"""Génère campagne.json de la campagne 051 (A-05a6). Lancer : python -I generer.py

Départ : solution de `t20` de la campagne 050 (relue dans son resultats.jsonl), injectée
comme valeurs de départ des variables d'itération (même mécanisme que `depart_de`).
"""
import json
from pathlib import Path

ICI = Path(__file__).resolve().parent
T20 = next(d for d in map(json.loads, (ICI.parent / "050_tf_borne_wp" / "resultats.jsonl").read_text().splitlines())
           if d["nom"] == "t20")
DEPART = {**T20["params"], **T20["solution"]}  # bornes de t20 + point de départ

# Limites des quatre contraintes TF saturées au bout de 050 (noms PROCESS v3.4.2,
# core/solver/constraints.py et models/tfcoil/superconducting.py) et valeur de la base :
LIMITES = {
    "c31": ("sig_tf_case_max", 7.5e8),             # contrainte admissible du boîtier (Pa), base
    "c33": ("f_j_tf_wp_critical_max", 0.7),        # J_op/J_crit max, défaut PROCESS (absent de la base)
    "c34": ("v_tf_coil_dump_quench_max_kv", 10.0), # tension de décharge max (kV), base
    "c35": ("temp_tf_conductor_quench_max", 150.0),# point chaud max (K), défaut PROCESS -> J de protection
}
PAS = [1.05, 1.10, 1.20, 1.30]
cfgs = []


def add(nom, depart, extra):
    p = dict(DEPART) if depart is None else dict(T20["params"])
    p.update(extra)
    cfgs.append({"nom": nom, **({"depart_de": depart} if depart else {}), "params": p})


# Contrôle : t20 refait depuis sa propre solution (doit redonner R0 8,25396 m, B_pk 11,256 T)
add("t20", None, {})
# Une limite à la fois, par petits pas (chaîne de continuation)
for c, (var, v0) in LIMITES.items():
    prec = "t20"
    for f in PAS:
        nom = f"{c}_{round(f * 100)}"
        add(nom, prec, {var: v0 * f})
        prec = nom
# c34 et c35 sont couplées par le temps de décharge (variable d'itération 56) : relâchées ensemble
prec = "t20"
for f in PAS:
    nom = f"c3435_{round(f * 100)}"
    add(nom, prec, {LIMITES["c34"][0]: 10.0 * f, LIMITES["c35"][0]: 150.0 * f})
    prec = nom
# Les quatre ensemble
prec = "t20"
for f in PAS:
    nom = f"tout_{round(f * 100)}"
    add(nom, prec, {var: v0 * f for var, v0 in LIMITES.values()})
    prec = nom
# Départ parallèle (indépendance au chemin) et plafond de champ 14 T remis au bout
add("tout_130_dir", "t20", {var: v0 * 1.30 for var, v0 in LIMITES.values()})
add("tout_130_p14", "tout_130", {**{var: v0 * 1.30 for var, v0 in LIMITES.values()}, "b_tf_inboard_max": 14.0})

spec = {
    "base": "references/large_tokamak_rr10_IN.DAT",
    "description": (
        "A-05a6 (Nb3Sn, base rr 1,0, R0 libre 5-12 m, bornes de t20 de 050 : 200 kA, acier 4 mm, wp 0,20 m, "
        "plafond 20 T). Au bout de 050, quatre contraintes TF sont saturées : c31 contrainte du boîtier "
        "(sig_tf_case_max 750 MPa), c33 courant critique (f_j_tf_wp_critical_max 0,7), c34 tension de décharge "
        "(v_tf_coil_dump_quench_max_kv 10 kV), c35 point chaud (temp_tf_conductor_quench_max 150 K). Laquelle "
        "commande le plateau de champ crête (B_pk 11,26 T) et R0 ? Chaque limite relâchée seule de +5/10/20/30 % "
        "(chaînes de continuation), puis c34+c35 ensemble (couplées par le temps de décharge), puis les quatre. "
        "Lire B_pk_T, R0, coût, et la contrainte qui prend le relais. Contrôle `t20` = 050/t20 (R0 8,25396 m). "
        "`tout_130_dir` = départ parallèle ; `tout_130_p14` = plafond 14 T remis. Réponse provisoire."
    ),
    "configs": cfgs,
}
(ICI / "campagne.json").write_text(json.dumps(spec, ensure_ascii=False, indent=1) + "\n")
print(len(cfgs), "configurations")
