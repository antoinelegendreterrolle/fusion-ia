"""A-12e : rapport au seuil L-H du plateau nominal de SPARC (cas TORAX de A-12d) selon plusieurs lois.

Usage : python -I seuils.py ; ecrit seuils.txt a cote. Entrees : derniers echantillons (t = 14 s) des
fichiers ../a12d_transition_lh/c25_11_h07.json, c25_15.json, c25.json (plateau, dW/dt ~ 0).
Lois (Delabie et al. 2026, Nucl. Fusion 66 036016, doi:10.1088/1741-4326/ae39f2, acces ouvert) :
  ITPA 2008, eq. (1) : P = 0.0488 n^0.717 B^0.803 S^0.941, n = densite LIGNE (1e20), sur P_loss (eq. 2)
  TC-26(Bt), eq. (5) : P/S = 0.0441 B^0.580 n^1.08 (2/Meff)^0.975 D, D = 1 (HT) ou 1.93 (VT), sur P_loss
  TC-26(Bt,Psep), eq. (6) : Psep/S = 0.030 B^0.73 n^1.07 (2/Meff)^0.97 D, D = 1 ou 2.17 ('not recommended
      for extrapolation')
P_loss = Paux + Palpha + Pohm (rayonnement non retire, eq. 2) ; P_net = P_heat de TORAX (rayonnement retire).
S est deduit de la loi de Martin de TORAX (qui contient 2/A_eff, A-12d) : P_martin = 0.0488 n^0.717 B^0.803 S^0.941 (2/2.5).
Convention de A-12d (Hughes 2025) : P_net / (0.9456 P_martin) (densite volumique).
"""
import json
from pathlib import Path

ICI = Path(__file__).resolve().parent
A12D = ICI.parent / "a12d_transition_lh"
B, MEFF = 12.2, 2.5  # SPARC plein champ (Delabie 2026 table 5 : Bt 12,2 T) ; D-T 50/50
L = []
for nom in ["c25_11_h07", "c25_15", "c25"]:
    e = json.loads((A12D / f"{nom}.json").read_text())["echantillons_0_5s"][-1]
    n = e["ne_ligne_1e20"]
    pm = e["P_LH_martin_MW"]
    S = (pm / (0.0488 * n ** 0.717 * B ** 0.803 * (2 / MEFF))) ** (1 / 0.941)
    ploss = e["Paux_MW"] + e["Palpha_MW"] + e["Pohm_MW"]
    pnet = e["P_heat_MW"]
    p08 = 0.0488 * n ** 0.717 * B ** 0.803 * S ** 0.941 * (2 / MEFF)  # = pm
    p26 = 0.0441 * S * B ** 0.580 * n ** 1.08 * (2 / MEFF) ** 0.975
    p26s = 0.030 * S * B ** 0.73 * n ** 1.07 * (2 / MEFF) ** 0.97
    L.append(f"== {nom} (t {e['t_s']:.2f} s) : Paux {e['Paux_MW']:.2f}, Palpha {e['Palpha_MW']:.2f}, Pohm {e['Pohm_MW']:.3f}, "
             f"P_loss {ploss:.2f}, P_net {pnet:.2f}, P_rad deduit {ploss - pnet:.2f} MW ; n ligne {n:.4f}e20, "
             f"n vol {e['ne_vol_1e20']:.4f}e20 ; S deduit {S:.2f} m2 (Delabie : 58)")
    L.append(f"   A-12d (Hughes, P_net / 0.9456 Martin)   : {pnet / (0.9456 * pm):.3f}")
    L.append(f"   ITPA 2008 sur P_loss (n ligne)          : {ploss / p08:.3f}   (seuil {p08:.2f} MW)")
    L.append(f"   TC-26(Bt) sur P_loss, D = 1             : {ploss / p26:.3f}   (seuil {p26:.2f} MW ; TC-26/2008 = {p26 / p08:.3f})")
    L.append(f"   TC-26(Bt) sur P_loss, D = 1,93          : {ploss / (1.93 * p26):.3f}")
    L.append(f"   TC-26(Bt,Psep) sur P_net, D = 1         : {pnet / p26s:.3f}   (seuil {p26s:.2f} MW)")
    L.append(f"   TC-26(Bt,Psep) sur P_net, D = 2,17      : {pnet / (2.17 * p26s):.3f}")
# controle : table 5 de Delabie 2026, SPARC DT, n = 2,0e20, Bt 12,2 T, S = 58 m2 : 2008 21,8 MW, TC-26(Bt) 18,8 MW
c08 = 0.0488 * 2 ** 0.717 * B ** 0.803 * 58 ** 0.941
c26 = 0.0441 * 58 * B ** 0.580 * 2 ** 1.08 * (2 / MEFF) ** 0.975
c26s = 0.030 * 58 * B ** 0.73 * 2 ** 1.07 * (2 / MEFF) ** 0.97
L.append(f"Controle table 5 (n 2e20, S 58) : ITPA 2008 {c08:.1f} MW (publie 21,8 ; sans 2/Meff) ; "
         f"avec 2/Meff {c08 * 2 / MEFF:.1f} ; TC-26(Bt) {c26:.1f} (publie 18,8) ; TC-26(Bt,Psep) {c26s:.1f} (publie 18,6)")
txt = "\n".join(L) + "\n"
(ICI / "seuils.txt").write_text(txt)
print(txt)
