"""A-04 : genere campagne.json (reproduction d'ARC en 0D, mode evaluation, base corrigee apres 046).
python3 genere_campagne.py"""
import json
from pathlib import Path

ICI = Path(__file__).resolve().parent
C = []


def add(nom, **p):
    C.append({"nom": nom, "params": p})


def s(x):
    return str(x).replace(".", "_")


# Controle : doit redonner le test local du 2026-12-18 (Pfus 188,73 MW, Ip 6,04 MA, <Te> 8,01 keV)
add("pub")
add("pub_fcu05", f_a_tf_turn_cable_copper=0.5)  # aimant : attendu sans effet sur Pfus et Q
# Autres racines de l'equilibre de puissance (Te itere) : point de depart plus chaud
add("pub_te20", temp_plasma_electron_vol_avg_kev=20.0)
add("pub_te27", temp_plasma_electron_vol_avg_kev=27.0)
# Calage de Ip sur 7,8 MA (test local : Ip 6,04 MA a q95 7,2 -> q95 ~ 5,6 attendu)
for q in [5.0, 5.2, 5.4, 5.6, 5.8, 6.0, 6.5, 7.0, 7.6]:
    add(f"q95_{s(q)}", q95=q)
# kappa publie lu comme kappa95 (PROCESS : kappa95 = kappa / 1,12)
add("k95_184", kappa=2.06)
add("k95_184_q", kappa=2.06, q95=6.4)
# Sensibilites a q95 7,2 (publie) et a q95 5,6 (Ip ~ 7,8 MA)
VAR = {
    "h98_1_6": dict(hfact=1.6),
    "h98_2_0": dict(hfact=2.0),
    "h89_2_8": dict(i_confinement_time=6, hfact=2.8),
    "alphan_0_3": dict(alphan=0.3),
    "alphan_0_35": dict(alphan=0.35),
    "alphat_0_86": dict(alphat=0.86),
    "alphat_1_1": dict(alphat=1.1),
    "he_0_03": dict(f_nd_alpha_thermal_electron=0.03),
    "he_0_08": dict(f_nd_alpha_thermal_electron=0.08),
    "sans_o": {"f_nd_impurity_electrons(6)": 0.0},
    "rr_0_6": dict(f_p_plasma_core_rad_reduction=0.6),
    "sync_0_4": dict(f_sync_reflect=0.4),
    "sync_0_8": dict(f_sync_reflect=0.8),
    "gcd_0_25": dict(eta_cd_norm_ecrh=0.25),
    "gcd_0_40": dict(eta_cd_norm_ecrh=0.40),
    "chauf_10": dict(p_hcd_primary_extra_heat_mw=10.0),
    "tri03": dict(triang=0.3),
    "tri05": dict(triang=0.5),
    "tri06": dict(triang=0.6),
}
for nom, p in VAR.items():
    add(nom, **p)
for nom, p in VAR.items():
    add(f"ip_{nom}", q95=5.6, **p)
add("ip_te20", q95=5.6, temp_plasma_electron_vol_avg_kev=20.0)

desc = ("A-04 (2e essai, base corrigee : la campagne 046 a echoue entierement sur bcritsc = 60 T hors plage). "
        "Question : PROCESS v3.4.2 en mode evaluation, alimente par les parametres publies d'ARC (Sorbom 2015, arXiv:1409.3540, "
        "tableau 1 : R0 3,3 m, a 1,13 m, kappa 1,84, B0 9,2 T, <n> 1,3e20, n0 1,8e20, T0/<T> 27/14, H98 1,8, q95 7,2, "
        "100 % non inductif, Pext 38,6 MW), retrouve-t-il Pfus 525 MW et Q = 13,6 (ecart <= 15 %) ? Test local de la base : "
        "Pfus 188,7 MW, Ip 6,04 MA, <Te> 8,0 keV : la campagne cherche d'ou vient l'ecart. Controles : Ip 7,8 MA, fBS 0,63, "
        "tauE 0,64 s, betaN 2,59, <T> 14 keV. Variantes : aimant (sans effet attendu), depart chaud (autre racine), calage de Ip par q95, "
        "kappa lu comme kappa95, et sensibilites (H, profils, He/O, rr, synchrotron, gamma_CD, chauffage, triangularite) "
        "a q95 7,2 et a q95 5,6. Base references/arc_IN.DAT (conducteur TF ARTIFICIEL, voir l'en-tete).")
camp = {"base": "references/arc_IN.DAT", "description": desc, "configs": C}
noms = [c["nom"] for c in C]
assert len(noms) == len(set(noms))
(ICI / "campagne.json").write_text(json.dumps(camp, ensure_ascii=False, indent=1) + "\n")
print(len(C), "configurations")
