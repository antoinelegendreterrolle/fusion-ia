"""Génère campagne.json de la campagne 039 (A-05i3). Lancer : python -I genere_campagne.py
Refait la chaîne de 038 jusqu'à r_c055 (configurations identiques, vérifiées par assertion),
puis descend la borne de hfact par pas de 0,01 de 0,55 à 0,50 (règle 4 : l'échec de r_c050
en 038 venait d'un pas de 0,05)."""
import json, pathlib

ICI = pathlib.Path(__file__).resolve().parent
src = json.loads((ICI.parent / "038_hfact_bas_rr10_r0_libre" / "campagne.json").read_text())
anciens = {c["nom"]: c for c in src["configs"]}
R25 = {"boundu(3)": 25.0, "boundl(3)": 5.0}

configs = [c for c in src["configs"] if c["nom"] not in ("r_c050", "s_c060")]
assert configs[-1]["nom"] == "r_c055", configs[-1]["nom"]

def add(nom, params, depart):
    configs.append({"nom": nom, "params": dict(params), "depart_de": depart})

prec = "r_c055"
for v in (0.54, 0.53, 0.52, 0.51, 0.50):
    nom = f"t_c{round(v*100):03d}"
    add(nom, {**R25, "boundu(10)": v, "hfact": round(v - 0.01, 2)}, prec)
    prec = nom
# Pas parallèles depuis r_c055 (la chaîne s'arrête au premier échec)
add("p_c053", {**R25, "boundu(10)": 0.53, "hfact": 0.52}, "r_c055")
add("p_c051", {**R25, "boundu(10)": 0.51, "hfact": 0.50}, "r_c055")

desc = (
    "A-05i3 (provisoire). Question : à rr 1,0 (base large_tokamak_rr10_IN.DAT, R0 ≤ 25 m), 038 trouve le grand tokamak "
    "faisable jusqu'à hfact 0,55 (r_c055, R0 13,3447 m, coût 1256,38) mais r_c050 (pas de 0,05) échoue (ifail 5, R0 15,12 m, "
    "Pnet −27 %, divertor −24 %). Où est le vrai plancher de hfact ? Chaîne de 038 refaite jusqu'à r_c055 (contrôle), "
    "puis pas de 0,01 de 0,54 à 0,50 (t_c*), et deux pas parallèles depuis r_c055 (p_c053, p_c051). Quelle contrainte casse en premier ?"
)
camp = {"base": src["base"], "description": desc, "configs": configs}
noms = [c["nom"] for c in configs]
assert len(noms) == len(set(noms))
for i, c in enumerate(configs):
    if "depart_de" in c:
        assert c["depart_de"] in noms[:i], c
    if c["nom"] in anciens:
        assert c == anciens[c["nom"]], c["nom"]
(ICI / "campagne.json").write_text(json.dumps(camp, ensure_ascii=False, indent=1))
print(len(configs), "configurations")
