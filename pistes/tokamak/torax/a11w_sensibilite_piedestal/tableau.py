"""A-11w — tableau des résultats (lit les `serie_*.json` de ce dossier et ceux de A-11d) → tableau.txt, figure.

Publié : Q de la fig. 6(c) de Rodriguez-Fernandez et al. 2020 (doi:10.1017/S0022377820001075), relue dans
`../a11e_piedestal/README.md` (encadré « Relecture ») : 9,047 (EPED), 5,093 (2/3), 3,063 (1/2). Trois
points seulement : entre eux, la « courbe publiée » est une interpolation log-log (marquée « interp. »).
Usage : python -I tableau.py   → tableau.txt et q_ped.svg
"""
import glob, json, math, os

ICI = os.path.dirname(os.path.abspath(__file__))
D_DIR = os.path.join(ICI, '..', 'a11d_geometrie_sparc')
PUB = {1.0: 9.047, 2 / 3: 5.093, 0.5: 3.063}


def lire(chemin):
    d = json.load(open(chemin))
    return d


def q_pub(f):
    xs = sorted(PUB)
    for a, b in zip(xs, xs[1:]):
        if a - 1e-9 <= f <= b + 1e-9:
            la, lb = math.log(a), math.log(b)
            w = (math.log(f) - la) / (lb - la)
            return math.exp((1 - w) * math.log(PUB[a]) + w * math.log(PUB[b]))
    return None


W = {os.path.basename(p)[6:-5]: lire(p) for p in sorted(glob.glob(os.path.join(ICI, 'serie_w*.json')))}
D = {os.path.basename(p)[6:-5]: lire(p) for p in sorted(glob.glob(os.path.join(D_DIR, 'serie_d*.json')))}
L = []
out = L.append

out('Contrôle : w0_controle_f050 (cas_w.py, frac 0,5) contre d2_sparc_ttop12 (cas_d.py, scie_ttop12) :')
q0, q2 = W['w0_controle_f050']['Q_moy'], D['d2_sparc_ttop12']['Q_moy']
out(f'  {q0!r} contre {q2!r} -> {"identique au bit près" if q0 == q2 else "DIFFÉRENT"}')
out('')

# (1) balayage
bal = [(1.0, D['d1_sparc_eped']), (0.9, W['w1_f090']), (5 / 6, W['w2_f0833']), (2 / 3, W['w3_f0667']),
       (0.6, W['w4_f060']), (0.5, D['d2_sparc_ttop12'])]
out('(1) Balayage T_ped/T_ped,EPED (géométrie SPARC, s_critical 0,05, lsf 0,99, fenêtre 8-14 s)')
out(f'{"calcul":22s} {"T_ped/EPED":>10s} {"Q TORAX":>8s} {"Q publié":>14s} {"écart":>8s} '
    f'{"Q/Q(1) TORAX":>12s} {"Q/Q(1) publié":>13s} {"pente locale TORAX":>18s} {"pente publiée":>13s}')
q1 = bal[0][1]['Q_moy']
prec = None
for f, d in bal:
    q = d['Q_moy']; qp = q_pub(f)
    etiquette = f'{qp:.3f}' + ('' if any(abs(f - k) < 1e-9 for k in PUB) else ' interp.')
    pente = pente_p = ''
    if prec is not None:
        fp, qq = prec
        pente = f'{math.log(qq / q) / math.log(fp / f):.2f}'
        pente_p = f'{math.log(q_pub(fp) / qp) / math.log(fp / f):.2f}'
    out(f'{d["nom"]:22s} {f:10.4f} {q:8.3f} {etiquette:>14s} {100 * (q / qp - 1):+7.1f}% '
        f'{q / q1:12.3f} {qp / PUB[1.0]:13.3f} {pente:>18s} {pente_p:>13s}')
    prec = (f, q)
out('  pente locale = dln Q / dln T_ped entre ce point et le précédent ; publiée : entre points interpolés,')
out('  donc constante par morceaux (1,42 de 1 à 2/3 et 1,77 de 2/3 à 1/2).')
out('')

