"""A-10c — Lance une variante de config_rampe.py avec TORAX 2.0.0 et compare <Te>, <Ti> aux
courbes RAPTOR et TORAX 2024 de la fig. 7 (fig7_courbes.json).

Usage (racine du dépôt) : .venv-torax/bin/python -I pistes/tokamak/torax/a10c_rampe_dynamique/comparer_c.py base [...]
Écrit resultats/<variante>.json (traces TORAX 2.0.0 et NRMSD).
« Average temperature » = moyenne arithmétique sur les 50 mailles, comme la fig. 6 (vérifiée
dans A-10 par la valeur initiale). NRMSD = éq. 41 : sqrt(mean((y - y_ref)^2)) / mean(y) x 100,
calculée (a) aux sommets de la courbe RAPTOR (grille de la figure) et (b) sur une grille
uniforme de 1 s, 0-300 s.
"""
import importlib.util, json, os, sys, time
import numpy as np

ICI = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location('cfg', os.path.join(ICI, 'config_rampe.py'))
cfg = importlib.util.module_from_spec(spec); spec.loader.exec_module(cfg)
import torax

fig7 = json.load(open(os.path.join(ICI, 'fig7_courbes.json')))
os.makedirs(os.path.join(ICI, 'resultats'), exist_ok=True)


def nrmsd(y, yref):
    return float(np.sqrt(np.mean((y - yref) ** 2)) / np.mean(y) * 100)


def courbe(panneau, code):
    c = next(c for c in fig7[panneau]['courbes'] if c['code'] == code)
    x, y = np.asarray(c['x']), np.asarray(c['y'])
    o = np.argsort(x, kind='stable')
    return x[o], y[o]


for nom in sys.argv[1:]:
    t0 = time.time()
    hist = torax.run_simulation(torax.ToraxConfig.from_dict(cfg.variante(nom)))
    dt = hist.simulation_output_to_xr()
    prof, scal = dt['profiles'].dataset, dt['scalars'].dataset
    t = np.asarray(scal['time'])
    duree = time.time() - t0

    def moy(n):
        da = prof[n]; dim = [d for d in da.dims if d.startswith('rho')][0]
        r = np.asarray(da[dim]); m = (r > 0) & (r < 1)
        return np.asarray(da)[:, m].mean(axis=1)

    res = {'variante': nom, 'version_torax': str(getattr(torax.version, 'TORAX_VERSION', torax.version)),
           't_final': float(t[-1]), 'n_pas': int(len(t) - 1), 'duree_s': round(duree, 1), 'ecarts': {}}
    tu = np.arange(0.0, 300.0 + 1e-9, 1.0)
    traces = {'Te': moy('T_e'), 'Ti': moy('T_i')}
    for k, y in traces.items():
        e = {}
        for code in ('RAPTOR', 'TORAX2024'):
            xr, yr = courbe(k, code)
            e[f'nrmsd_vs_{code}_sommets_pct'] = round(nrmsd(np.interp(xr, t, y), yr), 3)
            e[f'nrmsd_vs_{code}_1s_pct'] = round(nrmsd(np.interp(tu, t, y), np.interp(tu, xr, yr)), 3)
            e[f'ecart_max_vs_{code}_pct'] = round(float(np.max(np.abs(np.interp(tu, t, y) / np.interp(tu, xr, yr) - 1)) * 100), 2)
        xr, yr = courbe(k, 'RAPTOR'); xt, yt = courbe(k, 'TORAX2024')
        e['nrmsd_TORAX2024_vs_RAPTOR_1s_pct'] = round(nrmsd(np.interp(tu, xt, yt), np.interp(tu, xr, yr)), 3)
        e['valeurs'] = {str(int(s)): {'TORAX200': round(float(np.interp(s, t, y)), 4),
                                      'RAPTOR': round(float(np.interp(s, xr, yr)), 4),
                                      'TORAX2024': round(float(np.interp(s, xt, yt)), 4)}
                        for s in (0, 20, 50, 100, 105, 115, 150, 200, 250, 299)}
        res['ecarts'][k] = e
    # contrôle des entrées : Ip et puissance de chauffage effectivement appliqués
    xr, yr = courbe('Ip', 'RAPTOR')
    res['controle_Ip_ecart_max_MA'] = round(float(np.max(np.abs(np.asarray(scal['I_p']) * 1e-6 - np.interp(t, xr, yr)))), 4)
    if 'P_generic_heat_total' in scal:
        xr, yr = courbe('Pext', 'RAPTOR')
        res['controle_Pext_ecart_max_MW'] = round(float(np.max(np.abs(np.asarray(scal['P_generic_heat_total']) * 1e-6 - np.interp(t, xr, yr)))), 4)
    for s in ('q95', 'P_ohmic_e', 'P_fusion', 'I_bootstrap', 'n_e_line_avg', 'tau_E'):
        if s in scal:
            a = np.asarray(scal[s]); res.setdefault('scalaires', {})[s] = {str(int(x)): float(np.interp(x, t, a)) for x in (50, 100, 199, 299)}
    res['traces'] = {'t': t[::5].tolist(), 'Te': traces['Te'][::5].tolist(), 'Ti': traces['Ti'][::5].tolist()}
    json.dump(res, open(os.path.join(ICI, 'resultats', f'{nom}.json'), 'w'), indent=1, ensure_ascii=False)
    print(f"{nom:15s} {duree:6.1f} s  " + "  ".join(
        f"{k}: R {e['nrmsd_vs_RAPTOR_sommets_pct']:.2f}/{e['nrmsd_vs_RAPTOR_1s_pct']:.2f} % T24 {e['nrmsd_vs_TORAX2024_sommets_pct']:.2f}/{e['nrmsd_vs_TORAX2024_1s_pct']:.2f} % max {e['ecart_max_vs_RAPTOR_pct']:.1f} %"
        for k, e in res['ecarts'].items()) + f"  Ip±{res['controle_Ip_ecart_max_MA']} Pext±{res.get('controle_Pext_ecart_max_MW')}", flush=True)
