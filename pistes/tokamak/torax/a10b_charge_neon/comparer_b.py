"""A-10b — Le cas A-10 (ITER L-mode, Citrin et al. arXiv 2406.06718v4, fig. 6, tableau II)
relancé avec TORAX 2.0.0 en deux variantes :
  - « base »   : configuration de A-10 inchangée (charge moyenne du néon calculée par TORAX 2.0.0,
                 dépendante de Te) — doit redonner comparaison.json de A-10 au bit près ;
  - « z10 »    : même configuration, charge du néon fixée à 10 (`Z_override` = 10, comme
                 « Zimp 10 » du tableau II pour TORAX v0.x).
Hypothèse testée : les écarts de TORAX 2.0.0 à TORAX 2024 sur P_ohm (NRMSD 9,1 %) et sur ni au
bord (0,4294 contre 0,4459e20) viennent de la charge du néon.
Usage (depuis la racine) : .venv-torax/bin/python -I pistes/tokamak/torax/a10b_charge_neon/comparer_b.py
Écrit resultats.json et affiche un tableau.
"""
import copy, importlib.util, json, os
import numpy as np

ICI = os.path.dirname(os.path.abspath(__file__))
A10 = os.path.join(ICI, '..', 'a10_iter_lmode')
spec = importlib.util.spec_from_file_location('cfg', os.path.join(A10, 'config_iter_lmode.py'))
cfg_mod = importlib.util.module_from_spec(spec); spec.loader.exec_module(cfg_mod)
import torax

fig6 = json.load(open(os.path.join(A10, 'fig6_courbes.json')))
ref_a10 = json.load(open(os.path.join(A10, 'comparaison.json')))


def nrmsd(y, yref):
    return float(np.sqrt(np.mean((y - yref) ** 2)) / np.mean(y) * 100)


def lancer(cfg):
    hist = torax.run_simulation(torax.ToraxConfig.from_dict(cfg))
    dt = hist.simulation_output_to_xr()
    prof, scal = dt['profiles'].dataset, dt['scalars'].dataset
    t = np.asarray(scal['time'])

    def profil(nom, f=1.0):
        da = prof[nom].isel(time=-1)
        dim = [d for d in da.dims if d.startswith('rho')][0]
        return np.asarray(da[dim]), np.asarray(da) * f

    def moy(nom):
        da = prof[nom]; dim = [d for d in da.dims if d.startswith('rho')][0]
        r = np.asarray(da[dim]); m = (r > 0) & (r < 1)
        return np.asarray(da)[:, m].mean(axis=1)

    fin = {'Ti': [profil('T_i')], 'Te': [profil('T_e')],
           'ne': [profil('n_e', 1e-20), profil('n_i', 1e-20)], 'psi': [profil('psi')], 'q': [profil('q')],
           'puissances': [profil('p_alpha_i', 1e-6), profil('p_alpha_e', 1e-6), profil('p_ohmic_e', 1e-6)],
           'T_moy': [(t, moy('T_e')), (t, moy('T_i'))], 'ne_moy': [(t, np.asarray(scal['n_e_line_avg']) * 1e-20)]}
    out = {'ecarts': {}, 'diag': {}}
    for k in ('P_fusion', 'P_ohmic_e', 'Q_fusion', 'v_loop_lcfs', 'W_thermal_total'):
        out['diag'][k] = float(np.asarray(scal[k])[-1])
    for nom in ('Z_impurity_average', 'Z_eff', 'v_loop', 'j_toroidal_total', 'j_toroidal_ohmic', 'j_toroidal_bootstrap', 'n_impurity', 'n_i', 'T_e', 'p_ohmic_e', 'j_ohmic', 'sigma_parallel'):
        if nom in prof:
            x, y = profil(nom)
            out['diag'][nom] = {'rho': [round(float(v), 4) for v in x], 'val': [float(v) for v in y]}
    styles = {'Ti': ['plein'], 'Te': ['plein'], 'ne': ['plein', 'tirets'], 'psi': ['plein'], 'q': ['plein'],
              'puissances': ['plein', 'tirets', 'tiret-point'], 'T_moy': ['plein', 'tirets'], 'ne_moy': ['plein']}
    noms = {('ne', 'tirets'): 'ni', ('puissances', 'plein'): 'Pfus_i', ('puissances', 'tirets'): 'Pfus_e',
            ('puissances', 'tiret-point'): 'Pohm', ('T_moy', 'plein'): 'Te_moy_mailles',
            ('T_moy', 'tirets'): 'Ti_moy_mailles', ('ne_moy', 'plein'): 'ne_moy_ligne'}
    # Formule ohmique de TORAX v0.x (torax 0.3.2, sources/ohmic_heat_source.py, l. 67) :
    # pohm = jtot * psidot / (2 pi Rmaj), courant total (bootstrap compris), Rmaj scalaire.
    # TORAX 2.0.0 (sources/ohmic_heat_source.py) : P_ohm = sigma <E.B>^2 / <B^2> (courant ohmique seul).
    x_j, jt = profil('j_toroidal_total'); x_v, vl = profil('v_loop')
    assert np.allclose(x_j, x_v)
    R0 = cfg['geometry']['R_major']
    fin['puissances'].append((x_j, jt * vl / (2 * np.pi * R0) * 1e-6))
    styles_v0 = 'Pohm_formule_v0x'
    for p, sts in styles.items():
        for (x, y), st in zip(fin[p], sts):
            nom = noms.get((p, st), p); e = {}
            for code in ('RAPTOR', 'TORAX2024'):
                c = next(c for c in fig6[p]['courbes'] if c['code'] == code and c['style'] == st)
                xr, yr = np.asarray(c['x']), np.asarray(c['y'])
                m = (xr >= x.min()) & (xr <= x.max())
                e[f'nrmsd_vs_{code}_pct'] = round(nrmsd(np.interp(xr[m], x, y), yr[m]), 3)
                e[f'{code}_dernier'] = round(float(yr[-1]), 4)
            e['TORAX200_dernier'] = round(float(y[-1]), 4)
            out['ecarts'][nom] = e
    x, y = fin['puissances'][3]; e = {}
    for code in ('RAPTOR', 'TORAX2024'):
        c = next(c for c in fig6['puissances']['courbes'] if c['code'] == code and c['style'] == 'tiret-point')
        xr, yr = np.asarray(c['x']), np.asarray(c['y']); m = (xr >= x.min()) & (xr <= x.max())
        e[f'nrmsd_vs_{code}_pct'] = round(nrmsd(np.interp(xr[m], x, y), yr[m]), 3)
        e[f'{code}_dernier'] = round(float(yr[-1]), 4)
    e['TORAX200_dernier'] = round(float(y[-1]), 4)
    out['ecarts'][styles_v0] = e
    vol = None
    return out


