"""Relecture A-12c (2026-12-17) : cas A-12 dans la convention de Hughes 2025 à la densité VOLUMIQUE moyenne.

La légende du tableau 1 de Hughes et al. 2025 (doi:10.1088/1741-4326/adc3a9) indique une densité
« volume averaged » ; le § 3 de README.md évaluait le seuil à la densité de ligne TORAX (3,443e20).
Densité volumique du cas TORAX : profil n_e prescrit de la fig. 3(b) de Rodriguez-Fernandez 2020
(`../a11c_sparc_rf2020/rf2020_courbes.json`, même filtre que `cas_rf2020.courbe`), divisé par le
piquage TORAX ν_ne = n0/<n>_vol = 1,33 (`../a11c_sparc_rf2020/README.md`). Contrôle : moyenne
pondérée en rho (géométrie circulaire) et moyenne de ligne ∫n dρ (à comparer à 3,443e20 de TORAX).
Sortie : relecture.json.
"""
import json, os
import numpy as np
ICI = os.path.dirname(os.path.abspath(__file__))
d = json.load(open(os.path.join(ICI, '..', 'a11c_sparc_rf2020', 'rf2020_courbes.json')))
c = [c for c in d['fig3b']['courbes'] if c['nom'] == 'ne'][0]
r, y, e = (np.array(c[k]) for k in ('rho', 'y', 'epaisseur'))
ok = e < 0.5
g = np.linspace(0, 1, 2001); n = np.interp(g, r[ok], y[ok])
n0 = float(n[0]); n_vol = n0 / 1.33
res = dict(n0=round(n0, 3), n_vol_nu133=round(n_vol, 3), n_vol_rho_circulaire=round(float(np.trapezoid(2 * g * n, g)), 3),
           n_ligne_profil=round(float(np.trapezoid(n, g)), 3))
A12 = os.path.join(ICI, '..', 'a12_marge_lh')
def martin_dt(n20, S):
    return 0.0488 * n20**0.717 * 12.2**0.803 * S**0.941 * (2 / 2.5)
res['cas'] = []
for f in sorted(os.listdir(A12)):
    if not (f.startswith('m_scie') and f.endswith('.json')): continue
    a = json.load(open(os.path.join(A12, f)))
    for nom, nv in (('nu133', n_vol), ('rho_circ', res['n_vol_rho_circulaire'])):
        P = martin_dt(nv, a['S_sep_m2'])
        res['cas'].append(dict(cas=f[:-5], n_vol=nom, P_net=round(a['P_sep_MW'], 2), P_LH_DT=round(P, 2),
                               ratio=round(a['P_sep_MW'] / P, 3), ratio_paroi_metal=round(a['P_sep_MW'] / (0.84 * P), 3)))
S = json.load(open(os.path.join(A12, 'm_scie_p11.json')))['S_sep_m2']
res['Creely2020_P_sep_28_96_ratio_nu133'] = round(28.96 / martin_dt(n_vol, S), 3)
json.dump(res, open(os.path.join(ICI, 'relecture.json'), 'w'), indent=1, ensure_ascii=False)
print(json.dumps(res, indent=1, ensure_ascii=False))
