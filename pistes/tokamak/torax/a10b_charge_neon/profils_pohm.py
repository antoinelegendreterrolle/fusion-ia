"""A-10b — Profils de P_ohm à t = 10 s : RAPTOR et TORAX 2024 (fig. 6, courbes extraites par A-10),
TORAX 2.0.0 (σE², sortie p_ohmic_e) et formule de TORAX v0.x recalculée sur la sortie de TORAX 2.0.0
(j_toroidal_total · v_loop / (2π R0)). Lit resultats.json (comparer_b.py). Écrit profils_pohm.txt.
Usage : .venv-torax/bin/python -I pistes/tokamak/torax/a10b_charge_neon/profils_pohm.py"""
import json, os
import numpy as np
ICI = os.path.dirname(os.path.abspath(__file__))
f = json.load(open(os.path.join(ICI, '..', 'a10_iter_lmode', 'fig6_courbes.json')))
r = json.load(open(os.path.join(ICI, 'resultats.json')))
c = {cc['code']: cc for cc in f['puissances']['courbes'] if cc['style'] == 'tiret-point'}
d = r['base']['diag']; x = np.array(d['j_toroidal_total']['rho'])
v0x = np.array(d['j_toroidal_total']['val']) * np.array(d['v_loop']['val']) / (2 * np.pi * 6.2) * 1e-6
v2 = np.interp(x, np.array(d['p_ohmic_e']['rho']), np.array(d['p_ohmic_e']['val'])) * 1e-6
fbs = np.array(d['j_toroidal_bootstrap']['val']) / np.array(d['j_toroidal_total']['val'])
zi = d['Z_impurity_average']
L = ['P_ohm (MW/m3) à t = 10 s ; f_bs = j_bootstrap/j_total (TORAX 2.0.0, base)',
     f"{'rho':>5s} {'RAPTOR':>8s} {'T2024':>8s} {'v0x/2.0':>8s} {'2.0.0':>8s} {'f_bs':>6s}"]
for rho in (0.05, 0.2, 0.4, 0.6, 0.8, 0.9, 0.97):
    a, b = (float(np.interp(rho, cc['x'], cc['y'])) for cc in (c['RAPTOR'], c['TORAX2024']))
    L.append(f"{rho:5.2f} {a:8.5f} {b:8.5f} {np.interp(rho, x, v0x):8.5f} {np.interp(rho, x, v2):8.5f} {np.interp(rho, x, fbs):6.3f}")
L.append('Charge moyenne du néon (base) : ' + ', '.join(f"rho {zi['rho'][i]} : {zi['val'][i]:.2f}" for i in (0, 40, 45, 48, len(zi['val']) - 1)))
open(os.path.join(ICI, 'profils_pohm.txt'), 'w').write('\n'.join(L) + '\n'); print('\n'.join(L))