variantes = {}
base = copy.deepcopy(cfg_mod.CONFIG)
variantes['base'] = base
z10 = copy.deepcopy(cfg_mod.CONFIG); z10['plasma_composition']['impurity']['Z_override'] = 10.0
variantes['z10'] = z10
res = {'source': 'Citrin et al., arXiv 2406.06718v4, fig. 6 / tableau II ; courbes de ../a10_iter_lmode/fig6_courbes.json',
       'version_torax': str(getattr(torax.version, 'TORAX_VERSION', torax.version))}
for nom, cfg in variantes.items():
    res[nom] = lancer(cfg)
# contrôle : la base doit redonner A-10
res['controle_base_vs_A10'] = {k: [res['base']['ecarts'][k]['nrmsd_vs_TORAX2024_pct'], e['nrmsd_vs_TORAX2024_pct']]
                               for k, e in ref_a10['ecarts'].items()}
json.dump(res, open(os.path.join(ICI, 'resultats.json'), 'w'), indent=1, ensure_ascii=False)
print(f"{'grandeur':14s} {'base/R':>8s} {'base/T24':>9s} {'z10/R':>8s} {'z10/T24':>8s}  bord R / T24 / base / z10")
for k in res['base']['ecarts']:
    if k not in res['z10']['ecarts']: continue
    b, z = res['base']['ecarts'][k], res['z10']['ecarts'][k]
    print(f"{k:14s} {b['nrmsd_vs_RAPTOR_pct']:8.3f} {b['nrmsd_vs_TORAX2024_pct']:9.3f} {z['nrmsd_vs_RAPTOR_pct']:8.3f} "
          f"{z['nrmsd_vs_TORAX2024_pct']:8.3f}  {b['RAPTOR_dernier']} / {b['TORAX2024_dernier']} / {b['TORAX200_dernier']} / {z['TORAX200_dernier']}")
for nom in variantes:
    d = res[nom]['diag']
    zi = d.get('Z_impurity_average', {}).get('val')
    print(nom, {k: round(d[k], 4) for k in ('P_fusion', 'P_ohmic_e', 'Q_fusion', 'v_loop_lcfs')},
          'Z_imp centre/bord', None if zi is None else (round(zi[0], 3), round(zi[-1], 3)))
print('controle base vs A-10 (nrmsd vs T24, nouveau / A-10) :', res['controle_base_vs_A10'])
