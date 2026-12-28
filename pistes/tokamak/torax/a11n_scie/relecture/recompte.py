"""A-11o — Relecture indépendante de A-11n à partir des séries `serie_*.json` (sans passer par
les champs agrégés calculés par `cas_n.py`).

- crashs reconnus de façon indépendante : pas de temps < 1e-4 s (TORAX : crash_step_duration 1e-5 s) ;
- Q moyen recalculé par la règle des trapèzes sur Q(t) = Pfus/(11 + Pohm) refait depuis Pfus et Pohm ;
- dérive dans la fenêtre : pente linéaire de Q(t) et de q(0)(t), Q extrapolé à la fin de la fenêtre
  + 10 s (test de la limite « courant non stationnaire » du README de A-11n).
Usage : python -I recompte.py > recompte.txt
"""
import json, os
import numpy as np
ICI = os.path.dirname(os.path.abspath(__file__))
Q_PUB = {'scie': 9.047, 'scie_ttop12': 3.063}
res = {}
for n in ['n1_controle', 'n2_eped_f1', 'n3_ttop12_f1', 'n4_eped_f1_s005', 'n5_ttop12_f1_s005']:
    d = json.load(open(os.path.join(ICI, '..', f'serie_{n}.json')))
    s = d['serie']
    t = np.array(s['t']); Pf = np.array(s['Pfus_MW']); Po = np.array(s['Pohm_MW']); q0 = np.array(s['q0'])
    Q = Pf / (11.0 + Po)
    t0 = d['fenetre_debut_s']
    m = t >= t0
    dt = np.diff(t)
    crash = np.r_[False, dt < 1e-4]
    tc = t[crash & m]
    per = np.diff(tc)
    tm, Qm, q0m = t[m], Q[m], q0[m]
    Qtrap = np.trapezoid(Qm, tm) / (tm[-1] - tm[0])
    a, b = np.polyfit(tm, Qm, 1)
    aq, _ = np.polyfit(tm, q0m, 1)
    res[n] = Qtrap
    print(f"{n}: fenêtre {tm[0]:.2f}-{tm[-1]:.2f} s ; crashs {len(tc)} sur {m.sum()} pas "
          f"(cas_n : {d['n_crash_fenetre']}/{d['n_pas_fenetre']}) ; période médiane {np.median(per):.3f} s "
          f"(cas_n {d['periode_mediane_s']:.3f}) ; Q trapèzes {Qtrap:.3f} (cas_n {d['Q_moy']:.3f}) ; "
          f"écart publié {100*(Qtrap/Q_PUB[d['variante']]-1):+.1f} % ; pente Q {a:+.4f} /s, "
          f"Q extrapolé à {tm[-1]+10:.0f} s {a*(tm[-1]+10)+b:.3f} ({100*((a*(tm[-1]+10)+b)/Q_PUB[d['variante']]-1):+.1f} %) ; "
          f"pente q0 {aq:+.4f} /s ; q0 {q0m.min():.3f}-{q0m.max():.3f}")
print()
for a, b in (('n2_eped_f1', 'n3_ttop12_f1'), ('n4_eped_f1_s005', 'n5_ttop12_f1_s005')):
    print(f"Q(1/2)/Q(EPED) {b}/{a} : {res[b]/res[a]:.3f} (publié {3.063/9.047:.3f})")
# Ordre de grandeur du facteur 200 : temps de calcul entre deux crashs × 200.
d = json.load(open(os.path.join(ICI, '..', 'serie_n1_controle.json')))
print(f"n1 : période {d['periode_mediane_s']:.4f} s × 200 = {200*d['periode_mediane_s']:.2f} s de diffusion physique du courant")
