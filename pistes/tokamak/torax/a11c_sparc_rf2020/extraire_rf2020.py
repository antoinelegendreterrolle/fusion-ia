"""A-11c — Lit en vecteurs les figures 3(b) et 6(a) de Rodriguez-Fernandez et al. 2020.

Source : P. Rodriguez-Fernandez et al., « Predictions of core plasma performance for the SPARC
tokamak », J. Plasma Phys. 86 (2020) 865860503, doi:10.1017/S0022377820001075, accès libre
(CC BY-NC-ND) ; PDF téléchargé depuis https://www.osti.gov/pages/servlets/purl/1705066
(non versionné : droits d'auteur).

Usage : python -I extraire_rf2020.py chemin/vers/1705066.pdf rf2020_courbes.json
Dépendance : pymupdf (venv jetable, hors des environnements du projet).

Les courbes sont des contours remplis (traits matplotlib convertis en surfaces) : pour chaque
abscisse on prend le milieu entre le bord haut et le bord bas du trait. Les étiquettes de
graduation sont des glyphes vectoriels (pas de texte) : l'étalonnage se fait sur les traits
de graduation, dont les valeurs sont lues sur la page (fig. 3b : rho 0 ; 0,2 ; … ; 1 ;
T 0 à 25 keV par 5 ; ne 0 à 10e20 par 2 ; fig. 6a : n_ped 2 à 8 ; P_ped 0 à 0,6 MPa).
"""
import json, sys
import numpy as np
import pymupdf

pdf, sortie = sys.argv[1], sys.argv[2]
doc = pymupdf.open(pdf)


def graduations(page, boite, sens):
    """Traits de graduation : petits segments noirs hors du cadre (x pour 'x', y pour 'y')."""
    x0, y0, x1, y1 = boite
    pos = set()
    for g in page.get_drawings():
        r = g['rect']
        if g.get('fill') not in ((0.0, 0.0, 0.0),) or len(g['items']) > 2:
            continue
        if sens == 'x' and r.width < 0.01 and 1.3 < r.height < 1.8 and x0 - 1 <= r.x0 <= x1 + 1 and abs(r.y0 - y1) < 0.5:
            pos.add(round(r.x0, 2))
        if sens == 'y' and r.height < 0.01 and 1.3 < r.width < 1.8 and abs(r.x1 - x0) < 0.5 and y0 - 1 <= r.y0 <= y1 + 1:
            pos.add(round(r.y0, 2))
    return sorted(pos)


def axe(pos, valeurs):
    c = np.polyfit(pos, valeurs, 1)
    return c, float(max(abs(np.polyval(c, p) - v) for p, v in zip(pos, valeurs)))


def ligne_mediane(g, ax, ay, nb=101):
    pts = []
    for it in g['items']:
        for p in it[1:]:
            if hasattr(p, 'x'):
                pts.append((p.x, p.y))
    pts = np.array(pts)
    xs = np.polyval(ax, pts[:, 0]); ys = np.polyval(ay, pts[:, 1])
    grille = np.linspace(0, 1, nb)
    out = []
    for x in grille:
        m = np.abs(xs - x) <= 0.006
        if m.sum() >= 2:
            out.append((float(x), float(0.5 * (ys[m].max() + ys[m].min())), float(ys[m].max() - ys[m].min())))
    return out


res = {'source': 'doi:10.1017/S0022377820001075 (OSTI 1705066)'}

# Figure 3(b) : page 9 du PDF (index 8). Cadre des axes : x 179,78 - 275,70 ; y 74,68 - 205,90.
p = doc[8]
cadre = (179.78, 74.68, 275.70, 205.90)
gx = graduations(p, cadre, 'x'); gy = graduations(p, cadre, 'y')
assert len(gx) == 6 and len(gy) == 6, (gx, gy)
ax, rx = axe(gx, [0, 0.2, 0.4, 0.6, 0.8, 1.0])
ayT, ry = axe(sorted(gy, reverse=True), [0, 5, 10, 15, 20, 25])
ayN, _ = axe(sorted(gy, reverse=True), [0, 2, 4, 6, 8, 10])
couleurs = {(1.0, 0.0, 0.0): 'Te', (0.0, 0.0, 1.0): 'Ti', (0.7490196228027344, 0.0, 0.7490196228027344): 'ne'}
fig3 = {'graduations_x_pt': gx, 'graduations_y_pt': gy, 'residu_x': rx, 'residu_y_keV': ry, 'courbes': []}
for g in p.get_drawings():
    r = g['rect']
    nom = couleurs.get(g.get('fill'))
    if nom and len(g['items']) > 100 and r.x0 >= cadre[0] - 1 and r.x1 <= cadre[2] + 1:
        c = ligne_mediane(g, ax, ayN if nom == 'ne' else ayT)
        fig3['courbes'].append({'nom': nom, 'unite': '1e20 m-3' if nom == 'ne' else 'keV',
                                'rho': [x for x, _, _ in c], 'y': [y for _, y, _ in c],
                                'epaisseur': [e for _, _, e in c]})
        print(f"fig3b {nom}: {len(c)} points, centre {c[0][1]:.3f}, rho 0,9 {np.interp(0.9, [x for x,_,_ in c], [y for _,y,_ in c]):.3f}")
