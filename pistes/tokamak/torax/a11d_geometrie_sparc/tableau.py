"""A-11d — Tableau des calculs TORAX (`serie_d*.json`) face aux valeurs publiées et à A-11n.

Valeurs publiées (Rodriguez-Fernandez et al. 2020, doi:10.1017/S0022377820001075) reprises de
`../a11c_sparc_rf2020/cas_rf2020.py` (PUBLIE) et de A-11e (Q de la fig. 6c relus : 9,047 au point EPED,
3,063 à T_ped/2, `../a11e_piedestal/relecture/relecture.txt`).
Usage : python -I tableau.py > tableau.txt
"""
import glob, json, os

ICI = os.path.dirname(os.path.abspath(__file__))
Q_PUB = {'scie': 9.047, 'scie_ttop12': 3.063}
A11N = {'scie': os.path.join(ICI, '..', 'a11n_scie', 'serie_n4_eped_f1_s005.json'),
        'scie_ttop12': os.path.join(ICI, '..', 'a11n_scie', 'serie_n5_ttop12_f1_s005.json')}
print('Publié (Rodriguez-Fernandez 2020) : Q 9,0 (tableau 3) / 9,047 (fig. 6c, EPED) / 3,063 (fig. 6c, T_ped/2) ;')
print('  H98 1,0 / 1,047 / 0,754 (fig. 6c) ; q95 ≈ 3,4 ; f_bootstrap ≈ 0,12 ; <Te>/<Ti> 8,2/7,8 keV (tableau 3).')
print('Fichier d\'équilibre : frontière κ 1,955, δ haut 0,561, δ bas 0,491 (verif_eqdsk.txt) ; POPCON du dépôt : κ_sep 1,97, δ_sep 0,54.')
print()
print(f"{'calcul':26s} {'géom.':5s} {'Tped':5s} {'s_cr':5s} {'lsf':6s} {'Q moyen':>9s} {'écart':>8s} {'Pfus':>7s} {'H98':>6s} {'q95':>6s} {'f_bs':>6s} {'V m3':>7s} {'<Te>':>6s} {'<Ti>':>6s} {'Te0':>6s} {'période':>8s} {'inv.':>6s}")
lignes = []
for f in sorted(glob.glob(os.path.join(ICI, 'serie_d*.json'))):
    d = json.load(open(f)); g = d['geometrie']; r = d['reglages']
    lignes.append((d['nom'], g['choix'], r['variante'], r['s_critical'], g['last_surface_factor'], d, g))
for nom, geo, var, sc, lsf, d, g in lignes:
    ec = 100 * (d['Q_moy'] / Q_PUB[var] - 1)
    print(f"{nom:26s} {geo:5s} {'1' if var == 'scie' else '1/2':5s} {sc:<5} {str(lsf):6s} {d['Q_moy']:9.4f} {ec:+7.1f}% {d['Pfus_MW_moy']:7.2f} "
          f"{g['H98']:6.3f} {g['q95']:6.3f} {g['f_bootstrap']:6.3f} {g['V_m3']:7.3f} {g['T_e_volume_avg']:6.2f} {g['T_i_volume_avg']:6.2f} "
          f"{d['Te0_keV_moy']:6.2f} {d['periode_mediane_s'] or float('nan'):8.3f} {d['rayon_inversion_median'] or float('nan'):6.3f}")
print()
print('Contrôles contre A-11n (même calcul, forme ITER hybride remise à l\'échelle) :')
for nom, geo, var, sc, lsf, d, g in lignes:
    if geo == 'iter':
        ref = json.load(open(A11N[var]))
        print(f"  {nom} : Q {d['Q_moy']!r} contre {ref['nom']} {ref['Q_moy']!r} -> {'identique au bit près' if d['Q_moy'] == ref['Q_moy'] else 'DIFFÉRENT'}")
print()
print('Rapport Q(T_ped/2) / Q(EPED) (publié 3,063 / 9,047 = %.3f) :' % (3.063 / 9.047))
idx = {(geo, var, sc, lsf): d['Q_moy'] for nom, geo, var, sc, lsf, d, g in lignes}
for geo, sc, lsf in [('iter', 0.05, None), ('sparc', 0.05, 0.99), ('sparc', 0.05, 0.995), ('sparc', 0.1, 0.99)]:
    a, b = idx.get((geo, 'scie_ttop12', sc, lsf)), idx.get((geo, 'scie', sc, lsf))
    if a and b:
        print(f"  {geo:5s} s_critical {sc} lsf {lsf} : {a:.4f} / {b:.4f} = {a / b:.3f}")
