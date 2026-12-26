"""A-05i15 : analyse de 072. Usage : python -I verif_072.py ; ecrit verif_072.txt a cote."""
import csv
from pathlib import Path
ICI = Path(__file__).resolve().parent
r = {x["nom"]: x for x in csv.DictReader((ICI / "resultats.csv").open())}
o = {x["nom"]: x for x in csv.DictReader((ICI.parent / "059_figure7_betaN_saisi/resultats.csv").open())}
f = lambda d, n, k: float(d[n][k])
L = []
L.append("1. Controles (meme configuration que 059) :")
for n in ["ref", "c7", "p7_dn2_00", "d_dn2_q2_00"]:
    L.append(f"   {n}: capex 072 {f(r,n,'capex_MUSD1990'):.4f} / 059 {f(o,n,'capex_MUSD1990'):.4f} "
             f"({100*(f(r,n,'capex_MUSD1990')/f(o,n,'capex_MUSD1990')-1):+.4f} %), "
             f"R0 {f(r,n,'R0_m'):.6f} / {f(o,n,'R0_m'):.6f}, identique au bit pres : {r[n]['capex_MUSD1990']==o[n]['capex_MUSD1990']}")
L.append(f"   t_c7 contre c7 (072) : capex {100*(f(r,'t_c7','capex_MUSD1990')/f(r,'c7','capex_MUSD1990')-1):+.4f} %, "
         f"betaN total {f(r,'t_c7','betaN'):.4f}")
L.append("2. Cout de la limite sur le beta total (meme campagne, meme point de depart) :")
for t, d in [("t_dn2_00", "p7_dn2_00"), ("t_dn2_q2_00", "d_dn2_q2_00"), ("s_bn3_60", "d_dn2_q2_00")]:
    L.append(f"   {t} / {d} : capex {f(r,t,'capex_MUSD1990'):.2f} / {f(r,d,'capex_MUSD1990'):.2f} "
             f"({100*(f(r,t,'capex_MUSD1990')/f(r,d,'capex_MUSD1990')-1):+.2f} %), R0 {f(r,t,'R0_m'):.4f} / {f(r,d,'R0_m'):.4f} "
             f"({100*(f(r,t,'R0_m')/f(r,d,'R0_m')-1):+.2f} %), betaN total {f(r,t,'betaN'):.4f} / {f(r,d,'betaN'):.4f}")
L.append("3. Leviers relatifs a c7 (figure 7, sans levier) :")
for n in ["p7_dn2_00", "d_dn2_q2_00", "t_dn2_00", "t_dn2_q2_00", "s_bn3_60"]:
    ref = "t_c7" if n[0] in "ts" else "c7"
    L.append(f"   {n} / {ref} : capex {100*(f(r,n,'capex_MUSD1990')/f(r,ref,'capex_MUSD1990')-1):+.2f} %")
L.append(f"   apport du q95 2,0 avec beta total : t_dn2_q2_00 / t_dn2_00 = "
         f"{100*(f(r,'t_dn2_q2_00','capex_MUSD1990')/f(r,'t_dn2_00','capex_MUSD1990')-1):+.3f} % ; "
         f"avec beta thermique : d_dn2_q2_00 / p7_dn2_00 = {100*(f(r,'d_dn2_q2_00','capex_MUSD1990')/f(r,'p7_dn2_00','capex_MUSD1990')-1):+.3f} %")
L.append("4. Continuation (regle 4) : s_bn3_60 / t_dn2_q2_00 : capex "
         f"{100*(f(r,'s_bn3_60','capex_MUSD1990')/f(r,'t_dn2_q2_00','capex_MUSD1990')-1):+.4f} %, R0 "
         f"{100*(f(r,'s_bn3_60','R0_m')/f(r,'t_dn2_q2_00','R0_m')-1):+.4f} % ; s_bn3_80 capex {f(r,'s_bn3_80','capex_MUSD1990'):.2f}")
L.append("5. Bornes et contraintes :")
for n in r:
    L.append(f"   {n}: statut {r[n]['statut']}, bornes {r[n]['bornes_atteintes']!r}, beta active : {'β' in r[n]['actives']}")
L.append(f"Interpolation S-03 a remplacer : +4,5 % (calculs/s03_relecture/relecture.txt) ; calcule : "
         f"{100*(f(r,'t_dn2_q2_00','capex_MUSD1990')/f(r,'d_dn2_q2_00','capex_MUSD1990')-1):+.2f} % "
         f"(ecart {100*(f(r,'t_dn2_q2_00','capex_MUSD1990')/f(r,'d_dn2_q2_00','capex_MUSD1990')-1)-4.5:+.2f} point)")
t = "\n".join(L) + "\n"
(ICI / "verif_072.txt").write_text(t); print(t)
