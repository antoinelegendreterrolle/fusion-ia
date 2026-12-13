"""Génère campagne.json de la campagne 040 (A-05i4). Lancer : python -I genere_campagne.py
Refait la chaîne de 039 jusqu'à t_c051 (configurations identiques, vérifiées par assertion),
puis, depuis t_c051 : pas plus petits vers hfact 0,50 (départ 0,005 sous l'optimum précédent au lieu
de 0,02 en 039), et relâchement des bornes min de dr_tf_nose_case (boundl(57) 0,05 -> 0,02 m) et
de dr_cs (boundl(16) 0,30 -> 0,20 m), déjà utilisées en 021 ; règle 4 (t_c050 s'est arrêté sans pas)."""
import json, pathlib

ICI = pathlib.Path(__file__).resolve().parent
src = json.loads((ICI.parent / "039_hfact_plancher_rr10" / "campagne.json").read_text())
anciens = {c["nom"]: c for c in src["configs"]}
R25 = {"boundu(3)": 25.0, "boundl(3)": 5.0}
NS = {"boundl(57)": 0.02}
DR = {"boundl(16)": 0.2}

configs = [c for c in src["configs"] if c["nom"] not in ("t_c050", "p_c053", "p_c051")]
assert configs[-1]["nom"] == "t_c051", configs[-1]["nom"]

def add(nom, params, depart):
    configs.append({"nom": nom, "params": dict(params), "depart_de": depart})

def h(borne, depart_h):
    return {"boundu(10)": borne, "hfact": depart_h}

# 1. Pas plus petits, bornes de la base
add("u_c0505", {**R25, **h(0.505, 0.5025)}, "t_c051")
add("u_c050", {**R25, **h(0.50, 0.4975)}, "u_c0505")
add("v_c050", {**R25, **h(0.50, 0.495)}, "t_c051")          # comme t_c050 mais départ 0,495 au lieu de 0,49
# 2. Bornes du bobinage relâchées, au point faisable puis en dessous
add("nd_c051", {**R25, **NS, **DR, **h(0.51, 0.505)}, "t_c051")
add("n_c050", {**R25, **NS, **h(0.50, 0.495)}, "t_c051")
add("d_c050", {**R25, **DR, **h(0.50, 0.495)}, "t_c051")
add("nd_c050", {**R25, **NS, **DR, **h(0.50, 0.495)}, "nd_c051")
prec = "nd_c050"
for v in (0.49, 0.48, 0.47, 0.46, 0.45):
    nom = f"nd_c{round(v*100):03d}"
    add(nom, {**R25, **NS, **DR, **h(v, round(v - 0.005, 3))}, prec)
    prec = nom

desc = (
    "A-05i4 (provisoire). Question : à rr 1,0 (base large_tokamak_rr10_IN.DAT, R0 ≤ 25 m), 039 trouve le grand tokamak "
    "faisable jusqu'à hfact 0,51 (t_c051, R0 14,7292 m, coût 1689,19, falaise de coût +21,7 % depuis 0,52) avec le boîtier "
    "TF (dr_tf_nose_case 0,05 m) et le solénoïde (dr_cs 0,30 m) sur leurs bornes min ; t_c050 (borne 0,50, départ 0,49) "
    "s'arrête sans aucun pas. Le plancher de 0,51 est-il réel ou dû au pas / aux bornes du bobinage ? Chaîne de 039 refaite "
    "jusqu'à t_c051 (contrôle), puis pas de 0,005 (u_c0505 puis u_c050 ; v_c050 direct), relâchement de boundl(57) à 0,02 m (n_), de boundl(16) "
    "à 0,20 m (d_) ou des deux (nd_), et descente nd_ jusqu'à 0,45. Que coûte la falaise, et quelle contrainte prend le relais ?"
)
camp = {"base": src["base"], "description": desc, "configs": configs}
noms = [c["nom"] for c in configs]
assert len(noms) == len(set(noms))
for i, c in enumerate(configs):
    if "depart_de" in c:
        assert c["depart_de"] in noms[:i], c
    if c["nom"] in anciens:
        assert c == anciens[c["nom"]], c["nom"]
    hb = c["params"].get("boundu(10)")
    if hb is not None and "hfact" in c["params"]:
        assert c["params"]["hfact"] <= hb, c   # départ jamais au-dessus de la borne (A-05b2)
(ICI / "campagne.json").write_text(json.dumps(camp, ensure_ascii=False, indent=1) + "\n")
print(len(configs), "configurations")
