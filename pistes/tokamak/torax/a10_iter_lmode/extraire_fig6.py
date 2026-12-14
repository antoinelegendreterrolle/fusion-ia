"""Extrait les courbes vectorielles de la figure 6 de Citrin et al. (arXiv 2406.06718v2 ?).

Usage : python -I extraire_fig6.py chemin/vers/2406.06718.pdf fig6_courbes.json
Le PDF se télécharge sur https://arxiv.org/pdf/2406.06718 (non versionné ici).
Les courbes de la figure sont des chemins vectoriels (matplotlib) : on lit leurs
sommets, et on étalonne chaque axe par régression linéaire sur les étiquettes de
graduation (centre du texte = position du trait). Rouge = RAPTOR, bleu = TORAX (2024).
Dépendance : pymupdf (hors des environnements du projet ; venv jetable).
"""
import json, re, sys
import numpy as np
import pymupdf

pdf, sortie = sys.argv[1], sys.argv[2]
doc = pymupdf.open(pdf)
page = next(p for p in doc if 'FIG. 6.' in p.get_text())

# Panneaux : (nom, x0, x1, y0, y1) en points PDF, cadre approximatif des axes.
PANNEAUX = {
    'Ti': (80, 165, 68, 155), 'Te': (209, 294, 68, 155),
    'ne': (338, 423, 68, 155), 'psi': (467, 552, 68, 155),
    'q': (80, 165, 191, 279), 'puissances': (209, 294, 191, 279),
    'T_moy': (338, 423, 191, 279), 'ne_moy': (467, 552, 191, 279),
}
NUM = re.compile(r'^-?\d+(\.\d+)?$')
mots = [w for w in page.get_text('words') if NUM.match(w[4])]


def etalonner(x0, x1, y0, y1):
    # x : étiquettes juste sous le cadre ; y : étiquettes juste à gauche.
    ex = [((w[0] + w[2]) / 2, float(w[4])) for w in mots
          if x0 - 8 <= (w[0] + w[2]) / 2 <= x1 + 8 and y1 - 3 <= w[1] <= y1 + 10]
    ey = [((w[1] + w[3]) / 2, float(w[4])) for w in mots
          if x0 - 30 <= w[2] <= x0 + 2 and y0 - 6 <= (w[1] + w[3]) / 2 <= y1 + 4]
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
        if len(g['items']) < 20 or not (x0 - 2 <= r.x0 and r.x1 <= x1 + 2 and y0 - 2 <= r.y0 and r.y1 <= y1 + 2):
            continue
        pts = [g['items'][0][1]] + [it[-1] for it in g['items']]
        xs = [float(np.polyval(ax, p.x)) for p in pts]
        ys = [float(np.polyval(ay, p.y)) for p in pts]
        code = 'RAPTOR' if g['color'] == (1.0, 0.0, 0.0) else 'TORAX2024'
        style = {0: 'plein', 2: 'tirets', 4: 'tiret-point'}[len(g['dashes'].split('[')[1].split(']')[0].split())]
        courbes.append({'code': code, 'style': style, 'x': xs, 'y': ys})
    res[nom] = {'courbes': courbes, 'graduations_x': ex, 'graduations_y': ey,
                'residu_etalonnage_x': rx, 'residu_etalonnage_y': ry}
    print(f"{nom:11s} {len(courbes)} courbes, graduations x {len(ex)} y {len(ey)}, résidus {rx:.2g} {ry:.2g}")
json.dump(res, open(sortie, 'w'), indent=0)