# (2) sensibilités à 2/3
base = W['w3_f0667']['Q_moy']
out(f'(2) Sensibilité locale à T_ped = 2/3 (référence w3_f0667 : Q {base:.4f} ; publié 5,093)')
for nom, txt in [('w5_f0667_s01', 's_critical 0,05 -> 0,1'), ('w6_f0667_lsf0998', 'lsf 0,99 -> 0,998'),
                 ('w7_f0667_sans_scie', 'sans dents de scie'), ('w8_f0667_ne090', 'densité de bord ×0,9 (rampe ρ 0,5-0,94)'),
                 ('w9_f0667_zeff02', 'Zeff +0,2 (n_O/n_e +0,00357)')]:
    q = W[nom]['Q_moy']
    out(f'  {nom:22s} {txt:42s} Q {q:7.4f}  {100 * (q / base - 1):+6.1f}%  (écart au publié {100 * (q / PUB[2 / 3] - 1):+6.1f}%)')
out('')

# (3) rapport Q(1/2)/Q(EPED) par réglage, et sensibilités ∂lnQ/∂ln p
out('(3) Rapport Q(1/2)/Q(EPED) par réglage (publié 3,063 / 9,047 = %.3f)' % (PUB[0.5] / PUB[1.0]))
paires = [('référence', D['d1_sparc_eped'], D['d2_sparc_ttop12']),
          ('lsf 0,995', D['d4_sparc_eped_lsf0995'], D['d7_sparc_ttop12_lsf0995']),
          ('s_critical 0,1', D['d5_sparc_eped_s01'], D['d8_sparc_ttop12_s01']),
          ('sans dents de scie', W['w10_f100_sans_scie'], W['w11_f050_sans_scie'])]
for txt, a, b in paires:
    out(f'  {txt:20s} Q(EPED) {a["Q_moy"]:7.3f} ({a["nom"]})  Q(1/2) {b["Q_moy"]:6.3f} ({b["nom"]})  rapport {b["Q_moy"] / a["Q_moy"]:.3f}')
out('  lsf 0,998 : Q(1/2) 1,478 calculé par la relecture A-11v (`a11d_geometrie_sparc/relecture/lancer.sh`,')
out('  r2_sparc_ttop12_lsf0998, fenêtre 8-14 s, branche de la PR #9), avec d9 : rapport %.3f' % (1.478 / D['d9_sparc_eped_lsf0998']['Q_moy']))
out('')
out('    Sensibilité ∂ln Q / ∂ln p (différence finie, p = paramètre du réglage) :')
ref1, ref2, ref3 = D['d1_sparc_eped']['Q_moy'], D['d2_sparc_ttop12']['Q_moy'], base
for txt, p0, p1, a, b, c in [
        ('lsf 0,99 -> 0,995', 0.99, 0.995, D['d4_sparc_eped_lsf0995'], D['d7_sparc_ttop12_lsf0995'], None),
        ('lsf 0,99 -> 0,998', 0.99, 0.998, D['d9_sparc_eped_lsf0998'], None, W['w6_f0667_lsf0998']),
        ('s_critical 0,05 -> 0,1', 0.05, 0.1, D['d5_sparc_eped_s01'], D['d8_sparc_ttop12_s01'], W['w5_f0667_s01'])]:
    lp = math.log(p1 / p0)
    s = [f'{math.log(x["Q_moy"] / r) / lp:8.2f}' if x is not None else '       —' for x, r in ((a, ref1), (c, ref3), (b, ref2))]
    out(f'    {txt:24s} EPED {s[0]}   2/3 {s[1]}   1/2 {s[2]}')
out('')
q_ss1, q_ss2 = W['w10_f100_sans_scie']['Q_moy'], W['w11_f050_sans_scie']['Q_moy']
out('Effet des dents de scie (Q sans / Q avec) : EPED %.3f, 2/3 %.3f, 1/2 %.3f'
    % (q_ss1 / ref1, W['w7_f0667_sans_scie']['Q_moy'] / base, q_ss2 / ref2))
