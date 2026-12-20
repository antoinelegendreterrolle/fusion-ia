"""A-04e : genere campagne.json (ARC, calage Pfus 525 MW avec bootstrap cale ; suite de 049 et A-04d).
python3 genere_campagne.py"""
import json
from pathlib import Path

ICI = Path(__file__).resolve().parent
C = []


def add(nom, **p):
    C.append({"nom": nom, "params": p})


def s(x):
    return f"{x:.2f}".replace(".", "_")


# Controle : doit redonner 049/a_h1_80 (= 047/q95_5_6) au bit pres
add("ctl_h1_80", q95=5.6, hfact=1.8)
# Profil de courant cale sur le fBS publie (A-04d : alphaj 2,79 redonne 0,63 au point publie, Wilson)
for h in [1.80, 1.85, 1.90, 1.95, 2.00, 2.05, 2.10, 2.15]:
    add(f"aj_h{s(h)}", q95=5.6, hfact=h, alphaj=2.79)
# Profil de courant de Wesson (alphaj = q*/q0 - 1, calcule par PROCESS) : choix physique, pas un calage
for h in [1.80, 1.90, 2.00, 2.10]:
    add(f"wes_h{s(h)}", q95=5.6, hfact=h, i_alphaj=1)
# Autre modele de bootstrap : Sauter (i_bootstrap_current 4), profils paraboliques, q parabolique q0 -> q95
for h in [1.80, 1.90, 2.00, 2.10]:
    add(f"sau_h{s(h)}", q95=5.6, hfact=h, i_bootstrap_current=4)
# He 3 % (levier le plus fort de 049) avec alphaj 2,79
for h in [1.80, 1.90]:
    add(f"he3aj_h{s(h)}", q95=5.6, hfact=h, alphaj=2.79, f_nd_alpha_thermal_electron=0.03)

desc = ("A-04e (suite de 049 et A-04d). En 049, Pfus 525 MW demande H98 2,03-2,10 et Q y depasse de +32 a +115 % "
        "parce que le bootstrap de PROCESS (Wilson, alphaj 1,0 par defaut) monte a 0,74-0,86 contre 0,63 publie, "
        "donc Pinj baisse. A-04d : alphaj 2,79 redonne fBS 0,63 au point publie. Question : avec un bootstrap cale "
        "(alphaj 2,79 ; alphaj de Wesson calcule par PROCESS ; modele de Sauter), Q revient-il dans +-15 % de 13,6 "
        "la ou Pfus vaut 525 MW (ou dans +-15 %), et Pinj se rapproche-t-elle de 38,6 MW ? alphaj ne change ici que "
        "le bootstrap (Ip par la loi ITER i_plasma_current 4, li saisi 0,9). Lecture a de 049 (kappa 1,84 separatrice, "
        "delta 0,4, q95 5,6, Ip 7,77 MA). Controle : ctl_h1_80 = 049/a_h1_80. Test local : Sauter sature sur f_c_plasma_bootstrap_max 0,95 des H98 1,8 (Pinj 5,3 MW) : la serie sau_ montre jusqu ou va ce plafond. Colonnes fBS et alphaj ajoutees a campagne.py. Base references/arc_IN.DAT non modifiee.")
camp = {"base": "references/arc_IN.DAT", "description": desc, "configs": C}
noms = [c["nom"] for c in C]
assert len(noms) == len(set(noms))
(ICI / "campagne.json").write_text(json.dumps(camp, ensure_ascii=False, indent=1) + "\n")
print(len(C), "configurations")
