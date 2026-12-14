"""A-10 — Fait tourner le cas ITER L-mode (config_iter_lmode.py) avec TORAX 2.0.0 et le
compare aux courbes RAPTOR et TORAX-2024 extraites de la figure 6 de Citrin et al.
(arXiv 2406.06718v4) par extraire_fig6.py (fig6_courbes.json).

Usage (depuis la racine du dépôt) :
  .venv-torax/bin/python -I pistes/tokamak/torax/a10_iter_lmode/comparer.py
Écrit, dans le dossier du script : comparaison.json (écarts) et torax200_courbes.json
(courbes TORAX 2.0.0, tracées par tracer.py).
Écart = NRMSD de l'article (éq. 41) : sqrt(mean((y - y_ref)^2)) / mean(y) * 100 %, sur
la grille des courbes extraites (52 points en rho pour RAPTOR, 50 pour TORAX-2024).
"""
import importlib.util, json, os, sys
import numpy as np

ICI = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location('cfg', os.path.join(ICI, 'config_iter_lmode.py'))
cfg_mod = importlib.util.module_from_spec(spec); spec.loader.exec_module(cfg_mod)
import torax

hist = torax.run_simulation(torax.ToraxConfig.from_dict(cfg_mod.CONFIG))
dt = hist.simulation_output_to_xr()
prof, scal = dt['profiles'].dataset, dt['scalars'].dataset
t = np.asarray(dt['scalars'].dataset['time'])
assert abs(t[-1] - 10.0) < 1e-9, t[-1]
fin = {}


def profil(nom, facteur=1.0):
    da = prof[nom].isel(time=-1)
    dim = [d for d in da.dims if d.startswith('rho')][0]
    return np.asarray(da[dim]), np.asarray(da) * facteur


fin['Ti'] = [profil('T_i')]
fin['Te'] = [profil('T_e')]
fin['ne'] = [profil('n_e', 1e-20), profil('n_i', 1e-20)]          # plein, tirets
fin['psi'] = [profil('psi')]
fin['q'] = [profil('q')]
fin['puissances'] = [profil('p_alpha_i', 1e-6), profil('p_alpha_e', 1e-6), profil('p_ohmic_e', 1e-6)]
# « Average temperature » de la figure 6 : moyenne arithmétique sur les 50 mailles (le profil
# initial linéaire 8 -> 0,2 keV donne bien 4,10 keV à t = 0 pour les deux codes), pas la
# moyenne volumique (2,98 keV à t = 0).
def moy_mailles(nom):
    da = prof[nom]
    dim = [d for d in da.dims if d.startswith('rho')][0]
    r = np.asarray(da[dim]); m = (r > 0) & (r < 1)
    return np.asarray(da)[:, m].mean(axis=1)


fin['T_moy'] = [(t, moy_mailles('T_e')), (t, moy_mailles('T_i'))]
fin['ne_moy'] = [(t, np.asarray(scal['n_e_line_avg']) * 1e-20)]
STYLES = {'Ti': ['plein'], 'Te': ['plein'], 'ne': ['plein', 'tirets'], 'psi': ['plein'],
          'q': ['plein'], 'puissances': ['plein', 'tirets', 'tiret-point'],
          'T_moy': ['plein', 'tirets'], 'ne_moy': ['plein']}
NOMS = {('ne', 'tirets'): 'ni', ('puissances', 'plein'): 'Pfus_i', ('puissances', 'tirets'): 'Pfus_e',
        ('puissances', 'tiret-point'): 'Pohm', ('T_moy', 'plein'): 'Te_moy_mailles', ('T_moy', 'tirets'): 'Ti_moy_mailles',
        ('ne_moy', 'plein'): 'ne_moy_ligne'}


def nrmsd(y, yref):
    return float(np.sqrt(np.mean((y - yref) ** 2)) / np.mean(y) * 100)


fig6 = json.load(open(os.path.join(ICI, 'fig6_courbes.json')))
res = {'version_torax': torax.version.TORAX_VERSION if hasattr(torax.version, 'TORAX_VERSION') else str(torax.version),
       'source_reference': 'Citrin et al., arXiv 2406.06718v4, fig. 6 (courbes vectorielles extraites)',
       'ecarts': {}, 'scalaires_t10': {}}
for panneau, styles in STYLES.items():
    for (x, y), style in zip(fin[panneau], styles):
        nom = NOMS.get((panneau, style), panneau)
        e = {}
        for code in ('RAPTOR', 'TORAX2024'):
            c = next(c for c in fig6[panneau]['courbes'] if c['code'] == code and c['style'] == style)
            xr, yr = np.asarray(c['x']), np.asarray(c['y'])
            m = (xr >= x.min()) & (xr <= x.max())
            yi = np.interp(xr[m], x, y)
            e[f'nrmsd_vs_{code}_pct'] = round(nrmsd(yi, yr[m]), 3)
            # valeur au centre (profils) ou au temps final (traces)
            e[f'{code}_premier'] = round(float(yr[0]), 4); e[f'{code}_dernier'] = round(float(yr[-1]), 4)
        e['TORAX200_premier'] = round(float(y[0]), 4); e['TORAX200_dernier'] = round(float(y[-1]), 4)
        # contrôle de la numérisation : écart TORAX-2024 / RAPTOR recalculé sur la figure
        ct = next(c for c in fig6[panneau]['courbes'] if c['code'] == 'TORAX2024' and c['style'] == style)
        cr = next(c for c in fig6[panneau]['courbes'] if c['code'] == 'RAPTOR' and c['style'] == style)
        e['nrmsd_TORAX2024_vs_RAPTOR_pct'] = round(nrmsd(np.asarray(ct['y']), np.interp(ct['x'], cr['x'], cr['y'])), 3)
        res['ecarts'][nom] = e
for k in ('P_fusion', 'P_ohmic_e', 'P_alpha_total', 'I_bootstrap', 'q95', 'tau_E', 'W_thermal_total',
          'T_e_volume_avg', 'T_i_volume_avg', 'n_e_line_avg', 'v_loop_lcfs', 'Q_fusion'):
    res['scalaires_t10'][k] = float(np.asarray(scal[k])[-1])
json.dump(res, open(os.path.join(ICI, 'comparaison.json'), 'w'), indent=1, ensure_ascii=False)
for k, e in res['ecarts'].items():
    print(f"{k:13s} vs RAPTOR {e['nrmsd_vs_RAPTOR_pct']:7.3f} %  vs TORAX-2024 {e['nrmsd_vs_TORAX2024_pct']:7.3f} %  "
          f"(2024 vs RAPTOR, figure : {e['nrmsd_TORAX2024_vs_RAPTOR_pct']:.3f} %)  "
          f"bords R {e['RAPTOR_premier']}/{e['RAPTOR_dernier']} T24 {e['TORAX2024_premier']}/{e['TORAX2024_dernier']} T2 {e['TORAX200_premier']}/{e['TORAX200_dernier']}")
print(json.dumps(res['scalaires_t10'], indent=0))

courbes = {p: [{'style': st, 'x': np.asarray(x).tolist(), 'y': np.asarray(y).tolist()}
                for (x, y), st in zip(fin[p], STYLES[p])] for p in STYLES}
json.dump(courbes, open(os.path.join(ICI, 'torax200_courbes.json'), 'w'))
print('figure : python -I tracer.py (venv avec matplotlib)')
