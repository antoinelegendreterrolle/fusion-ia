"""A-04f : genere campagne.json (base ARC avec profil de courant de Wesson, references/arc_wes_IN.DAT).
Refait le controle de 047 (q95_5_6) et la serie H98 de 049 (quatre lectures) sur la nouvelle base.
python3 genere_campagne.py"""
import json
from pathlib import Path

ICI = Path(__file__).resolve().parent
C = []


def add(nom, **p):
    C.append({"nom": nom, "params": p})


def s(x):
    return f"{x:.2f}".replace(".", "_")


# Point publie de la base (q95 7,2 saisi) et controle de 047 (q95 5,6 : Ip 7,77 MA)
add("pub_q7_2")
add("q95_5_6", q95=5.6)                     # doit redonner 052/wes_h1_80 (meme parametres)
# Serie H98 de 049, lecture a (kappa 1,84 separatrice, delta 0,4, q95 5,6)
for h in [1.80, 1.85, 1.90, 1.95, 2.00, 2.05, 2.10, 2.20]:
    add(f"a_h{s(h)}", q95=5.6, hfact=h)     # a_h1_80/1_90/2_00/2_10 = 052/wes_h* (controles)
# Lecture kappa = kappa95 (kappa 2,06, q95 6,645) et delta 0,6 (q95 6,04), comme en 049
for h in [1.80, 1.90, 2.00, 2.10]:
    add(f"k_h{s(h)}", kappa=2.06, q95=6.645, hfact=h)
for h in [1.80, 1.90, 2.00, 2.10]:
    add(f"t_h{s(h)}", triang=0.6, q95=6.04, hfact=h)
# He 3 %
for h in [1.80, 1.90, 2.00]:
    add(f"he3_h{s(h)}", q95=5.6, hfact=h, f_nd_alpha_thermal_electron=0.03)

spec = {
    "base": "references/arc_wes_IN.DAT",
    "description": (
        "A-04f (suite de 052, A-04e). La base ARC passe au profil de courant de Wesson (i_alphaj 1, alphaj calcule par "
        "PROCESS ; choix de modele et non calage) : references/arc_wes_IN.DAT, arc_IN.DAT inchange. On refait le controle "
        "de 047 (q95_5_6, Ip 7,77 MA) et la serie H98 de 049 sur ses quatre lectures (a : kappa 1,84 separatrice ; "
        "k : kappa = kappa95 ; t : delta 0,6 ; he3 : He 3 %). Question : a Pfus 525 MW, quels H98, Q, Pinj, fBS et betaN "
        "pour chaque lecture ? H98 ~ 2,0 et betaN +24 % sont-ils les seuls ecarts restants a la publication (Sorbom 2015 : "
        "H98 1,8, Q 13,6, Pext 38,6 MW, fBS 0,63, betaN 2,59) ? Controles : q95_5_6 et a_h1_80/1_90/2_00/2_10 doivent "
        "redonner 052/wes_h1_80/1_90/2_00/2_10. Reponse provisoire."
    ),
    "configs": C,
}
noms = [c["nom"] for c in C]
assert len(noms) == len(set(noms))
(ICI / "campagne.json").write_text(json.dumps(spec, ensure_ascii=False, indent=1) + "\n")
print(len(C), "configurations")
