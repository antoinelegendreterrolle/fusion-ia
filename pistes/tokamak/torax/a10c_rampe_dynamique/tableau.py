"""A-10c — Résume resultats/*.json et le contrôle de la numérisation de la fig. 7 -> tableau.txt.
Usage : python3 -I tableau.py (numpy seul)."""
import json, os
import numpy as np
ICI = os.path.dirname(os.path.abspath(__file__))
f7 = json.load(open(os.path.join(ICI, 'fig7_courbes.json')))
L = ['Citrin et al., arXiv 2406.06718v4, fig. 7 (p. 13) ; NRMSD = éq. 41, en %.',
     'Contrôle de la numérisation (TORAX 2024 contre RAPTOR, recalculé sur les courbes extraites) :']


def c(p, code):
    k = next(k for k in f7[p]['courbes'] if k['code'] == code)
    x, y = np.asarray(k['x']), np.asarray(k['y']); o = np.argsort(x, kind='stable'); return x[o], y[o]


for p, pub in (('Te', 4.01), ('Ti', 3.56)):
    (xr, yr), (xt, yt) = c(p, 'RAPTOR'), c(p, 'TORAX2024')
    a = np.sqrt(np.mean((yt - np.interp(xt, xr, yr)) ** 2)) / yt.mean() * 100
    tu = np.arange(0, 301.0); b = np.interp(tu, xt, yt); r = np.interp(tu, xr, yr)
    L.append(f'  {p} : {a:.3f} % (sommets TORAX 2024), {np.sqrt(np.mean((b - r) ** 2)) / b.mean() * 100:.3f} % (grille 1 s) ; '
             f'publié dans le titre du panneau : {pub} %')
for p in ('Ip', 'Pext'):
    (xr, yr), (xt, yt) = c(p, 'RAPTOR'), c(p, 'TORAX2024')
    L.append(f'  entrée {p} : sommets RAPTOR {[(round(float(x), 1), round(float(y), 2)) for x, y in zip(xr, yr)]}')
L.append('')
L.append(f"{'variante':15s} {'pas':>5s} {'durée':>6s} | {'Te/RAPTOR':>10s} {'Te/T2024':>9s} {'Te max/R':>8s} | {'Ti/RAPTOR':>10s} {'Ti/T2024':>9s} {'Ti max/R':>8s}")
for nom in ('base', 'sans_fusion', 'T0_plat', 'dt05', 'psi_parametres'):
    f = os.path.join(ICI, 'resultats', f'{nom}.json')
    if not os.path.exists(f):
        continue
    r = json.load(open(f)); e = r['ecarts']
    L.append(f"{nom:15s} {r['n_pas']:5d} {r['duree_s']:5.1f}s | " + ' | '.join(
        f"{e[k]['nrmsd_vs_RAPTOR_sommets_pct']:10.3f} {e[k]['nrmsd_vs_TORAX2024_sommets_pct']:9.3f} {e[k]['ecart_max_vs_RAPTOR_pct']:7.1f}%" for k in ('Te', 'Ti')))
r = json.load(open(os.path.join(ICI, 'resultats', 'base.json')))
t = np.asarray(r['traces']['t'])
L += ['', 'Variante base : NRMSD sur grille 1 s (RAPTOR / TORAX 2024) ; écart relatif max à RAPTOR et instant :']
for k in ('Te', 'Ti'):
    xr, yr = c(k, 'RAPTOR'); y = np.asarray(r['traces'][k]); m = t > 0
    rel = np.abs(y[m] / np.interp(t[m], xr, yr) - 1) * 100
    rel_tard = np.where(t[m] >= 20, rel, 0)
    L.append(f"  {k} : {r['ecarts'][k]['nrmsd_vs_RAPTOR_1s_pct']} / {r['ecarts'][k]['nrmsd_vs_TORAX2024_1s_pct']} % ; "
             f"max {rel.max():.1f} % à t = {t[m][rel.argmax()]:.0f} s ; max après 20 s {rel_tard.max():.1f} % à t = {t[m][rel_tard.argmax()]:.0f} s")
    L.append('  ' + ' ; '.join(f"t {s} : T2.0 {v['TORAX200']} R {v['RAPTOR']} T24 {v['TORAX2024']}" for s, v in r['ecarts'][k]['valeurs'].items()))
L.append(f"  contrôle des entrées : |Ip - fig. 7| max {r['controle_Ip_ecart_max_MA']} MA ; |Pext - fig. 7| max {r['controle_Pext_ecart_max_MW']} MW")
L.append('  grandeurs TORAX 2.0.0 (non publiées, non comparées) : ' + json.dumps({k: {t_: round(v, 3 if k in ('q95', 'tau_E') else -3) for t_, v in d.items()} for k, d in r['scalaires'].items()}))
open(os.path.join(ICI, 'tableau.txt'), 'w').write('\n'.join(L) + '\n')
print('\n'.join(L))
