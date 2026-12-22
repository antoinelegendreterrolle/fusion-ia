"""Ecrit campagne.json de la campagne 060 (A-02c, question 2). Formes tirees de
calculs/a02c_sparc_portee/choix_060.txt (profils_piedestal.py). Lancer : python3 -I generer.py"""
import json
from pathlib import Path

NE = 3.1e20
FORMES = [  # (nom, rho_ped, n_sep/<n>, n_ped/<n>, alphan (ions, nu 1,33), T_ped keV, tbeta, alphat)
    ("r90_t18", 0.90, 0.50, 0.85, 1.115, 1.82, 1.5, 1.017),
    ("r90_t22", 0.90, 0.30, 0.90, 1.204, 2.19, 1.5, 1.079),
    ("r90_t37", 0.90, 0.30, 0.90, 1.204, 3.65, 2.5, 2.651),
    ("r94_t15", 0.94, 0.50, 0.70, 0.786, 1.46, 1.5, 1.118),
    ("r94_t22", 0.94, 0.30, 0.85, 1.326, 2.19, 2.0, 1.712),
    ("r94_t37", 0.94, 0.50, 0.70, 0.786, 3.65, 3.0, 4.405),
]
# f_c_plasma_non_inductive : la base a 0,2 ; avec piedestal le bootstrap depasse 0,2 et PROCESS divise par 0 (test local).
# Test local : 0,4 ajoute ~10 MW de CD (Pinj 21,2 MW) ; on essaie 0,25 et 0,30 (CD ~ (fni - fBS) x ~50 MW).
configs = [{"nom": "ctrl_an33_q3_44", "params": {"q95": 3.44, "f_p_plasma_core_rad_reduction": 1.0, "alphan": 0.33}},
           ] + [{"nom": f"ctrl_an33_q3_44_fni{int(100*f)}", "params": {"q95": 3.44, "f_p_plasma_core_rad_reduction": 1.0,
                 "alphan": 0.33, "f_c_plasma_non_inductive": f}} for f in (0.25, 0.30)]
for nom, rp, ns, npd, an, tp, tb, at in FORMES:
    for q in (3.44, 3.3):
      for fni in (0.25, 0.30):
        configs.append({"nom": f"{nom}_q{str(q).replace('.', '_')}_fni{int(100*fni)}", "params": {
            "q95": q, "f_p_plasma_core_rad_reduction": 1.0, "i_plasma_pedestal": 1,
            "i_nd_plasma_pedestal_separatrix": 0,
            "radius_plasma_pedestal_density_norm": rp, "radius_plasma_pedestal_temp_norm": rp,
            "nd_plasma_pedestal_electron": round(npd * NE, -17), "nd_plasma_separatrix_electron": round(ns * NE, -17),
            "alphan": an, "temp_plasma_pedestal_kev": tp, "temp_plasma_separatrix_kev": 0.1,
            "tbeta": tb, "alphat": at, "f_c_plasma_non_inductive": fni}})
desc = ("A-02c, question 2. Le calcul a la main (calculs/a02c_sparc_portee/profils_piedestal.txt) montre qu'a <T> 7,3 keV "
        "volumique, nu_ni 1,33 et nu_Te 2,5 publies (Creely 2020, doi:10.1017/S0022377820001257), 485 formes a piedestal "
        "regulieres (forme PROCESS) donnent a la fois H98 = 1 +-5 % (P_loss = W/tau_E, 0,7 a 4,6 MW de rayonnement de coeur) "
        "et Pfus 140 MW +-5 %. Question : avec ces formes (6 choisies par choix_060.py : rho_ped 0,90 / 0,94, T_ped 1,5 a "
        "3,7 keV), PROCESS, qui calcule lui-meme <T> par le bilan de puissance, retrouve-t-il Pfus 140 MW et Q 11 au calage "
        "d'Ip (q95 3,44, Ip 8,705 MA) ? Est-il toujours 11-13 % plus froid et tau_E +15 % (campagne 057) ? q95 3,3 = "
        "sensibilite au calage. Controle ctrl_an33_q3_44 = 057/an33_q3_44 (parabolique, alphan 0,33). f_c_plasma_non_inductive 0,25 et 0,30 au lieu de 0,2 pour les formes a piedestal (sinon bootstrap > 0,2 et division par zero dans le bloc de CD, test local ; 0,4 ajoutait 10 MW de CD) : effet mesure par ctrl_an33_q3_44_fni25/30 ; lire Pinj et corriger Q (garder la plus petite fni qui converge). rr 1,0, mode "
        "evaluation, i_nd_plasma_pedestal_separatrix 0 (densites absolues, comme 027). Limite : PROCESS n'a qu'un profil "
        "de densite (forme ionique nu 1,33 ici). A lire : Pfus, Q, Te, tauE, W, Ploss, H98, ne0/<ne>, te0/<te>.")
camp = {"base": "references/sparc_IN.DAT", "description": desc, "configs": configs}
Path(__file__).with_name("campagne.json").write_text(json.dumps(camp, indent=1, ensure_ascii=False) + "\n")
print(len(configs), "configurations")
