"""Génère campagne.json de 048 (A-05i9, A-05e) : leviers densité, q95 et hfact de 044 refaits avec la
figure de mérite 7 (coût d'investissement), seule méthode de coût qui converge en 045. python3 -I genere_campagne.py"""
import json
from pathlib import Path

B = {"boundu(3)": 12.0, "boundl(3)": 5.0}
C = []


def add(nom, params, depart=None, fom=7):
    p = dict(B)
    p.update(params)
    if fom is not None:
        p["i_figure_merit"] = fom
    c = {"nom": nom, "params": p}
    if depart:
        c["depart_de"] = depart
    C.append(c)


# Contrôles : 045 au bit près attendus (ref R0 8,347724027 m ; c7 R0 8,343870499 m, capex 10552,59)
add("ref", {}, fom=None)
add("c7", {}, "ref")
# Densité (044 : l_dn*, figure R0, saut sur la branche Pinj 200 MW à x1,25)
dep = "c7"
for v in [1.05, 1.10, 1.15, 1.20, 1.25, 1.30, 1.35, 1.40, 1.50, 1.60, 1.70, 1.80, 1.90, 2.00]:
    n = f"f7_dn{v:.2f}".replace(".", "_")
    add(n, {"f_nd_plasma_electron_limit_max": v}, dep)
    dep = n
for v in [1.25, 1.50, 2.00]:  # départs parallèles depuis c7 (si la chaîne casse)
    add(f"p7_dn{v:.2f}".replace(".", "_"), {"f_nd_plasma_electron_limit_max": v}, "c7")
# q95 minimal (044 : l_q*, saut à 2,5)
dep = "c7"
for v in [2.90, 2.80, 2.70, 2.60, 2.50, 2.45, 2.40, 2.35, 2.30, 2.25, 2.20, 2.15, 2.10, 2.05, 2.00]:
    n = f"f7_q{v:.2f}".replace(".", "_")
    add(n, {"boundl(18)": v}, dep)
    dep = n
for v in [2.50, 2.25, 2.00]:
    add(f"p7_q{v:.2f}".replace(".", "_"), {"boundl(18)": v}, "c7")
# hfact (044 : l_c118 -> l_c086, pas 0,02, branche Pinj 75 MW)
dep = "c7"
for i in range(118, 85, -2):
    n = f"f7_h{i:03d}"
    add(n, {"boundu(10)": i / 100, "hfact": round(i / 100 - 0.01, 2)}, dep)
    dep = n

DESC = (
    "A-05i9 et A-05e (provisoire). Question : avec la figure de mérite 7 (coût d'investissement, i_figure_merit = 7, "
    "qui converge en 045 : c7 R0 8,343870 m, capex 10552,59, et c7_h ramène ref_h de la branche Pinj 200 MW à la branche Pinj 75 MW), "
    "que valent les leviers densité (x1,05 -> x2,0), q95 minimal (2,9 -> 2,0) et hfact (1,18 -> 0,86) en coût d'investissement à "
    "Pnet = 400 MWe ? Comparaison à 044 (figure R0) : l_dn1_20 capex 9727,77, l_dn2_00 9292,40, l_q2_60 9980,50, l_q2_00 10188,79. "
    "L'optimiseur évite-t-il les sauts de branche de 044 (x1,25 et q95 2,5) ? Chaînes depuis c7 et départs parallèles (p7_*). "
    "La figure 6 (coût de l'électricité) n'est pas utilisée : avec Pnet >= 400 MWe, elle agrandit la centrale (045 : Pnet 626 MWe)."
)
spec = {"base": "references/large_tokamak_rr10_IN.DAT", "description": DESC, "configs": C}
noms = [c["nom"] for c in C]
assert len(noms) == len(set(noms))
for c in C:
    assert c.get("depart_de") in (None, *noms[: noms.index(c["nom"])])
Path(__file__).with_name("campagne.json").write_text(json.dumps(spec, ensure_ascii=False, indent=1) + "\n")
print(len(C), "configurations")