res['fig3b'] = fig3

# Figure 6(a) : page 13 (index 12). Cadre : x 64,62 - 167,57 ; y 73,23 - 189,15.
p = doc[12]
cadre = (64.62, 73.23, 167.57, 189.15)
gx = graduations(p, cadre, 'x'); gy = graduations(p, cadre, 'y')
assert len(gx) == 4 and len(gy) == 7, (gx, gy)
ax, rx = axe(gx, [2, 4, 6, 8])
ay, ry = axe(sorted(gy, reverse=True), [0, 0.1, 0.2, 0.3, 0.4, 0.5, 0.6][:len(gy)])
fig6 = {'graduations_x_pt': gx, 'graduations_y_pt': gy, 'residu_x': rx, 'residu_y_MPa': ry, 'marqueurs': []}
noms = {(1.0, 0.0, 0.0): 'EPED nominal (croix rouge)',
        (0.12156862765550613, 0.46666666865348816, 0.7058671116828918): 'balayage EPED (carrés bleus)'}
for g in p.get_drawings():
    r = g['rect']
    nom = noms.get(g.get('fill'))
    if nom and r.width < 6 and r.height < 6 and r.x1 < cadre[2] and r.y0 > cadre[1] - 2 and r.y1 < cadre[3]:
        fig6['marqueurs'].append({'nom': nom, 'n_ped_1e20': float(np.polyval(ax, (r.x0 + r.x1) / 2)),
                                  'P_ped_MPa': float(np.polyval(ay, (r.y0 + r.y1) / 2))})
# dédoublonnage (contour et remplissage du même marqueur)
vus, uniq = set(), []
for m in fig6['marqueurs']:
    k = (m['nom'], round(m['n_ped_1e20'], 2), round(m['P_ped_MPa'], 3))
    if k not in vus:
        vus.add(k); uniq.append(m)
fig6['marqueurs'] = sorted(uniq, key=lambda m: (m['nom'], m['n_ped_1e20']))
for m in fig6['marqueurs']:
    print(f"fig6a {m['nom']}: n_ped {m['n_ped_1e20']:.3f}e20, P_ped {m['P_ped_MPa']:.4f} MPa")
res['fig6a'] = fig6

# Figure 6(c) : même page. x = T_ped / T_ped(EPED) : traits à 194,67 (0,5) … 284,59 (1,0) ;
# gauche H98 : 189,15 (0,5) … 73,23 (1,1) ; droite Q : 189,15 (0) … 83,76 (10).
# Croix (5 x 5 pt) = Q (axe de droite), losanges (4,7 x 7,7 pt) = H98 (axe de gauche).
ax, _ = axe([194.67, 212.65, 230.64, 248.62, 266.61, 284.59], [0.5, 0.6, 0.7, 0.8, 0.9, 1.0])
ayH, _ = axe([189.15, 169.83, 150.51, 131.19, 111.87, 92.55, 73.23], [0.5, 0.6, 0.7, 0.8, 0.9, 1.0, 1.1])
ayQ, _ = axe([189.15, 168.07, 146.99, 125.92, 104.84, 83.76], [0, 2, 4, 6, 8, 10])
fig6c = {}
for g in p.get_drawings():
    r = g['rect']; f = g.get('fill')
    if not (186 < r.x0 < 290 and 70 < r.y0 < 189 and f and f != (1.0, 1.0, 1.0) and max(f) > 0.15):
        continue
    if r.width > 6 or r.height > 8 or f == (0.0, 0.0, 1.0):
        continue
    x = round(float(np.polyval(ax, (r.x0 + r.x1) / 2)), 3)
    y = (r.y0 + r.y1) / 2
    e = fig6c.setdefault(x, {})
    if r.height > 6:
        e['H98'] = float(np.polyval(ayH, y))
    else:
        e['Q'] = float(np.polyval(ayQ, y))
res['fig6c'] = [{'T_ped_sur_EPED': k, **v} for k, v in sorted(fig6c.items()) if len(v) == 2]  # croix + losange
for e in res['fig6c']:
    print('fig6c', e)
json.dump(res, open(sortie, 'w'), indent=0)
