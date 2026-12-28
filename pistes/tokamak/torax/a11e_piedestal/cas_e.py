"""A-11e — Refait les variantes `scie`, `scie_ttop23`, `scie_ttop12` de A-11c (configuration
identique, `construire()` de `../a11c_sparc_rf2020/cas_rf2020.py`) en gardant cette fois les
profils Te, Ti : moyenne sur la seconde moitié du calcul, dernier pas, et pas où Te(0) est
maximal dans la seconde moitié (proxy du « sommet de cycle » des figures de l'article).

Usage : python -I cas_e.py --variante scie|scie_ttop23|scie_ttop12 [--sans_scie]
Sortie : profils_<variante>.json
"""
import argparse, json, os, sys
import numpy as np

ICI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(ICI, '..', 'a11c_sparc_rf2020'))
import cas_rf2020 as C  # noqa: E402

ap = argparse.ArgumentParser()
ap.add_argument('--variante', required=True, choices=['scie', 'scie_ttop23', 'scie_ttop12'])
ap.add_argument('--sans_scie', action='store_true', help='retire le modèle de dents de scie (diagnostic)')
args = ap.parse_args()
pt, cfg, entrees = C.construire(args.variante, 8.0)
nom = args.variante + ('_sans_scie' if args.sans_scie else '')
if args.sans_scie:
    cfg.pop('mhd')
dt, duree, erreur = C.P.lancer(cfg, diffusion_physique=False)  # comportement avant A-11q
res = C.P.bilan(dt, pt)
p = dt['profiles'].dataset
s = dt['scalars'].dataset
t = np.asarray(p['time']); i50 = int(np.searchsorted(t, 0.5 * t[-1]))
out = {'variante': nom, 'erreur_torax': erreur, 'duree_s': duree, 'entrees': entrees,
       'Pfus_MW_moy2': res['Pfus_MW_moy2'], 'Pohm_MW_moy2': res['Pohm_MW_moy2'], 'Paux_MW': res['Paux_MW'],
       'H98_moy2': res['H98_moy2'], 'tauE_s_moy2': res['tauE_s_moy2'], 'W_J_moy2': res['W_J_moy2'],
       'Te_vol_keV_moy2': res['Te_vol_keV_moy2'],
       'Ti_vol_keV_moy2': float(np.mean(np.asarray(s['T_i_volume_avg'])[int(np.searchsorted(np.asarray(s['time']), 0.5 * float(np.asarray(s['time'])[-1]))):])),
       'profils': {}}
for var in ('T_e', 'T_i'):
    a = p[var]
    rc = [c for c in a.coords if c.startswith('rho')][0]
    r = np.asarray(a.coords[rc]); v = np.asarray(a)
    ipic = i50 + int(np.argmax(v[i50:, 0]))
    out['profils'][var] = {'rho': r.tolist(), 'moyenne2': v[i50:].mean(axis=0).tolist(),
                           'dernier': v[-1].tolist(), 'pic': v[ipic].tolist(), 't_pic_s': float(t[ipic])}
json.dump(out, open(os.path.join(ICI, f'profils_{nom}.json'), 'w'), indent=1, ensure_ascii=False)
print(json.dumps({k: out[k] for k in out if k not in ('profils', 'entrees')}, indent=1))
