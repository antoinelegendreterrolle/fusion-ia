"""A-05f6 : écrit la campagne 085 (divertor 14, c_tf_turn <= 150 kA, base large_tokamak_rr10).

Chaînes copiées de 034 (mêmes pas, mêmes bornes boundu(3) 25 / boundl(3) 5, Pfus max 8000),
mais démarrées à froid de la base rr 1,0 (pas de continuation rr 0,6 -> 0,8 -> 1,0).
Lancer : python -I genere_campagne.py
"""
import json
from pathlib import Path

ICI = Path(__file__).resolve().parent
SORTIE = ICI.parents[1] / "campagnes" / "085_divertor14_ctf150_rr10" / "campagne.json"
COMMUN = {"boundu(3)": 25.0, "boundl(3)": 5.0, "p_fusion_total_max_mw": 8000}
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


# Tronc : 400 -> 1100 MWe par 100 (démarrage à froid de la base, contrôle `ref` de 035)
prec = ajoute("p400", 400)
for p in range(500, 1101, 100):
    prec = ajoute(f"r{p}", p, prec)
tronc = prec  # r1100

# Divertor 12 (contrôle du plafond 1296 MWe de 034 sur la nouvelle base)
prec = ajoute("r1100_pd12", 1100, tronc, p_div_bt_q_aspect_rmajor_max_mw=12)
for p in range(1125, 1276, 25):
    prec = ajoute(f"d12_{p}", p, prec, p_div_bt_q_aspect_rmajor_max_mw=12)
for p in range(1280, 1296, 5):
    prec = ajoute(f"e12_{p}", p, prec, p_div_bt_q_aspect_rmajor_max_mw=12)
for p in range(1296, 1301):
    ajoute(f"k12_{p}", p, "e12_1295", p_div_bt_q_aspect_rmajor_max_mw=12)

# Divertor 14, conducteur de la base (c_tf_turn <= 90 kA) : plafond 1387 MWe en 034
prec = ajoute("r1100_pd14", 1100, tronc, p_div_bt_q_aspect_rmajor_max_mw=14)
for p in range(1125, 1376, 25):
    prec = ajoute(f"d14_{p}", p, prec, p_div_bt_q_aspect_rmajor_max_mw=14)
for p in range(1380, 1386, 5):
    prec = ajoute(f"e14_{p}", p, prec, p_div_bt_q_aspect_rmajor_max_mw=14)
for p in range(1386, 1391):
    ajoute(f"k14_{p}", p, "e14_1385", p_div_bt_q_aspect_rmajor_max_mw=14)

# Divertor 14, c_tf_turn <= 150 kA depuis e14_1385 (c14_1390, c14_1400 de 034),
# puis chaîne par 10 MWe jusqu'à 1600 et, depuis chaque point de la chaîne,
# pas parallèles de +2, +4, +6, +8 MWe (pour ne pas perdre la zone d'un échec).
prec = ajoute("c14_1390", 1390, "e14_1385", p_div_bt_q_aspect_rmajor_max_mw=14, **CTF)
prec = ajoute("c14_1400", 1400, prec, p_div_bt_q_aspect_rmajor_max_mw=14, **CTF)
chaine = [prec]
for p in range(1410, 1601, 10):
    prec = ajoute(f"c14_{p}", p, prec, p_div_bt_q_aspect_rmajor_max_mw=14, **CTF)
    chaine.append(prec)
for nom in chaine[:-1]:
    base = int(nom.split("_")[1])
    for d in (2, 4, 6, 8):
        ajoute(f"j14_{base + d}", base + d, nom, p_div_bt_q_aspect_rmajor_max_mw=14, **CTF)
# Chaîne grossière indépendante par 25 MWe depuis c14_1400 (si la chaîne fine casse sur un
# point isolé, celle-ci peut passer au-delà)
prec = "c14_1400"
for p in range(1425, 1701, 25):
    prec = ajoute(f"g14_{p}", p, prec, p_div_bt_q_aspect_rmajor_max_mw=14, **CTF)

noms = [c["nom"] for c in configs]
assert len(noms) == len(set(noms)), "noms en double"
assert all(c.get("depart_de") in (None, *noms[: i]) for i, c in enumerate(configs))

description = (
    "A-05f6 (provisoire, grand tokamak non publié ; A-04 ARC à faire). Base "
    "references/large_tokamak_rr10_IN.DAT (rr 1,0, limite de beta sur le beta total depuis A-05i16). "
    "Question : à divertor 14 (PsepBt/qAR <= 14) avec c_tf_turn <= 150 kA (boundu(60)), où se ferme "
    "la fenêtre de Psep (Psep > PLH et divertor ensemble à marge nulle) ? En 034 (ancienne base + rr 1,0 "
    "en paramètre) : marge Psep > PLH 0,0253 à 1390 MWe et 0,0202 à 1400 MWe, plafond non atteint. "
    "Chaînes de 034 refaites sur la nouvelle base à partir d'un démarrage à froid (contrôles : plafond "
    "1296 MWe à divertor 12 avec k12_1296..1300, 1387 MWe à divertor 14 avec le conducteur de la base, "
    "k14_1386..1390). Puis c14 : chaîne par 10 MWe de 1400 à 1600 MWe, pas parallèles j14 de +2 à +8 MWe "
    "depuis chaque point de la chaîne, et chaîne grossière g14 par 25 MWe jusqu'à 1700 MWe. À l'analyse : "
    "dernier faisable à 2 MWe près, contraintes à marge nulle au plafond (Psep > PLH, divertor, autres), "
    "comparaison au plafond de 1296 MWe à divertor 12 : le gain du divertor 14 est-il limité par le "
    "conducteur TF ou par Psep > PLH ?"
)
SORTIE.parent.mkdir(parents=True, exist_ok=True)
SORTIE.write_text(json.dumps({"base": "references/large_tokamak_rr10_IN.DAT",
                              "description": description, "configs": configs},
                             ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
print(SORTIE, len(configs), "configurations")
