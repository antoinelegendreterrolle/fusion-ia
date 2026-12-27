"""A-11e — Compare les profils TORAX (variantes scie, scie_ttop23, scie_ttop12, `profils_*.json`)
aux profils TRANSP + TGLF de la fig. 6(d) (`fig6d_courbes.json`), et Q selon deux conventions.

Usage : python -I comparer.py > comparer.txt
"""
import json, os
import numpy as np

ICI = os.path.dirname(os.path.abspath(__file__))
fig = json.load(open(os.path.join(ICI, 'fig6d_courbes.json')))
fig6c = json.load(open(os.path.join(ICI, '..', 'a11c_sparc_rf2020', 'rf2020_courbes.json')))['fig6c']
CAS = [('scie', 1.0, 'EPED'), ('scie_ttop23', 2 / 3, '2/3 EPED'), ('scie_ttop12', 0.5, '1/2 EPED')]


def pub(cas, esp):
    c = [c for c in fig['cas'] if c['cas'] == cas and c['espece'] == esp][0]
    r, T, e = map(np.array, (c['rho'], c['T_keV'], c['epaisseur']))
    ok = e < 0.5  # hors chute verticale du piédestal
    return r[ok], T[ok]


print('Source publiée : fig. 6(d) de doi:10.1017/S0022377820001075, lue en vecteurs (résidu étalonnage %.3f keV).' % fig['residu_y_keV'])
print('TORAX : profils `moyenne2` (moyenne sur 4-8 s) et `pic` (pas où Te(0) est maximal sur 4-8 s).\n')
print('## 1. Températures en quelques rayons (keV) : publié / TORAX moyenne / TORAX pic')
rhos = [0.0, 0.2, 0.4, 0.5, 0.6, 0.8, 0.94]
res = {}
for v, f, cas in CAS:
    d = json.load(open(os.path.join(ICI, f'profils_{v}.json')))
    for esp, var in (('Te', 'T_e'), ('Ti', 'T_i')):
        rp, Tp = pub(cas, esp)
        pr = d['profils'][var]; r = np.array(pr['rho'])
        moy, pic = np.array(pr['moyenne2']), np.array(pr['pic'])
        lig = []
        for x in rhos:
            a = np.interp(x, rp, Tp); b = np.interp(x, r, moy); c = np.interp(x, r, pic)
            lig.append(f'{x:.2f}: {a:5.2f} / {b:5.2f} / {c:5.2f}')
        print(f'- {cas:9s} {esp} | ' + ' | '.join(lig))
        m = rp <= 0.94
        n_all = float(100 * np.sqrt(np.mean((np.interp(rp[m], r, moy) - Tp[m]) ** 2)) / np.mean(Tp[m]))
        m2 = (rp >= 0.5) & (rp <= 0.94)
        n_ext = float(100 * np.sqrt(np.mean((np.interp(rp[m2], r, moy) - Tp[m2]) ** 2)) / np.mean(Tp[m2]))
        rap_p = float(np.interp(0.5, rp, Tp) / np.interp(0.94, rp, Tp))
        rap_t = float(np.interp(0.5, r, moy) / np.interp(0.94, r, moy))
        res[(v, esp)] = dict(NRMSD_0_094=n_all, NRMSD_05_094=n_ext, T05_T094_pub=rap_p, T05_T094_torax=rap_t,
                             T0_pub=float(Tp[0]), T0_moy=float(moy[0]), T05_pub=float(np.interp(0.5, rp, Tp)),
                             T05_moy=float(np.interp(0.5, r, moy)))
print('\n## 2. Écarts de profils (moyenne TORAX contre publié) et raideur T(0,5)/T(0,94)')
print('| cas | espèce | NRMSD 0-0,94 (%) | NRMSD 0,5-0,94 (%) | T(0,5)/T(0,94) publié | TORAX | T(0) publié | TORAX moy |')
print('|---|---|---|---|---|---|---|---|')
for v, f, cas in CAS:
    for esp in ('Te', 'Ti'):
        x = res[(v, esp)]
        print(f"| {cas} | {esp} | {x['NRMSD_0_094']:.1f} | {x['NRMSD_05_094']:.1f} | {x['T05_T094_pub']:.3f} | {x['T05_T094_torax']:.3f} | {x['T0_pub']:.2f} | {x['T0_moy']:.2f} |")
print('\n## 3. Chute relative quand le piédestal passe de EPED à 1/2 (rapport cas / EPED)')
for esp in ('Te', 'Ti'):
    for cle, nom in (('T05', 'T(0,5)'), ('T0', 'T(0)')):
        pp = res[('scie_ttop12', esp)][cle + '_pub'] / res[('scie', esp)][cle + '_pub']
        tt = res[('scie_ttop12', esp)][cle + '_moy'] / res[('scie', esp)][cle + '_moy']
        print(f'- {esp} {nom} : publié ×{pp:.3f}, TORAX ×{tt:.3f}')

