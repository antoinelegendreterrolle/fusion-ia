"""Génère campagne.json de 056 (A-05i10) : leviers densité et q95 combinés en figure de mérite 7
(coût d'investissement), puis borne min de l'épaisseur du bobinage TF relâchée. python3 -I generer.py"""
import json
from pathlib import Path

B = {"boundu(3)": 12.0, "boundl(3)": 5.0, "i_figure_merit": 7}
C = []

def add(nom, params, depart=None, fom=7):
    p = {"boundu(3)": 12.0, "boundl(3)": 5.0}
    p.update(params)
    if fom is not None:
        p["i_figure_merit"] = fom
    c = {"nom": nom, "params": p}
    if depart:
        c["depart_de"] = depart
    C.append(c)

def k(prefixe, v):
    return f"{prefixe}{v:.2f}".replace(".", "_")

DN = "f_nd_plasma_electron_limit_max"  # facteur sur la limite de densité (048 : x1,05 -> x2,0)
Q = "boundl(18)"                        # q95 minimal (048 : 2,9 -> 2,0)
WP = "boundl(140)"                      # dr_tf_wp_with_insulation min (base : 0,40 m)
CT = "boundl(60)"                       # c_tf_turn min (base : 65 kA)

# 1. Contrôles : 048 au bit près attendus (c7 R0 8,343870499 m, capex 10552,59 ;
#    p7_dn2_00 R0 7,3158 m, capex 8526,31 ; f7_q2_30 R0 8,1072 m, capex 9622,76)
add("ref", {}, fom=None)
add("c7", {}, "ref")
add("p7_dn2_00", {DN: 2.0}, "c7")
dep = "c7"
for v in [2.90, 2.80, 2.70, 2.60, 2.50, 2.45, 2.40, 2.35, 2.30]:
    n = k("f7_q", v)
    add(n, {Q: v}, dep)
    dep = n

# 2. Densité x2,0 fixe, q95 minimal abaissé (chaîne depuis p7_dn2_00)
dep = "p7_dn2_00"
for v in [2.90, 2.80, 2.70, 2.60, 2.50, 2.40, 2.30, 2.20, 2.10, 2.00]:
    n = k("a_q", v)
    add(n, {DN: 2.0, Q: v}, dep)
    dep = n

# 3. q95 minimal 2,30 fixe, densité relevée (chaîne depuis f7_q2_30)
dep = "f7_q2_30"
for v in [1.10, 1.20, 1.30, 1.40, 1.50, 1.60, 1.70, 1.80, 1.90, 2.00]:
    n = k("b_dn", v)
    add(n, {DN: v, Q: 2.30}, dep)
    dep = n

# 4. Départs parallèles (indépendance au chemin ; repli si une chaîne casse)
add("d_c7_dn2_q2_30", {DN: 2.0, Q: 2.30}, "c7")
add("d_c7_dn2_q2_00", {DN: 2.0, Q: 2.00}, "c7")
add("d_dn2_q2_30", {DN: 2.0, Q: 2.30}, "p7_dn2_00")
add("d_dn2_q2_00", {DN: 2.0, Q: 2.00}, "p7_dn2_00")
add("d_q2_00", {Q: 2.00}, "f7_q2_30")

# 5. Lecture « encombrement TF » : borne min du bobinage (0,40 -> 0,30 -> 0,20 m), puis aussi c_tf_turn min (65 -> 40 kA)
for base, prm in [("f7_q2_30", {Q: 2.30}), ("d_q2_00", {Q: 2.00}), ("a_q2_30", {DN: 2.0, Q: 2.30}), ("a_q2_00", {DN: 2.0, Q: 2.00})]:
    court = base.replace("f7_", "").replace("d_", "").replace("a_", "a")
    n30, n20, nc = f"w_{court}_w30", f"w_{court}_w20", f"w_{court}_w20c40"
    add(n30, {**prm, WP: 0.30}, base)
    add(n20, {**prm, WP: 0.20}, n30)
    add(nc, {**prm, WP: 0.20, CT: 40000.0}, n20)
# q95 sous 2,0 avec le bobinage relâché : le palier se déplace-t-il ?
add("w_q1_90_w20c40", {Q: 1.90, WP: 0.20, CT: 40000.0}, "w_q2_00_w20c40")
add("w_aq1_90_w20c40", {DN: 2.0, Q: 1.90, WP: 0.20, CT: 40000.0}, "w_aq2_00_w20c40")
# Contrôle : même borne relâchée là où la TF n'est pas à ses dimensions minimales (c7) : effet attendu nul
add("w_c7_w20", {WP: 0.20}, "c7")

DESC = (
    "A-05i10 (provisoire). Base large_tokamak_rr10, figure de mérite 7 (coût d'investissement), R0 5-12 m, Pnet 400 MWe. "
    "Question : les leviers densité (x2,0 : capex -19,20 % vs c7 en 048) et q95 minimal (2,0 : -9,02 %, palier dès 2,30) "
    "s'additionnent-ils ? Chaîne a_ : densité x2,0 fixe, q95 2,9 -> 2,0 depuis p7_dn2_00 ; chaîne b_ : q95 2,30 fixe, "
    "densité x1,1 -> x2,0 depuis f7_q2_30 ; départs parallèles d_. Addition stricte attendue : capex 10552,59 x 0,808 x 0,910 "
    "= 7759 environ. Le palier de q95 (bobine TF à ses dimensions minimales en 048 : dr_tf_wp_with_insulation, dr_tf_nose_case, "
    "c_tf_turn min) reste-t-il à 2,30 à densité x2,0 ? Lecture « encombrement TF » : boundl(140) 0,40 -> 0,30 -> 0,20 m puis "
    "c_tf_turn min 65 -> 40 kA (w_), et q95 1,9 ; contrôle w_c7_w20 (effet attendu nul)."
)
spec = {"base": "references/large_tokamak_rr10_IN.DAT", "description": DESC, "configs": C}
noms = [c["nom"] for c in C]
assert len(noms) == len(set(noms))
for c in C:
    assert c.get("depart_de") in (None, *noms[: noms.index(c["nom"])]), c["nom"]
Path(__file__).with_name("campagne.json").write_text(json.dumps(spec, ensure_ascii=False, indent=1) + "\n")
print(len(C), "configurations")
