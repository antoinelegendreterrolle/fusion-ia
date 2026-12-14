"""Trace comparaison.png à partir de fig6_courbes.json et torax200_courbes.json (A-10).
Usage : python -I tracer.py   (n'importe quel Python avec numpy et matplotlib)"""
import json, os
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
ICI = os.path.dirname(os.path.abspath(__file__))
fig6 = json.load(open(os.path.join(ICI, 'fig6_courbes.json')))
t2 = json.load(open(os.path.join(ICI, 'torax200_courbes.json')))
ls = {'plein': '-', 'tirets': '--', 'tiret-point': '-.'}
f, axs = plt.subplots(2, 4, figsize=(16, 7))
for ax, (p, courbes) in zip(axs.flat, t2.items()):
    for c in fig6[p]['courbes']:
        ax.plot(c['x'], c['y'], ls[c['style']], color='r' if c['code'] == 'RAPTOR' else 'b', lw=1, label=f"{c['code']} {c['style']}")
    for c in courbes:
        ax.plot(c['x'], c['y'], ls[c['style']], color='k', lw=1.5, alpha=0.5, label=f"TORAX 2.0.0 {c['style']}")
    ax.set_title(p); ax.legend(fontsize=6)
    ax.set_xlabel('temps [s]' if p in ('T_moy', 'ne_moy') else 'rho normalisé')
f.suptitle('A-10 · ITER L-mode, t = 10 s : RAPTOR (rouge) et TORAX 2024 (bleu) extraits de arXiv 2406.06718v4 fig. 6 ; TORAX 2.0.0 (noir)')
f.tight_layout(); f.savefig(os.path.join(ICI, 'comparaison.png'), dpi=90)
