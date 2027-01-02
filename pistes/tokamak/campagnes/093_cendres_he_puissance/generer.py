"""Génère campagne.json de la campagne 093 (A-06d). Lancer : python -I generer.py"""
import json
from pathlib import Path

ICI = Path(__file__).resolve().parent
COMMUN = {"boundu(3)": 25.0, "boundl(3)": 5.0, "p_fusion_total_max_mw": 8000}
configs = []


def ajouter(nom, pnet, depart=None, **extra):
    p = dict(COMMUN, p_plant_electric_net_required_mw=pnet)
    p.update(extra)
    c = {"nom": nom, "params": p}
    if depart:
        c["depart_de"] = depart
    configs.append(c)


# 1. Chaîne de 086 copiée à l'identique (contrôle au bit près : r700 R0 9,42005951762363)
chaine = [("p400", 400, None), ("r500", 500, "p400"), ("r600", 600, "r500"), ("r700", 700, "r600"),
          ("r800", 800, "r700"), ("r900", 900, "r800"), ("r1000", 1000, "r900"), ("r1100", 1100, "r1000")]
for nom, p, d in chaine:
    ajouter(nom, p, d)
# Branche fine entre 600 et 700 MWe (la bascule hfact -> f_He a lieu entre r600 et r700 dans 086)
for nom, p, d in [("t625", 625, "r600"), ("t650", 650, "t625"), ("t675", 675, "t650")]:
    ajouter(nom, p, d)
points = [(n, p) for n, p, _ in chaine] + [("t625", 625), ("t650", 650), ("t675", 675)]

# 2. Prix des trois relâchements à chaque puissance (mêmes valeurs que 089/090)
for nom, p in points:
    ajouter(f"x_{nom}_tau45", p, nom, f_t_alpha_energy_confinement_min=4.5)
    ajouter(f"x_{nom}_fhe011", p, nom, **{"boundu(109)": 0.11})
    ajouter(f"x_{nom}_h132", p, nom, **{"boundu(10)": 1.32})

# 3. Grille f_He max x tau_alpha/tau_E min à 400 et 700 MWe, par petits pas (règle 4).
#    Resserrer f_He max : valeur de départ de la variable d'itération 109 mise sous la
#    nouvelle borne (leçon de 091 : départ au-dessus de la borne -> erreur d'entrée).
def fhe_params(v):
    return {"boundu(109)": v, "f_nd_alpha_thermal_electron": round(min(v - 0.001, 0.099), 4)}

for base, p in [("p400", 400), ("r700", 700)]:
    b = base[1:]
    noeuds = {0.10: base}
    for chemin in ([0.125, 0.15], [0.0875, 0.075, 0.0625, 0.05]):
        prec = base
        for v in chemin:
            nom = f"g{b}_f{int(round(v * 10000)):04d}"
            extra = {"boundu(109)": v} if v > 0.10 else fhe_params(v)
            ajouter(nom, p, prec, **extra)
            noeuds[v] = prec = nom
    for v in (0.05, 0.075, 0.10, 0.15):
        fx = {"boundu(109)": v}
        ajouter(f"g{b}_f{int(round(v * 10000)):04d}_t045", p, noeuds[v],
                f_t_alpha_energy_confinement_min=4.5, **fx)
        prec = noeuds[v]
        for t in (6.0, 7.0, 8.5, 10.0):
            nom = f"g{b}_f{int(round(v * 10000)):04d}_t{int(t * 10):03d}"
            ajouter(nom, p, prec, f_t_alpha_energy_confinement_min=t, **fx)
            prec = nom

# 4. À 700 MWe, f_He max 0,15 et hfact 1,32 ensemble : le confinement redevient-il le verrou ?
ajouter("g700_f1500_h132", 700, "g700_f1500", **{"boundu(109)": 0.15, "boundu(10)": 1.32})

DESCRIPTION = (
    "A-06d (provisoire). Question : à partir de quelle puissance les cendres d'hélium plafonnent-elles "
    "le confinement utile, et comment ce verrou dépend-il des deux hypothèses qui le fixent, la fraction "
    "d'hélium maximale f_He max (boundu(109), 0,10 dans la base, valeur du fichier d'exemple UKAEA) et "
    "tau_alpha/tau_E min (contrainte 62, 5 = défaut de PROCESS) ? Base large_tokamak_rr10_IN.DAT, figure "
    "de mérite R0. (1) Chaîne p400-r1100 de 086 copiée à l'identique (contrôle : r700 R0 9,42005951762363), "
    "plus t625/t650/t675 depuis r600 : dans 086, hfact est en butée jusqu'à r600 et f_nd_alpha_thermal_electron "
    "l'est à partir de r700. (2) À chacune des 11 puissances, trois relâchements depuis le point : tau_alpha/tau_E "
    "5 -> 4,5 (x_*_tau45), f_He max 0,10 -> 0,11 (x_*_fhe011), hfact max 1,2 -> 1,32 (x_*_h132) : gain relatif de "
    "R0 et du coût ; la puissance où le prix de hfact tombe à ~0 et celui de f_He monte localise la bascule. "
    "(3) À 400 et 700 MWe, grille f_He max 0,05 / 0,075 / 0,10 / 0,15 x tau_alpha/tau_E min 4,5 / 5 / 6 / 7 / 8,5 / 10, "
    "par chaînes de continuation à petits pas (f_He par 0,0125-0,025, puis tau par 1-1,5) ; en resserrant f_He max, "
    "la valeur de départ de la variable d'itération 109 est mise sous la borne. Recalcul attendu (contre-expertise "
    "PR #10) : f_He requis = ratio x tau_E x S_alpha / n_e = 0,1006 à r700, 0,075 à 400 MWe : à 400 MWe la bascule "
    "devrait apparaître vers f_He max 0,075 ou tau 7. (4) g700_f1500_h132 : à f_He 0,15, hfact redevient-il le "
    "verrou ? Un échec n'est pas une infaisabilité (règle 4) : pas plus petit à la campagne suivante."
)
spec = {"description": DESCRIPTION, "base": "references/large_tokamak_rr10_IN.DAT", "configs": configs}
noms = [c["nom"] for c in configs]
assert len(noms) == len(set(noms)), "noms en double"
(ICI / "campagne.json").write_text(json.dumps(spec, ensure_ascii=False, indent=1) + "\n")
print(len(configs), "configurations")
