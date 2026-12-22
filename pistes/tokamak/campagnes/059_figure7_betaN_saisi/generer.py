"""A-05i12 : genere campagne.json de la campagne 059 (limite de beta reellement saisie).
Lancer : python3 -I generer.py"""
import json
from pathlib import Path

B = {"boundu(3)": 12.0, "boundl(3)": 5.0}
F7 = dict(B, i_figure_merit=7)
DN2 = dict(F7, f_nd_plasma_electron_limit_max=2.0)
DQ = dict(DN2, **{"boundl(18)": 2.0})
S = lambda d, bn: dict(d, i_beta_norm_max=0, beta_norm_max=bn)
C = [
    {"nom": "ref", "params": B},
    {"nom": "c7", "params": F7, "depart_de": "ref"},
    {"nom": "p7_dn2_00", "params": DN2, "depart_de": "c7"},
    {"nom": "d_dn2_q2_00", "params": DQ, "depart_de": "p7_dn2_00"},
    # controle du diagnostic : saisie 3,6 = 4 x li (0,9), doit redonner d_dn2_q2_00
    {"nom": "u_bn3_60", "params": S(DQ, 3.6), "depart_de": "d_dn2_q2_00"},
]
prec = "u_bn3_60"
for bn in [3.8, 4.0, 4.25, 4.5, 5.0]:
    nom = f"b_bn{bn:.2f}".replace(".", "_")
    C.append({"nom": nom, "params": S(DQ, bn), "depart_de": prec})
    prec = nom
for bn in [4.0, 5.0]:
    C.append({"nom": f"pb_bn{bn:.2f}".replace(".", "_"), "params": S(DQ, bn), "depart_de": "d_dn2_q2_00"})
# la limite 3,0 ecrite dans la base (jamais appliquee) : que coute-t-elle ?
C.append({"nom": "l_dn2_q2_bn3_00", "params": S(DQ, 3.0), "depart_de": "d_dn2_q2_00"})
C.append({"nom": "l_dn2_bn3_00", "params": S(DN2, 3.0), "depart_de": "p7_dn2_00"})
C.append({"nom": "l_c7_bn3_00", "params": S(F7, 3.0), "depart_de": "c7"})
# controle a densite x1 : beta non saturee, gain attendu nul
C.append({"nom": "k_c7_bn5_00", "params": S(F7, 5.0), "depart_de": "c7"})
desc = (
    "A-05i12 (suite de 058). Diagnostic : dans PROCESS v3.4.2, i_beta_norm_max vaut 1 par defaut (Wesson, "
    "beta_norm_max = 4 x ind_plasma_internal_norm = 4 x 0,9 = 3,6) ; la valeur beta_norm_max 3,0 de "
    "large_tokamak_rr10_IN.DAT est ecrasee, d'ou l'effet nul de 058. Ici i_beta_norm_max 0 (valeur saisie). "
    "Controle : u_bn3_60 (saisie 3,6) doit redonner d_dn2_q2_00. Question : a densite x2 et q95 borne 2,0 "
    "(figure 7, capex), en relachant la limite de beta thermique 3,6 -> 3,8 -> 4,0 -> 4,25 -> 4,5 -> 5,0 (chaine "
    "b_, departs paralleles pb_), combien gagne le capex, q95 redescend-il vers 2,0, quel verrou prend le relais "
    "(bobine TF, divertor, tau_alpha/tau_E) ? Et que coute la limite 3,0 que la base croyait imposer "
    "(l_ : densite x2 avec et sans q95 2,0, densite x1) ? Controle k_c7_bn5_00 : gain nul attendu."
)
camp = {"base": "references/large_tokamak_rr10_IN.DAT", "description": desc, "configs": C}
Path(__file__).with_name("campagne.json").write_text(json.dumps(camp, indent=1, ensure_ascii=False) + "\n")
print(len(C), "configurations")
