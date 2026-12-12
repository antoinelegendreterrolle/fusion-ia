"""Génère campagne.json de la campagne 038 (A-05i2). Lancer : python -I genere_campagne.py
Refait la chaîne h_c de 037 (identique jusqu'à h_c065, R0 ≤ 12 m) puis la prolonge avec R0 ≤ 25 m."""
import json, pathlib

R12 = {"boundu(3)": 12.0, "boundl(3)": 5.0}
R25 = {"boundu(3)": 25.0, "boundl(3)": 5.0}
configs = []

def add(nom, params, depart=None):
    c = {"nom": nom, "params": dict(params)}
    if depart:
        c["depart_de"] = depart
    configs.append(c)

# Chaîne identique à 037 (contrôles : ref_h 8,30607 m ; h_c065 11,42853 m, coût 945,05)
add("ref_rr06", {**R12, "f_p_plasma_core_rad_reduction": 0.6})
add("ref_rr08", {**R12, "f_p_plasma_core_rad_reduction": 0.8}, "ref_rr06")
add("ref_h", R12, "ref_rr08")
bas = [1.18, 1.16, 1.14, 1.12, 1.10, 1.08, 1.06, 1.04, 1.02, 1.00, 0.95, 0.90, 0.85, 0.80, 0.75, 0.70, 0.65]
prec = "ref_h"
for v in bas:
    nom = f"h_c{round(v*100):03d}"
    add(nom, {**R12, "boundu(10)": v, "hfact": round(v - (0.01 if v > 0.99 else 0.02), 2)}, prec)
    prec = nom
# Relâcher seulement la borne de R0 au point faisable, puis petits pas (règle 4)
add("r_c065", {**R25, "boundu(10)": 0.65, "hfact": 0.63}, "h_c065")
prec = "r_c065"
for v in (0.64, 0.63, 0.62, 0.61, 0.60, 0.58, 0.55, 0.50):
    nom = f"r_c{round(v*100):03d}"
    add(nom, {**R25, "boundu(10)": v, "hfact": round(v - 0.01, 2)}, prec)
    prec = nom
# Pas direct de 0,65 à 0,60 avec R0 ≤ 25 m (comparaison avec l'échec de 037)
add("s_c060", {**R25, "boundu(10)": 0.60, "hfact": 0.58}, "h_c065")

desc = (
    "A-05i2 (provisoire). Question : en 037, h_c060 (borne de hfact 0,60, base rr 1,0, branche Pinj 200 MW) échoue "
    "(ifail 5) avec R0 bloqué à sa borne de 12 m, alors qu'à rr 0,6 (009) hfact 0,6 était faisable à R0 11,61 m. "
    "L'échec vient-il de la borne de R0 (outil) ou d'un vrai plancher de confinement ? Chaîne h_c identique à 037 "
    "jusqu'à h_c065 (contrôle 11,42853 m, coût 945,05), puis R0 ≤ 25 m et pas de 0,01 jusqu'à 0,60, puis 0,58, 0,55, 0,50 ; "
    "s_c060 = même pas de 0,05 que 037 mais R0 ≤ 25 m."
)
camp = {"base": "references/large_tokamak_rr10_IN.DAT", "description": desc, "configs": configs}
noms = [c["nom"] for c in configs]
assert len(noms) == len(set(noms))
for i, c in enumerate(configs):
    if "depart_de" in c:
        assert c["depart_de"] in noms[:i], c
# Les configurations communes doivent être identiques à 037
ancien = {c["nom"]: c for c in json.loads((pathlib.Path(__file__).resolve().parent.parent / "037_relecture_rr10_verrous" / "campagne.json").read_text())["configs"]}
for c in configs:
    if c["nom"] in ancien:
        assert c == ancien[c["nom"]], c["nom"]
pathlib.Path(__file__).with_name("campagne.json").write_text(json.dumps(camp, ensure_ascii=False, indent=1))
print(len(configs), "configurations")
