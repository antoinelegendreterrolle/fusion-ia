"""A-10c — Extrait les courbes vectorielles de la figure 7 de Citrin et al. (arXiv 2406.06718v4, p. 13).

Usage : python -I extraire_fig7.py chemin/vers/2406.06718v4.pdf fig7_courbes.json
Même méthode que ../a10_iter_lmode/extraire_fig6.py : sommets des chemins matplotlib, axes
étalonnés par régression linéaire sur les étiquettes de graduation. Rouge = RAPTOR,
bleu = TORAX (2024). Panneaux : <Te>, <Ti> (haut), Ip, Pext (bas : entrées des deux codes).
Dépendance : pymupdf (venv jetable ; le PDF n'est pas versionné).
"""
import json, re, sys
import numpy as np
import pymupdf

pdf, sortie = sys.argv[1], sys.argv[2]
doc = pymupdf.open(pdf)
page = next(p for p in doc if 'FIG. 7.' in p.get_text())
PANNEAUX = {'Te': (79, 174, 60, 135), 'Ti': (204, 299, 60, 135),
            'Ip': (79, 174, 160, 234), 'Pext': (204, 299, 160, 234)}
NUM = re.compile(r'^-?\d+(\.\d+)?$')
mots = [w for w in page.get_text('words') if NUM.match(w[4])]


def etalonner(x0, x1, y0, y1):
    ex = [((w[0] + w[2]) / 2, float(w[4])) for w in mots
          if x0 - 8 <= (w[0] + w[2]) / 2 <= x1 + 8 and y1 - 3 <= w[1] <= y1 + 8]
    ey = [((w[1] + w[3]) / 2, float(w[4])) for w in mots
          if x0 - 16 <= w[2] <= x0 + 1 and y0 - 6 <= (w[1] + w[3]) / 2 <= y1 + 2]
    ax = np.polyfit([p for p, _ in ex], [v for _, v in ex], 1)
    ay = np.polyfit([p for p, _ in ey], [v for _, v in ey], 1)
    rx = max(abs(np.polyval(ax, p) - v) for p, v in ex)
    ry = max(abs(np.polyval(ay, p) - v) for p, v in ey)
    return ax, ay, ex, ey, rx, ry


res = {}
for nom, (x0, x1, y0, y1) in PANNEAUX.items():
    ax, ay, ex, ey, rx, ry = etalonner(x0, x1, y0, y1)
    courbes = []
    for g in page.get_drawings():
        r = g['rect']
        if g['color'] not in ((1.0, 0.0, 0.0), (0.0, 0.0, 1.0)) or r.x1 - r.x0 < 50:
            continue   # légendes (traits courts) exclues
        if not (x0 - 2 <= r.x0 and r.x1 <= x1 + 2 and y0 - 2 <= r.y0 and r.y1 <= y1 + 2):
            continue
        pts = [g['items'][0][1]] + [it[-1] for it in g['items']]
        courbes.append({'code': 'RAPTOR' if g['color'] == (1.0, 0.0, 0.0) else 'TORAX2024',
                        'x': [float(np.polyval(ax, p.x)) for p in pts],
                        'y': [float(np.polyval(ay, p.y)) for p in pts]})
    res[nom] = {'courbes': courbes, 'graduations_x': ex, 'graduations_y': ey,
                'residu_etalonnage_x': rx, 'residu_etalonnage_y': ry}
    print(f"{nom:5s} {len(courbes)} courbes ({[len(c['x']) for c in courbes]} points), "
          f"graduations x {len(ex)} y {len(ey)}, résidus {rx:.2g} {ry:.2g}")
json.dump(res, open(sortie, 'w'), indent=0)
