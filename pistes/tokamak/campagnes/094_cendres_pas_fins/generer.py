"""Génère campagne.json de la campagne 094 (A-06d, suite de 093, règle 4). Lancer : python -I generer.py"""
import json
from pathlib import Path

ICI = Path(__file__).resolve().parent
COMMUN = {"boundu(3)": 25.0, "boundl(3)": 5.0, "p_fusion_total_max_mw": 8000}
configs = []


def tag(v):
    return f"{int(round(v * 10000)):04d}"


def ajouter(nom, pnet, depart=None, **extra):
    p = dict(COMMUN, p_plant_electric_net_required_mw=pnet)
    p.update(extra)
    c = {"nom": nom, "params": p}
    if depart:
        c["depart_de"] = depart
    configs.append(c)


def fhe(v):
    """Borne haute f_He = v ; départ mis sous la borne ; borne basse 0,01 (093 : départ 0,049
    sous la borne basse par défaut 0,05 -> erreur d'entrée)."""
    return {"boundu(109)": v, "boundl(109)": 0.01, "f_nd_alpha_thermal_electron": round(v - 0.001, 4)}


# Chaîne de référence (copie de 086/093 ; contrôle r700 R0 9,42005951762 m)
for nom, p, d in [("p400", 400, None), ("r500", 500, "p400"), ("r600", 600, "r500"), ("r700", 700, "r600")]:
    ajouter(nom, p, d)


def chaine_fhe(b, base, p, valeurs):
    prec = base
    for v in valeurs:
        nom = f"g{b}_f{tag(v)}"
        ajouter(nom, p, prec, **fhe(v))
        prec = nom


def chaine_tau(b, depart, p, v, taus, fx):
    prec = depart
    for t in taus:
        nom = f"g{b}_f{tag(v)}_t{int(round(t * 10)):03d}"
        ajouter(nom, p, prec, f_t_alpha_energy_confinement_min=t, **fx)
        prec = nom


# 1. 400 MWe : descente de f_He max jusqu'à 0,05 (pas 0,0125 jusqu'à 0,0625, faisable dans 093, puis 0,005)
chaine_fhe("400", "p400", 400, [0.0875, 0.075, 0.0625, 0.0575, 0.0525, 0.05])
# 400 MWe, τα/τE par pas de 0,5 là où 093 a échoué (0,075 : 7 -> 8,5 ; 0,10 : 8,5 -> 10)
chaine_tau("400", "g400_f0750", 400, 0.075, [6.0, 7.0, 7.5, 8.0, 8.5, 9.0, 9.5, 10.0], {"boundu(109)": 0.075})
chaine_tau("400", "p400", 400, 0.10, [6.0, 7.0, 8.5, 9.0, 9.5, 10.0], {})

# 2. 700 MWe : descente de f_He max par pas de 0,0025 sous 0,075 (093 : 0,075 -> 0,0625 échoue)
chaine_fhe("700", "r700", 700, [0.0875, 0.075, 0.0725, 0.07, 0.0675, 0.065, 0.0625, 0.06, 0.0575, 0.055, 0.0525, 0.05])
# 700 MWe, τα/τE par pas de 0,5
chaine_tau("700", "g700_f0750", 700, 0.075, [5.5, 6.0, 6.5, 7.0], {"boundu(109)": 0.075})
chaine_tau("700", "r700", 700, 0.10, [5.5, 6.0, 6.5, 7.0, 7.5, 8.0], {})

# 3. Minimum de coût en puissance à f_He max 0,075 (093 : coût 534,87 à 400 MWe, 568,13 à 700 MWe)
prec = "g400_f0750"
for p in (450, 500, 550, 600, 650):
    nom = f"c{p}_f0750"
    ajouter(nom, p, prec, **{"boundu(109)": 0.075})
    prec = nom
prec = "g400_f0750"
for p in (350, 300):
    nom = f"c{p}_f0750"
    ajouter(nom, p, prec, **{"boundu(109)": 0.075})
    prec = nom

DESCRIPTION = (
    "A-06d, suite de 093 (règle 4, provisoire). Base large_tokamak_rr10_IN.DAT, figure de mérite R0. "
    "Questions : (1) les cendres d'hélium rendent-elles infaisables 400 MWe à f_He max 0,05 et 700 MWe sous "
    "f_He max 0,075, ou ce sont des échecs de continuation ? Descente de boundu(109) par pas de 0,005 (400 MWe) "
    "et 0,0025 (700 MWe), boundl(109) abaissée à 0,01 et départ de la variable 109 mis sous la borne (093 : "
    "départ 0,049 sous la borne basse 0,05 -> erreur d'entrée). (2) Jusqu'où monte tau_alpha/tau_E min par pas "
    "de 0,5 (093 : échecs 7 -> 8,5 à f_He 0,075 et 8,5 -> 10 à 0,10 pour 400 MWe ; 5 -> 6 à 0,075 et 6 -> 7 à 0,10 "
    "pour 700 MWe) ? (3) À f_He max 0,075, à quelle puissance est le minimum du coût (chaîne 300-650 MWe depuis "
    "g400_f0750) ? Contrôle : r700 R0 9,42005951762 m, g400_f0750 R0 8,3437 m, g700_f0750 R0 11,4696 m (093)."
)
spec = {"description": DESCRIPTION, "base": "references/large_tokamak_rr10_IN.DAT", "configs": configs}
noms = [c["nom"] for c in configs]
assert len(noms) == len(set(noms)), "noms en double"
assert all(c.get("depart_de") in (None, *noms) for c in configs)
(ICI / "campagne.json").write_text(json.dumps(spec, ensure_ascii=False, indent=1) + "\n")
print(len(configs), "configurations")
