"""A-05f7 : écrit la campagne 086 (règle 4 : continuation par 1 MWe au-delà du plafond de 085).

085 : dernier faisable j14_1466 (depuis c14_1460) ; j14_1468 (depuis c14_1460, pas de 8 MWe)
et c14_1470 échouent. Aucun pas de 1-2 MWe n'est parti de j14_1466. On refait à l'identique
la chaîne de 085 jusqu'à j14_1466 (085 a reproduit 034 à <= 4e-5 près en R0 sur les points
communs du divertor 14), puis :
  - m14 : chaîne par 1 MWe depuis j14_1466 jusqu'à 1476 ;
  - n14 : pas parallèles de +1 à +4 MWe depuis j14_1466 ;
  - h14 : pas de 1 MWe depuis j14_1464 (1465), puis 1466 depuis 1465 (contrôle).
Lancer : python -I genere_campagne.py
"""
import json
from pathlib import Path

ICI = Path(__file__).resolve().parent
SORTIE = ICI.parents[1] / "campagnes" / "086_plafond_div14_pas1" / "campagne.json"
COMMUN = {"boundu(3)": 25.0, "boundl(3)": 5.0, "p_fusion_total_max_mw": 8000}
D14 = {"p_div_bt_q_aspect_rmajor_max_mw": 14}
CTF = {"boundu(60)": 150000.0}
configs = []


def ajoute(nom, pnet, depart=None, **extra):
    p = dict(COMMUN)
    p["p_plant_electric_net_required_mw"] = pnet
    p.update(extra)
    c = {"nom": nom, "params": p}
    if depart:
        c["depart_de"] = depart
    configs.append(c)
    return nom


# Chaîne de 085, mêmes noms, mêmes pas
prec = ajoute("p400", 400)
for p in range(500, 1101, 100):
    prec = ajoute(f"r{p}", p, prec)
prec = ajoute("r1100_pd14", 1100, prec, **D14)
for p in range(1125, 1376, 25):
    prec = ajoute(f"d14_{p}", p, prec, **D14)
for p in range(1380, 1386, 5):
    prec = ajoute(f"e14_{p}", p, prec, **D14)
prec = ajoute("c14_1390", 1390, prec, **D14, **CTF)
for p in range(1400, 1461, 10):
    prec = ajoute(f"c14_{p}", p, prec, **D14, **CTF)
ajoute("j14_1464", 1464, "c14_1460", **D14, **CTF)
ajoute("j14_1466", 1466, "c14_1460", **D14, **CTF)

# Continuation fine au-delà du plafond
prec = "j14_1466"
for p in range(1467, 1477):
    prec = ajoute(f"m14_{p}", p, prec, **D14, **CTF)
for d in (2, 3, 4):
    ajoute(f"n14_{1466 + d}", 1466 + d, "j14_1466", **D14, **CTF)
ajoute("h14_1465", 1465, "j14_1464", **D14, **CTF)
ajoute("h14_1466", 1466, "h14_1465", **D14, **CTF)

noms = [c["nom"] for c in configs]
assert len(noms) == len(set(noms)), "noms en double"
assert all(c.get("depart_de") in (None, *noms[:i]) for i, c in enumerate(configs))

description = (
    "A-05f7 (provisoire, grand tokamak non publié ; A-04 ARC à faire). Base "
    "references/large_tokamak_rr10_IN.DAT, divertor 14, c_tf_turn <= 150 kA. Question (règle 4) : "
    "le plafond de 1466 MWe trouvé en 085 (j14_1466 faisable ; j14_1468 et c14_1470 échouent en "
    "violant le divertor de 2,2 % et 4,8 %) tient-il par pas de 1 MWe depuis le dernier faisable ? "
    "Chaîne de 085 refaite jusqu'à j14_1466 (contrôle : R0 14,33615 m, coût 485,551), puis m14 : "
    "1 MWe par 1 MWe jusqu'à 1476 ; n14 : +2 à +4 MWe depuis j14_1466 ; h14 : 1465 depuis j14_1464 "
    "puis 1466. À l'analyse : dernier faisable à 1 MWe près, contraintes à marge nulle (Psep > PLH, "
    "divertor), c_tf_turn et f_a_tf_turn_cable_copper au plafond."
)
SORTIE.parent.mkdir(parents=True, exist_ok=True)
SORTIE.write_text(json.dumps({"base": "references/large_tokamak_rr10_IN.DAT",
                              "description": description, "configs": configs},
                             ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
print(SORTIE, len(configs), "configurations")
