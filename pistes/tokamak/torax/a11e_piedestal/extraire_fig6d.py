"""A-11e — Lit en vecteurs la figure 6(d) de Rodriguez-Fernandez et al. 2020 (profils Te, Ti
pour T_ped EPED, 2/3 EPED et 1/2 EPED, TRANSP + TGLF).

Source : P. Rodriguez-Fernandez et al., J. Plasma Phys. 86 (2020) 865860503,
doi:10.1017/S0022377820001075, accès libre (CC BY-NC-ND) ; PDF téléchargé depuis
https://www.osti.gov/pages/servlets/purl/1705066 (non versionné : droits d'auteur).
Figure 6 : page 13 de l'article (index 12 du PDF).

Usage : python -I extraire_fig6d.py chemin/vers/1705066.pdf fig6d_courbes.json
Dépendance : pymupdf (venv jetable, hors des environnements du projet).

Même méthode que `../a11c_sparc_rf2020/extraire_rf2020.py` : les courbes sont des contours
remplis ; pour chaque abscisse, milieu entre bord haut et bord bas du trait. Étalonnage sur
les traits de graduation (rho_N 0 à 1 par 0,2 ; T 0 à 25 keV par 5, valeurs lues sur la page).
Dans chaque couleur, deux courbes : la plus haute au centre est Te (tirets), l'autre Ti (trait
plein) : légende de la figure et lecture de la page rendue (Te > Ti sur l'axe dans les 3 cas).
"""
import json, sys
import numpy as np
import pymupdf

pdf, sortie = sys.argv[1], sys.argv[2]
p = pymupdf.open(pdf)[12]
cadre = (324.07, 73.06, 427.35, 189.32)


def graduations(sens):
    x0, y0, x1, y1 = cadre
    pos = set()
    for g in p.get_drawings():
        r = g['rect']
        if g.get('fill') != (0.0, 0.0, 0.0) or len(g['items']) > 2:
            continue
        if sens == 'x' and r.width < 0.4 and 1.3 < r.height < 1.8 and x0 - 1 <= r.x0 <= x1 + 1 and abs(r.y0 - y1) < 1.0:
            pos.add(round(0.5 * (r.x0 + r.x1), 1))
        if sens == 'y' and r.height < 0.4 and 1.3 < r.width < 1.8 and abs(r.x1 - x0) < 1.0 and y0 - 1 <= r.y0 <= y1 + 1:
            pos.add(round(0.5 * (r.y0 + r.y1), 1))
    return sorted(pos)


gx, gy = graduations('x'), graduations('y')
assert len(gx) == 6 and len(gy) == 6, (gx, gy)
ax = np.polyfit(gx, [0, 0.2, 0.4, 0.6, 0.8, 1.0], 1)
ay = np.polyfit(sorted(gy, reverse=True), [0, 5, 10, 15, 20, 25], 1)
rx = float(max(abs(np.polyval(ax, g) - v) for g, v in zip(gx, [0, .2, .4, .6, .8, 1])))
ry = float(max(abs(np.polyval(ay, g) - v) for g, v in zip(sorted(gy, reverse=True), [0, 5, 10, 15, 20, 25])))


def ligne_mediane(g, nb=101):
    pts = np.array([(q.x, q.y) for it in g['items'] for q in it[1:] if hasattr(q, 'x')])
    xs = np.polyval(ax, pts[:, 0]); ys = np.polyval(ay, pts[:, 1])
    out = []
    for x in np.linspace(0, 1, nb):
        m = np.abs(xs - x) <= 0.006
        if m.sum() >= 2:
            out.append((float(x), float(0.5 * (ys[m].max() + ys[m].min())), float(ys[m].max() - ys[m].min())))
    return out


couleurs = {(1.0, 0.0, 0.0): 'EPED', (0.0, 0.7490196228027344, 0.7490196228027344): '2/3 EPED',
            (1.0, 0.5490196347236633, 0.0): '1/2 EPED'}
fraction = {'EPED': 1.0, '2/3 EPED': 2 / 3, '1/2 EPED': 0.5}
par_cas = {}
for g in p.get_drawings():
    r = g['rect']
    nom = couleurs.get(g.get('fill'))
    if nom and len(g['items']) > 100 and r.x0 >= cadre[0] - 1 and r.x1 <= cadre[2] + 1:
        par_cas.setdefault(nom, []).append(ligne_mediane(g))
res = {'source': 'doi:10.1017/S0022377820001075 (OSTI 1705066), fig. 6(d), p. 13',
       'graduations_x_pt': gx, 'graduations_y_pt': gy, 'residu_x': rx, 'residu_y_keV': ry, 'cas': []}
for nom, cs in par_cas.items():
    assert len(cs) == 2, (nom, len(cs))
    cs.sort(key=lambda c: -c[0][1])  # la plus haute sur l'axe = Te
    for espece, c in zip(('Te', 'Ti'), cs):
        res['cas'].append({'cas': nom, 'T_ped_sur_EPED': fraction[nom], 'espece': espece,
                           'rho': [a for a, _, _ in c], 'T_keV': [b for _, b, _ in c],
                           'epaisseur': [e for _, _, e in c]})
json.dump(res, open(sortie, 'w'), indent=1)
for c in res['cas']:
    rho, T = np.array(c['rho']), np.array(c['T_keV'])
    print(c['cas'], c['espece'], 'T(0) %.2f  T(0.5) %.2f  T(0.94) %.2f  T(0.95) %.2f  n=%d' % (
        T[0], np.interp(0.5, rho, T), np.interp(0.94, rho, T), np.interp(0.95, rho, T), len(rho)))
print('residus', rx, ry)