print('\n## 4. Q selon la convention (Q publié : fig. 6c, lu en vecteurs en A-11c)')
print('Article, p. 2 : « Q represents the ratio between the total fusion power and the external power absorbed in the plasma ».')
print('Indice numérique de convention : point POPCON Q = 11,2 sur la limite Pfus = 140 MW (p. 3-4, fig. 1) -> dénominateur 140/11,2 = %.2f MW > P_ICRF 11 MW ;' % (140 / 11.2))
print('point TRANSP : Pfus déduite 107,73 MW (§ 3.3) -> Pfus/11 = %.2f, Pfus/(11 + 1,3 ohmique) = %.2f, publié 9,0.' % (107.73 / 11, 107.73 / 12.3))
print('| cas | Q publié | TORAX Pfus/(P_ICRF+Pohm) | écart | TORAX Pfus/P_ICRF | écart | Pohm TORAX (MW) |')
print('|---|---|---|---|---|---|---|')
Qt = {}
for (v, f, cas), pc in zip(CAS, sorted(fig6c, key=lambda c: -c['T_ped_sur_EPED'])):
    d = json.load(open(os.path.join(ICI, f'profils_{v}.json')))
    q1 = d['Pfus_MW_moy2'] / (d['Paux_MW'] + d['Pohm_MW_moy2']); q2 = d['Pfus_MW_moy2'] / d['Paux_MW']
    Qt[v] = (q1, q2, pc['Q'])
    print(f"| {cas} | {pc['Q']:.2f} | {q1:.2f} | {100 * (q1 / pc['Q'] - 1):+.1f} % | {q2:.2f} | {100 * (q2 / pc['Q'] - 1):+.1f} % | {d['Pohm_MW_moy2']:.2f} |")
print('\nRapports Q(1/2)/Q(EPED) : publié %.3f ; TORAX (avec Pohm) %.3f ; TORAX (sans Pohm) %.3f' % (
    Qt['scie_ttop12'][2] / Qt['scie'][2], Qt['scie_ttop12'][0] / Qt['scie'][0], Qt['scie_ttop12'][1] / Qt['scie'][1]))
print('Rapports Q(2/3)/Q(EPED) : publié %.3f ; TORAX (avec Pohm) %.3f ; TORAX (sans Pohm) %.3f' % (
    Qt['scie_ttop23'][2] / Qt['scie'][2], Qt['scie_ttop23'][0] / Qt['scie'][0], Qt['scie_ttop23'][1] / Qt['scie'][1]))

print('\n## 5. Diagnostic : mêmes cas sans dents de scie (`--sans_scie`)')
print('EPED sans dents de scie = variante `base` de A-11c (`../a11c_sparc_rf2020/sparc_rf2020_base.json`).')
base = json.load(open(os.path.join(ICI, '..', 'a11c_sparc_rf2020', 'sparc_rf2020_base.json')))['torax']
qb = base['Pfus_MW_moy2'] / (base['Paux_MW'] + base['Pohm_MW_moy2'])
print('| cas | Q publié | Q TORAX sans scie | écart | H98 publié | H98 TORAX | NRMSD Te / Ti 0-0,94 (%) | T(0) Te / Ti TORAX (publié) |')
print('|---|---|---|---|---|---|---|---|')
pubc = {round(c['T_ped_sur_EPED'], 3): c for c in fig6c}
print(f"| EPED | {pubc[1.0]['Q']:.2f} | {qb:.2f} | {100 * (qb / pubc[1.0]['Q'] - 1):+.1f} % | {pubc[1.0]['H98']:.3f} | {base['H98_moy2']:.3f} | 21.5 / 19.3 (A-11c, fig. 3b) | — |")
qs = {'scie': qb}
for v, f, cas in CAS[1:]:
    d = json.load(open(os.path.join(ICI, f'profils_{v}_sans_scie.json')))
    q = d['Pfus_MW_moy2'] / (d['Paux_MW'] + d['Pohm_MW_moy2']); qs[v] = q
    pc = pubc[round(f, 3)]
    nr, t0 = [], []
    for esp, var in (('Te', 'T_e'), ('Ti', 'T_i')):
        rp, Tp = pub(cas, esp); pr = d['profils'][var]; r = np.array(pr['rho']); moy = np.array(pr['moyenne2'])
        m = rp <= 0.94
        nr.append(100 * np.sqrt(np.mean((np.interp(rp[m], r, moy) - Tp[m]) ** 2)) / np.mean(Tp[m]))
        t0.append(f'{moy[0]:.2f} ({Tp[0]:.2f})')
    print(f"| {cas} | {pc['Q']:.2f} | {q:.2f} | {100 * (q / pc['Q'] - 1):+.1f} % | {pc['H98']:.3f} | {d['H98_moy2']:.3f} | {nr[0]:.1f} / {nr[1]:.1f} | {' / '.join(t0)} |")
print('\nRapports Q(1/2)/Q(EPED) sans dents de scie : TORAX %.3f (publié 0,338) ; Q(2/3)/Q(EPED) : %.3f (publié 0,563)' % (
    qs['scie_ttop12'] / qs['scie'], qs['scie_ttop23'] / qs['scie']))
