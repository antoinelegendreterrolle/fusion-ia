"""Génère campagne.json de 061 (A-02e). Lancer : python3 -I generer.py"""
import json
from pathlib import Path

DESC = ("A-02e. A-02d (calculs/a02d_convention_popcon/conventions_q.txt, provisoire) predit a la main qu'en convention "
        "coherente (W integre sur les profils, densite ligne dans IPB98, comme PROCESS) le point publie de SPARC "
        "(Creely 2020, doi:10.1017/S0022377820001257 : Pfus 140 MW, Q 11) demande H98 1,082 avec alphan 0,33 et 1,057 "
        "avec alphan 0,43 (P_RF 11,1 MW), parce que le POPCON publie calcule W ~ <n><T> (Body, Hasse & Creely 2023, "
        "arXiv:2311.05016). Question : a quel hfact PROCESS redonne-t-il Pfus 140 MW et Q 11 au calage d'Ip (q95 3,44, "
        "rr 1,0 comme 057), et l'ecart a la prediction est-il < 0,02 ? Balayage hfact 1,00 a 1,15 par 0,025 pour "
        "alphan 0,33 et 0,43 ; controles an33/an43 hfact 1,00 = 057 (an33_q3_44, an43_q3_44). Variantes fni 0,25 a "
        "hfact 1,10 et 1,15 : secours si la CD divise par zero quand le bootstrap depasse fni 0,2 (060). Mode evaluation.")
configs = []
for an in (0.33, 0.43):
    for i in range(7):
        h = round(1.0 + 0.025 * i, 3)
        configs.append({"nom": f"an{int(round(an*100))}_h{int(round(h*1000))}",
                        "params": {"q95": 3.44, "f_p_plasma_core_rad_reduction": 1.0, "alphan": an, "hfact": h}})
    for h in (1.10, 1.15):
        configs.append({"nom": f"an{int(round(an*100))}_h{int(round(h*1000))}_fni25",
                        "params": {"q95": 3.44, "f_p_plasma_core_rad_reduction": 1.0, "alphan": an, "hfact": h,
                                   "f_c_plasma_non_inductive": 0.25}})
d = {"description": DESC, "base": "references/sparc_IN.DAT", "configs": configs}
Path(__file__).with_name("campagne.json").write_text(json.dumps(d, ensure_ascii=False, indent=1) + "\n")
print(len(configs), "configurations")
