"""Génère campagne.json de la campagne 045 (A-05e, A-05i8). Lancer : python -I generer.py

Version réduite après un test local (5 configurations, 2026-12-18) : avec la figure de
mérite coût (i_figure_merit = 6), PROCESS ne converge pas depuis `ref` (ifail 2 après
200 itérations, 889,7 s, R0 9,8037 m, coe 397,90 non faisable : PsepBt/qAR violée) et
plante au démarrage à froid (contrainte 60 = NaN). On teste donc d'abord comment faire
converger l'optimisation du coût avant de refaire les leviers densité et q95.
"""
import json
from pathlib import Path

B = {"boundu(3)": 12.0, "boundl(3)": 5.0}
cfg = []


def add(nom, params, depart=None, fom=None):
    p = dict(B)
    p.update(params)
    if fom is not None:
        p["i_figure_merit"] = fom
    c = {"nom": nom, "params": p}
    if depart:
        c["depart_de"] = depart
    cfg.append(c)


# Contrôles (figure de mérite R0, identiques à 044 au bit près attendus)
add("ref", {})
add("ref_rr06", {"f_p_plasma_core_rad_reduction": 0.6})
add("ref_rr08", {"f_p_plasma_core_rad_reduction": 0.8}, "ref_rr06")
add("ref_h", {}, "ref_rr08")

# (1) Bascule directe de figure de mérite
add("c6", {}, "ref", 6)          # coût de l'électricité (test local : ifail 2)
add("c7", {}, "ref", 7)          # coût d'investissement (défaut de PROCESS v3.4.2)
add("c6_h", {}, "ref_h", 6)      # depuis la branche Pinj 200 MW
add("c7_h", {}, "ref_h", 7)

# (2) Tolérance de convergence VMCON relâchée (base : epsvmc = 1e-7)
add("c6_eps6", {"epsvmc": 1e-6}, "ref", 6)
add("c6_eps5", {"epsvmc": 1e-5}, "ref", 6)
add("c6_eps4", {"epsvmc": 1e-4}, "ref", 6)

# (3) Continuation : coût minimisé avec R0 borné, borne haute élargie pas à pas
prec = "ref"
for r in [8.5, 9.0, 9.5, 10.0, 11.0, 12.0]:
    n = f"c6_r{int(r * 10):03d}"
    add(n, {"boundu(3)": r}, prec, 6)
    prec = n
prec = "ref"
for r in [8.5, 9.0, 9.5, 10.0]:
    n = f"c7_r{int(r * 10):03d}"
    add(n, {"boundu(3)": r}, prec, 7)
    prec = n

# (4) Lecture du coût le long de R0 imposé (figure R0, borne basse de R0 relevée)
prec = "ref"
for r in [8.5, 9.0, 9.5, 10.0, 10.5]:
    n = f"r_min{int(r * 10):03d}"
    add(n, {"boundl(3)": r}, prec)
    prec = n

DESC = (
    "A-05e et A-05i8 (provisoire). Question : PROCESS peut-il minimiser le coût au lieu de R0 "
    "sur la machine de 400 MWe (large_tokamak_rr10_IN.DAT, i_figure_merit = 1) ? Test local du "
    "2026-12-18 : avec i_figure_merit = 6 (coût de l'électricité, coe/100 dans "
    "process/core/solver/objectives.py v3.4.2), départ ref : ifail 2 après 200 itérations "
    "(889,7 s ; R0 9,8037 m, coe 397,90, PsepBt/qAR violée) ; démarrage à froid : contrainte 60 "
    "= NaN. On teste : (1) bascule directe en figure 6 et 7 (coût d'investissement, défaut de "
    "PROCESS) depuis ref (branche Pinj 75 MW) et ref_h (Pinj 200 MW) ; (2) epsvmc 1e-6 à 1e-4 ; "
    "(3) continuation sur la borne haute de R0 (8,5 -> 12 m) en figure 6 et 7 ; (4) coût lu le "
    "long d'un R0 imposé (figure R0, boundl(3) 8,5 -> 10,5 m), en sachant que l'optimiseur ne "
    "choisit alors plus rien d'autre que R0. Si une méthode converge (ifail 1), elle servira à "
    "refaire les leviers densité et q95 de 044 (A-05i8). Contrôles : ref R0 8,347724027 m et "
    "coe 535,52 (044), ref_h coe 603,61."
)
spec = {"base": "references/large_tokamak_rr10_IN.DAT", "description": DESC, "configs": cfg}
Path(__file__).with_name("campagne.json").write_text(json.dumps(spec, ensure_ascii=False, indent=1) + "\n")
print(len(cfg), "configurations")
