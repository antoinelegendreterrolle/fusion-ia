"""A-04 : genere campagne.json (reproduction d'ARC en 0D, mode evaluation). python3 genere_campagne.py"""
import json
from pathlib import Path

ICI = Path(__file__).resolve().parent
C = []


def add(nom, **p):
    C.append({"nom": nom, "params": p})


add("pub")  # base : q95 7,2, triang 0,4, H98 1,8, gamma_CD deduit, Nb3Sn utilisateur 60 T / 40 K
# Itineraires aimant (le point pub ne depend pas de l'aimant en mode evaluation)
add("pub_cu", i_tf_sup=0)
add("pub_bc45", bcritsc=45.0, tcritsc=30.0)
add("pub_nb3sn_iter", i_tf_sc_mat=1)  # attendu : echec (NaN, test local)
# Calage de Ip (7,8 MA publie) par q95
for q in [6.5, 6.8, 7.0, 7.4, 7.6, 8.0]:
    add(f"q95_{str(q).replace('.', '_')}", q95=q)
# Triangularite non publiee : a q95 7,2, et a q95 qui garde Ip ~ 7,8 MA (geometrie_arc.py)
for t, qip in [(0.3, 6.78), (0.5, 7.73), (0.6, 8.25)]:
    s = str(t).replace(".", "")
    add(f"tri{s}", triang=t)
    add(f"tri{s}_ip78", triang=t, q95=qip)
# Confinement
add("h98_1_6", hfact=1.6)
add("h98_2_0", hfact=2.0)
add("h89_2_8", i_confinement_time=6, hfact=2.8)  # ITER 89-P, H89 = 2,8 (tableau 1)
# Profils (lecture du tableau 1 : n0 1,8 ou 1,75 dans le texte ; T0 27 ou 26 keV dans le texte)
add("alphan_0_35", alphan=0.35)
add("alphat_0_86", alphat=0.86)
add("alphat_1_1", alphat=1.1)
add("alphan_0_3", alphan=0.3)
# Composition non publiee
add("he_0_03", f_nd_alpha_thermal_electron=0.03)
add("he_0_08", f_nd_alpha_thermal_electron=0.08)
add("sans_o", **{"f_nd_impurity_electrons(6)": 0.0})
add("rr_0_6", f_p_plasma_core_rad_reduction=0.6)
add("sync_0_4", f_sync_reflect=0.4)
add("sync_0_8", f_sync_reflect=0.8)
# Puissance externe : gamma_CD et chauffage additionnel
add("gcd_0_25", eta_cd_norm_ecrh=0.25)
add("gcd_0_40", eta_cd_norm_ecrh=0.40)
add("chauf_10", p_hcd_primary_extra_heat_mw=10.0)

desc = ("A-04. Question : la chaine PROCESS v3.4.2 en mode evaluation, alimentee par les parametres publies d'ARC "
        "(Sorbom 2015, arXiv:1409.3540, tableau 1 : R0 3,3 m, a 1,13 m, kappa 1,84, B0 9,2 T, <n> 1,3e20, n0 1,8e20, "
        "T0/<T> 27/14, H98 1,8, q95 7,2, 100 % non inductif, Pext 38,6 MW), retrouve-t-elle Pfus 525 MW et "
        "Q = 525/38,6 = 13,6 (ecart <= 15 %) ? Ip publie 7,8 MA, fBS 0,63, tauE 0,64 s, betaN 2,59 servent de controles. "
        "Variantes : itineraire aimant (sans effet attendu), calage de q95, triangularite non publiee, H98 +/-11 % et H89 2,8, "
        "lecture des profils, composition (He, O), rr, reflexion synchrotron, gamma_CD et chauffage additionnel. "
        "Base references/arc_IN.DAT (en-tete : sources et choix non publies).")
camp = {"base": "references/arc_IN.DAT", "description": desc, "configs": C}
noms = [c["nom"] for c in C]
assert len(noms) == len(set(noms))
(ICI / "campagne.json").write_text(json.dumps(camp, ensure_ascii=False, indent=1) + "\n")
print(len(C), "configurations")
