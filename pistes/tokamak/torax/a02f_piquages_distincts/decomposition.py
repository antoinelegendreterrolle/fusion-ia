"""A-02f — décomposition de l'écart TORAX / modèle à la main sur le H98 requis (piquages publiés distincts, calé).

H requis = (W / P_loss) / τ98(P_loss), τ98 ∝ n̄^0,41 P^-0,69 (même loi : contrôle ci-dessous)
=> H ∝ W × P_loss^-0,31 × n̄^-0,41 à géométrie de loi égale.
Valeurs à la main : `../../calculs/a02d_convention_popcon/conventions_q.txt` (point publié, <T> 7,3 keV :
W profils 25,773 MJ, Prad 12,25 MW, n̄/<ne> 1,1548 avec <ne> 3,1e20 ; Palpha calée 140 × 3,52/17,59 ; V 21,123 m3).
Valeurs TORAX : `calcul_torax.json` (poids volumiques de TORAX), interpolées à <Te> 7,3 keV.
Lancer : python3 -I decomposition.py > decomposition.txt
"""
import json, os
import numpy as np

ICI = os.path.dirname(os.path.abspath(__file__))
r = json.load(open(os.path.join(ICI, 'calcul_torax.json')))['distincts_1.43_1.33']
T = np.array(r['Te_vol'])
at = lambda k: float(np.interp(7.3, T, np.array(r[k])))
f = 140.0 / at('Pfus')
W_t, nb_t, V_t = at('W'), at('ne_line'), r['V_m3']
pl_t = f * at('Palpha') + 11.1 + 1.7 - 2.25 * at('Pbrems')
W_m, nb_m, V_m = 25.773, 1.1548 * 3.1e20, 21.12295294244969
pl_m = 140.0 * 3.52 / 17.59 + 11.1 + 1.7 - 12.25

# contrôle de la loi : τ98 de TORAX contre la formule écrite à la main avec les entrées de TORAX
c = lambda n, P: 0.0562 * 8.7**0.93 * 12.2**0.15 * (n / 1e19)**0.41 * 2.5**0.19 * 1.85**1.97 * 0.3081**0.58 * 1.75**0.78 * P**-0.69
i = int(np.argmin(abs(T - 7.3)))
print(f"Contrôle de la loi IPB98 : τ98 TORAX {r['tau98_T'][i]:.4f} s, formule à la main avec n̄ et P de TORAX "
      f"{c(r['ne_line'][i], r['Ploss_T'][i]):.4f} s (rapport {r['tau98_T'][i]/c(r['ne_line'][i], r['Ploss_T'][i]):.4f})")
fW, fP, fn = W_t / W_m, (pl_t / pl_m) ** -0.31, (nb_t / nb_m) ** -0.41
print(f"W : TORAX {W_t:.3f} MJ (V {V_t:.3f} m3), main {W_m:.3f} MJ (V {V_m:.3f} m3) -> facteur {fW:.4f} "
      f"(dont volume {V_t/V_m:.4f}, densité d'énergie {fW/(V_t/V_m):.4f})")
print(f"P_loss (P_in - P_rad) : TORAX {pl_t:.2f} MW, main {pl_m:.2f} MW -> facteur {fP:.4f}")
print(f"n̄ : TORAX {nb_t:.4e}, main {nb_m:.4e} -> facteur {fn:.4f}")
print(f"Produit {fW*fP*fn:.4f} : H main 1,100 x produit = {1.100*fW*fP*fn:.4f} ; TORAX calcule {r['H140_calé_P_in - P_rad']:.4f}")
print(f"Ramené au volume du modèle à la main (V 21,123 m3, fusion calée) : {r['H140_calé_P_in - P_rad'] * V_m / V_t:.4f}")
