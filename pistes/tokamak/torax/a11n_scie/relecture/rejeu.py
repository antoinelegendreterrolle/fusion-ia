"""A-11o — Rejeu indépendant de `n5_ttop12_f1_s005` et test de la dérive du courant (fenêtre 24-30 s).

Calculs TORAX 2.0.0 relancés par l'exécution de relecture (depuis `pistes/tokamak/torax/a11n_scie/`,
puis `mv serie_r_*.json relecture/`) :
  python -I cas_n.py --variante scie_ttop12 --nom r_n5_rejeu --t_final 14 --max_steps 40000 --t_bascule 4 --s_critical 0.05 --fenetre 8
  python -I cas_n.py --variante scie_ttop12 --nom r_n5_long  --t_final 30 --max_steps 80000 --t_bascule 4 --s_critical 0.05 --fenetre 24
  python -I cas_n.py --variante scie        --nom r_n4_long  --t_final 30 --max_steps 80000 --t_bascule 4 --s_critical 0.05 --fenetre 24
Q publié (fig. 6c relue dans A-11e) : 9,047 (EPED) et 3,063 (T_ped/2).
Usage : python -I rejeu.py > rejeu.txt
"""
import json, os
ICI = os.path.dirname(os.path.abspath(__file__))
Q_PUB = {'scie': 9.047, 'scie_ttop12': 3.063}
R = {}
for n in ['r_n5_rejeu', 'r_n5_long', 'r_n4_long']:
    d = json.load(open(os.path.join(ICI, f'serie_{n}.json'))); R[n] = d
    qp = Q_PUB[d['variante']]
    print(f"{n} : {d['erreur_torax']}, fin {d['t_final_atteint_s']:.1f} s, fenêtre {d['fenetre_debut_s']:.0f}-{d['t_final_atteint_s']:.0f} s ; "
          f"crashs {d['n_crash_fenetre']}, période {d['periode_mediane_s']:.3f} s ; Q {d['Q_moy']:.4f} "
          f"({d['Q_min_max'][0]:.3f}-{d['Q_min_max'][1]:.3f}) ; écart publié {100*(d['Q_moy']/qp-1):+.1f} % "
          f"(sommet du cycle {100*(d['Q_min_max'][1]/qp-1):+.1f} %) ; q0 {d['q0_moy']:.3f} ; "
          f"Te0 {d['Te0_keV_min_max'][0]:.2f}-{d['Te0_keV_min_max'][1]:.2f} keV ; inversion rho {d['rayon_inversion_median']:.3f}")
o = json.load(open(os.path.join(ICI, '..', 'serie_n5_ttop12_f1_s005.json')))
print(f"\nRejeu contre A-11n (n5_ttop12_f1_s005) : Q {R['r_n5_rejeu']['Q_moy']:.4f} contre {o['Q_moy']:.4f} "
      f"(écart relatif {R['r_n5_rejeu']['Q_moy']/o['Q_moy']-1:+.1e})")
print(f"Q(1/2)/Q(EPED), fenêtre 24-30 s, s_critical 0,05 : {R['r_n5_long']['Q_moy']/R['r_n4_long']['Q_moy']:.3f} (publié {3.063/9.047:.3f})")
