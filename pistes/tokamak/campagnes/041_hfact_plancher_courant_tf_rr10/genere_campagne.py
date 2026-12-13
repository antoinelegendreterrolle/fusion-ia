"""Génère campagne.json de la campagne 041 (A-05i5). Lancer : python -I genere_campagne.py
Refait la chaîne de 040 jusqu'à nd_c049 (configurations identiques, vérifiées par assertion), puis :
1. prix de la borne dr_cs min (boundl(16) 0,30 -> 0,20 m) aux points de 039 où elle était déjà active
   ou proche (0,55, 0,53, 0,52), départs parallèles depuis la chaîne t_ ;
2. descente sous hfact 0,49 avec c_tf_turn max relâché (boundu(60) 90 -> 150 kA, comme en 034),
   chaîne par pas de 0,01 et, en parallèle, chaîne par pas de 0,02, pour ne pas perdre la descente
   derrière un arrêt sans pas (040 : nd_c047-045 démarrés à froid)."""
import json, pathlib

ICI = pathlib.Path(__file__).resolve().parent
src = json.loads((ICI.parent / "040_hfact_plancher_bobines_rr10" / "campagne.json").read_text())
anciens = {c["nom"]: c for c in src["configs"]}
R25 = {"boundu(3)": 25.0, "boundl(3)": 5.0}
NS = {"boundl(57)": 0.02}
DR = {"boundl(16)": 0.2}
CT = {"boundu(60)": 150000.0}

garder = [c for c in src["configs"] if not c["nom"].startswith(("u_", "v_", "n_", "d_"))
          and c["nom"] not in ("nd_c048", "nd_c047", "nd_c046", "nd_c045")]
configs = list(garder)
assert configs[-1]["nom"] == "nd_c049", configs[-1]["nom"]

def add(nom, params, depart):
    configs.append({"nom": nom, "params": dict(params), "depart_de": depart})

def h(borne, depart_h):
    return {"boundu(10)": borne, "hfact": depart_h}

# 1. Prix de la borne dr_cs sur la chaîne de 039
add("e_c055", {**R25, **DR, **h(0.55, 0.545)}, "r_c055")
add("e_c053", {**R25, **DR, **h(0.53, 0.525)}, "t_c053")
add("e_c052", {**R25, **DR, **h(0.52, 0.515)}, "t_c052")
# 2. Courant par spire TF relâché, au point faisable puis en dessous
B = {**R25, **NS, **DR, **CT}
add("c_c049", {**B, **h(0.49, 0.485)}, "nd_c049")
add("c_c0485", {**B, **h(0.485, 0.48)}, "c_c049")
prec = "c_c049"
for v in (0.48, 0.47, 0.46, 0.45, 0.44, 0.43, 0.42, 0.41, 0.40):
    nom = f"c_c{round(v*100):03d}"
    add(nom, {**B, **h(v, round(v - 0.005, 3))}, prec)
    prec = nom
prec = "c_c049"
for v in (0.47, 0.45, 0.43, 0.41):
    nom = f"q_c{round(v*100):03d}"
    add(nom, {**B, **h(v, round(v - 0.005, 3))}, prec)
    prec = nom

desc = (
    "A-05i5 (provisoire). Question : à rr 1,0 (base large_tokamak_rr10_IN.DAT, R0 ≤ 25 m, 400 MWe), 040 montre que la falaise "
    "de coût de 039 à hfact 0,51 venait de la borne dr_cs ≥ 0,30 m (avec boundl(16) = 0,20 m : coût −15,1 % à 0,51) et trouve "
    "le grand tokamak faisable jusqu'à 0,49 (nd_c049, R0 15,4289 m) avec c_tf_turn sur sa borne max de 90 kA ; nd_c048 s'arrête "
    "sans aucun pas. (1) Que coûte la borne dr_cs aux points 0,55, 0,53 et 0,52 de 039 (e_, départs parallèles) ? "
    "(2) Avec c_tf_turn ≤ 150 kA (boundu(60), comme en 034), où est le plancher de hfact sous 0,49 (chaîne c_ par pas de 0,01 "
    "jusqu'à 0,40, chaîne q_ par pas de 0,02), et quelle contrainte prend le relais ? Contrôles : chaîne de 040 jusqu'à nd_c049."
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
