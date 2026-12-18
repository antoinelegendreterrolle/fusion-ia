"""A-04b : genere campagne.json (ARC, calage de H98 a Ip 7,8 MA ; suite de 047).
python3 genere_campagne.py"""
import json
from pathlib import Path

ICI = Path(__file__).resolve().parent
C = []


def add(nom, **p):
    C.append({"nom": nom, "params": p})


def s(x):
    return f"{x:.2f}".replace(".", "_")


# Lecture 1 : kappa 1,84 de separatrice, delta 0,4 ; q95 5,6 -> Ip 7,770 MA (047 : q95_5_6, controle)
for h in [1.80, 1.85, 1.90, 1.95, 2.00, 2.05, 2.10, 2.20]:
    add(f"a_h{s(h)}", q95=5.6, hfact=h)
# Lecture 2 : kappa publie = kappa95 (kappa 2,06) ; q95 6,645 -> Ip ~ 7,80 MA (loi ITER, verif_047.py)
for h in [1.80, 1.90, 2.00, 2.10]:
    add(f"k_h{s(h)}", kappa=2.06, q95=6.645, hfact=h)
# Lecture 3 : delta 0,6 (V 140,6 m3, le plus proche de 141 publie) ; q95 6,04 -> Ip ~ 7,80 MA
for h in [1.80, 1.90, 2.00, 2.10]:
    add(f"t_h{s(h)}", triang=0.6, q95=6.04, hfact=h)
# Helium 3 % (seule entree non publiee qui pese plus de 10 % en 047) avec la lecture 1
for h in [1.80, 1.90, 2.00]:
    add(f"he3_h{s(h)}", q95=5.6, hfact=h, f_nd_alpha_thermal_electron=0.03)

desc = ("A-04b (suite de 047). En 047, Ip cale sur 7,8 MA (q95 5,6) donne Pfus 418 MW (-20,4 %) et Q 11,27 (-17,1 %) "
        "avec H98 1,8 publie ; H98 2,0 donne 490 MW et <T> 13,8 keV. Question : quel H98 redonne Pfus 525 MW et <T> 14 keV "
        "a Ip 7,8 MA, et Q y est-il dans +-15 % de 13,6 ? Trois lectures de la geometrie publiee (kappa 1,84 separatrice ; "
        "kappa 1,84 = kappa95 ; delta 0,6), et He 3 %. Controle : a_h1_80 doit redonner q95_5_6 de 047 au bit pres. "
        "Base references/arc_IN.DAT (conducteur TF ARTIFICIEL, sans effet sur le plasma : 047 pub_fcu05).")
camp = {"base": "references/arc_IN.DAT", "description": desc, "configs": C}
noms = [c["nom"] for c in C]
assert len(noms) == len(set(noms))
(ICI / "campagne.json").write_text(json.dumps(camp, ensure_ascii=False, indent=1) + "\n")
print(len(C), "configurations")