open(os.path.join(ICI, 'tableau.txt'), 'w').write('\n'.join(L) + '\n')
print('\n'.join(L))

# Figure en SVG écrit à la main (pas de matplotlib dans .venv-torax).
X0, X1, Y0, Y1 = 70, 560, 360, 30   # pixels : f 0,45 -> 1,05 ; Q 0 -> 13
def px(f, q):
    return X0 + (f - 0.45) / 0.6 * (X1 - X0), Y0 - q / 13 * (Y0 - Y1)
def ligne(points, couleur, tirets='', forme='circle'):
    pts = ' '.join('%.1f,%.1f' % px(f, q) for f, q in points)
    t = [f'<polyline points="{pts}" fill="none" stroke="{couleur}" stroke-width="2" stroke-dasharray="{tirets}"/>']
    for f, q in points:
        x, y = px(f, q)
        t.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="4" fill="{couleur}"/>' if forme == 'circle' else
                 f'<rect x="{x - 4:.1f}" y="{y - 4:.1f}" width="8" height="8" fill="{couleur}"/>')
    return t
g = ['<svg xmlns="http://www.w3.org/2000/svg" width="600" height="420" font-family="sans-serif" font-size="12">',
     '<rect width="600" height="420" fill="white"/>',
     f'<line x1="{X0}" y1="{Y0}" x2="{X1}" y2="{Y0}" stroke="black"/><line x1="{X0}" y1="{Y0}" x2="{X0}" y2="{Y1}" stroke="black"/>']
for f in (0.5, 0.6, 2 / 3, 0.8333, 0.9, 1.0):
    x, _ = px(f, 0)
    g.append(f'<line x1="{x:.1f}" y1="{Y0}" x2="{x:.1f}" y2="{Y0 + 5}" stroke="black"/><text x="{x:.1f}" y="{Y0 + 18}" text-anchor="middle">{f:.2f}</text>')
for q in range(0, 13, 2):
    _, y = px(0.45, q)
    g.append(f'<line x1="{X0 - 5}" y1="{y:.1f}" x2="{X1}" y2="{y:.1f}" stroke="#ddd"/><text x="{X0 - 8}" y="{y + 4:.1f}" text-anchor="end">{q}</text>')
g.append(f'<text x="{(X0 + X1) / 2}" y="{Y0 + 38}" text-anchor="middle">T_ped / T_ped,EPED</text>')
g.append(f'<text x="18" y="{(Y0 + Y1) / 2}" text-anchor="middle" transform="rotate(-90 18 {(Y0 + Y1) / 2})">Q moyen (fenêtre 8-14 s)</text>')
g += ligne([(f, d['Q_moy']) for f, d in bal], '#1f5fa8')
g += ligne([(k, PUB[k]) for k in sorted(PUB)], '#c0392b', '6,4', 'rect')
g += ligne([(1.0, q_ss1), (2 / 3, W['w7_f0667_sans_scie']['Q_moy']), (0.5, q_ss2)], '#7f8c8d', '2,4')
for i, (txt, c) in enumerate([('TORAX + QLKNN, géométrie SPARC (A-11w, avec dents de scie)', '#1f5fa8'),
                              ('TRANSP + TGLF, fig. 6(c) de Rodriguez-Fernandez 2020 (3 points)', '#c0392b'),
                              ('TORAX sans dents de scie (diagnostic)', '#7f8c8d')]):
    g.append(f'<rect x="{X0 + 10}" y="{Y1 + 4 + 16 * i}" width="12" height="4" fill="{c}"/><text x="{X0 + 28}" y="{Y1 + 10 + 16 * i}">{txt}</text>')
g.append(f'<text x="300" y="16" text-anchor="middle" font-weight="bold">SPARC : Q en fonction du haut de piédestal (provisoire)</text>')
g.append('</svg>')
open(os.path.join(ICI, 'q_ped.svg'), 'w').write('\n'.join(g) + '\n')
print('figure : q_ped.svg')
