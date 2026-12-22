"""A-02c : choisit les formes a piedestal de la campagne 060 parmi les formes regulieres de profils_piedestal.py
qui donnent H98 auto-coherent 1 +-5 % et Pfus 140 MW +-5 % (a <T> 7,3 keV volumique impose). Lancer : python3 -I choix_060.py"""
import io, contextlib, os, sys, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
with contextlib.redirect_stdout(io.StringIO()):
    import profils_piedestal as p
r = p.res
h = np.array([p.TAU / p.tau98(x[8], p.NE * x[11] / 1e19) for x in r])
k = (r[:, 3] <= 1.5) & (np.abs(h - 1) <= 0.05) & (np.abs(r[:, 10] / p.PFUS_PUB - 1) <= 0.05)
s = r[k]
# une forme par (rho_ped, T_ped bas/milieu/haut) : la plus proche de 140 MW
for rp in (0.90, 0.94):
    for tlo, thi in ((0.0, 0.3), (0.3, 0.5), (0.5, 1.0)):
        q = s[(s[:, 0] == rp) & (s[:, 4] >= tlo) & (s[:, 4] < thi)]
        if not len(q):
            continue
        b = q[np.argmin(np.abs(q[:, 10] - 140))]
        print(f"rho_ped {b[0]:.2f} n_sep {b[1]:.2f} n_ped {b[2]:.2f} alphan_i {b[3]:.3f} T_ped {b[4]*p.TM:.2f} keV "
              f"tbeta {b[5]:.1f} alphat {b[6]:.3f} : W/tau {b[8]:.2f} MW Pfus {b[10]:.1f} MW")
