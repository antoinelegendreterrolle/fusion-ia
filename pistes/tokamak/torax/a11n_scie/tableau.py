"""A-11n — Tableau des calculs (`serie_*.json`) et comparaison aux valeurs publiées.

Valeurs publiées (Rodriguez-Fernandez et al. 2020, doi:10.1017/S0022377820001075) reprises de
A-11e : Q à T_ped EPED 9,047 et à T_ped/2 3,063 (fig. 6c relue, `../a11e_piedestal/relecture/
relecture.txt`) ; période de dents de scie ≈ 1 s et rayon d'inversion r/a ≈ 0,5 (§ 3.5 p. 14, cités
par le DESK, A-11n). Usage : python -I tableau.py > tableau.txt
"""
import json, os
ICI = os.path.dirname(os.path.abspath(__file__))
Q_PUB = {'scie': 9.047, 'scie_ttop12': 3.063}
noms = ['n1_controle', 'n2_eped_f1', 'n3_ttop12_f1', 'n4_eped_f1_s005', 'n5_ttop12_f1_s005']
R = {n: json.load(open(os.path.join(ICI, f'serie_{n}.json'))) for n in noms}
print('nom | variante | facteur courant après 4 s | s_critical | période médiane [s] | crashs/pas | '
      'rayon inversion (rho) | rho(q=1) max | Q moy | Q min-max | écart Q publié | Te0 min-max [keV] | Pfus [MW] | Pohm [MW]')
for n, d in R.items():
    r = d['reglages']
    f = r['facteur_apres'] if r['t_bascule'] is not None else 200
    sc = r['s_critical'] if r['s_critical'] is not None else 0.1
    qp = Q_PUB[d['variante']]
    print(f"{n} | {d['variante']} | {f:g} | {sc:g} | {d['periode_mediane_s']:.3f} | {d['fraction_pas_avec_crash']:.3f} | "
          f"{d['rayon_inversion_median']:.3f} | {d['rho_q1_min_max'][1]:.3f} | {d['Q_moy']:.3f} | "
          f"{d['Q_min_max'][0]:.3f}-{d['Q_min_max'][1]:.3f} | {100 * (d['Q_moy'] / qp - 1):+.1f} % | "
          f"{d['Te0_keV_min_max'][0]:.2f}-{d['Te0_keV_min_max'][1]:.2f} | {d['Pfus_MW_moy']:.2f} | {d['Pohm_MW_moy']:.3f}")
print()
for a, b, lab in (('n1_controle', None, 'facteur 200 (A-11e : scie_ttop12 Q 1,873)'),
                  ('n2_eped_f1', 'n3_ttop12_f1', 'facteur 1, s_critical 0,1'),
                  ('n4_eped_f1_s005', 'n5_ttop12_f1_s005', 'facteur 1, s_critical 0,05')):
    qa = R[a]['Q_moy']; qb = R[b]['Q_moy'] if b else 1.873
    print(f"Q(1/2)/Q(EPED), {lab} : {qb / qa:.3f} (publié {3.063 / 9.047:.3f}) ; "
          f"Q(1/2) au sommet du cycle : {R[b]['Q_min_max'][1] if b else float('nan'):.3f}")
