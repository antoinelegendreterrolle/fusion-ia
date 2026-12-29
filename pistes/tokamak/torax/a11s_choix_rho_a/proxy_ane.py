"""A-11s — Indicateur sans TORAX du gradient de densité prescrit au dernier point cœur de QLKNN (x ≈ 0,912).

Proxy : R/L_n = -(R0/a) d ln n / dρ en un ρ ajusté, sur le profil prescrit par la passerelle (`passerelle.construire`
n'est pas appelé : on refait seulement le profil de densité avec `lissage.profil_lisse`, comme lui). Étalonné contre
les Ane QLKNN relevés par A-11r (`../a11r_seuil_decrochage/r_*.json`). Écrit `proxy_ane.txt`.
"""
import glob, json, math, os, sys
import numpy as np
ICI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(ICI, '..', 'a11_passerelle'))
import passerelle as P  # noqa: E402
import lissage as L  # noqa: E402  (chemin ajouté par passerelle)

X = None  # ρ du proxy, choisi par ajustement ci-dessous (QLKNN x ≈ 0,912 est en r/a, pas en ρ)
base0 = P.lire_in_dat(os.path.join(P.PISTE, 'references', 'large_tokamak_rr10_IN.DAT'))
lignes = []


def prof(pt, alphan, rho_a, X):
    a = pt['R0_m'] / pt['A']
    nGW = pt['Ip_MA'] / (math.pi * a**2) * 1e20
    rp = base0['radius_plasma_pedestal_density_norm']
    nped = base0.get('f_nd_plasma_pedestal_greenwald', 0.85) * nGW
    nsep = base0['f_nd_plasma_separatrix_greenwald'] * nGW
    rho = np.linspace(0, 1, 4001)
    if rho_a is None:
        n = P.profil_process(rho, pt['ne_m3'], alphan, (rp, nped, nsep), 2.0)
    else:
        n = L.profil_lisse(rho, pt['ne_m3'], alphan, (rp, nped, nsep), rho_a)
    g = -np.gradient(np.log(n), rho)
    return float(np.interp(X, rho, g) * pt['A'])


lignes.append('Étalonnage contre A-11r (Ane QLKNN au dernier point avant le piédestal, x ≈ 0,912) :')
lignes.append('fichier | αn | ρ_a | Ane QLKNN | proxy brut | résidu après ajustement')
cal = []
for f in sorted(glob.glob(os.path.join(ICI, '..', 'a11r_seuil_decrochage', 'r_*.json'))):
    r = json.load(open(f))
    pr = r['process']
    pt = P.lire_point(pr['campagne'], pr['nom'])
    ane = r['qlknn_final']['entrees']['Ane']
    xs = r['qlknn_final']['entrees'].get('x')
    k = len(xs) - 3  # dernier point avant le piédestal : x ≈ 0,912 (A-11r l'étiquetait 0,886 par erreur)
    cal.append((ane[k], pt, pr['alphan'], r['reglages']['rho_a'], os.path.basename(f), xs[k]))
best = None
for Xc in np.arange(0.85, 0.935, 0.0025):
    y = np.array([c[0] for c in cal]); v = np.array([prof(c[1], c[2], c[3], Xc) for c in cal])
    p = np.polyfit(v, y, 1); res = np.max(np.abs(np.polyval(p, v) - y))
    if best is None or res < best[0]:
        best = (res, Xc, p)
res, X, p = best
for ane, pt, an, ra, nom, xk in cal:
    v = prof(pt, an, ra, X)
    lignes.append(f'{nom} (x {xk:.3f}) | {an:.2f} | {ra:.4f} | {ane:.3f} | {v:.3f} | {np.polyval(p, v) - ane:+.3f}')
lignes.append(f'ρ du proxy retenu (résidu minimal) : {X:.4f}')
c = np.array([(a[0], prof(a[1], a[2], a[3], X)) for a in cal])
lignes.append(f'Ajustement Ane = {p[0]:.4f} × proxy + {p[1]:.4f} ; résidu max {np.max(np.abs(np.polyval(p, c[:, 1]) - c[:, 0])):.3f}')
lignes.append('')
grille = [0.50, 0.55, 0.575, 0.60, 0.625, 0.65, 0.6625, 0.675, 0.6875, 0.70, 0.75]
lignes.append('Ane prédit (ajustement) par αn et ρ_a, sur les optima PROCESS de chaque αn (062 : H 0,80 ; 087 : H 0,82, 0,85) ;')
lignes.append('αn 1,0 : m_c080 (062), m_c082, m_c085 (087), sans lissage (la passerelle ne lisse que si αn < 1).')
lignes.append('point | ' + ' | '.join(f'ρ_a {g}' for g in grille) + ' | sans lissage')
for an in (0.5, 0.6, 0.7, 0.8, 0.9, 1.0):
    for camp, h in (('062_piquage_coherence', '080'), ('087_piquage_coherence_h082_085', '082'), ('087_piquage_coherence_h082_085', '085')):
        nom = f'an{int(round(an * 10)):02d}_c{h}' if an < 1 else f'm_c{h}'
        pt = P.lire_point(camp, nom)
        vals = [np.polyval(p, prof(pt, an, g, X)) for g in grille] + [np.polyval(p, prof(pt, an, None, X))]
        lignes.append(f'{nom} | ' + ' | '.join(f'{v:.3f}' for v in vals))

lignes.append('')
lignes.append('Déformation du profil prescrit par le lissage (an05_c082, αn 0,5) : écart relatif max à la forme PROCESS sur [0, ρ_ped],')
lignes.append('et n(0)/⟨n⟩ (forme PROCESS : sans lissage)')
pt = P.lire_point('087_piquage_coherence_h082_085', 'an05_c082')
a = pt['R0_m'] / pt['A']; nGW = pt['Ip_MA'] / (math.pi * a**2) * 1e20
rp = base0['radius_plasma_pedestal_density_norm']; ped = (rp, base0.get('f_nd_plasma_pedestal_greenwald', 0.85) * nGW, base0['f_nd_plasma_separatrix_greenwald'] * nGW)
rho = np.linspace(0, 1, 4001)
n0 = P.profil_process(rho, pt['ne_m3'], 0.5, ped, 2.0)
lignes.append(f'sans lissage : n(0)/<n> {n0[0] / pt["ne_m3"]:.4f}')
for g in grille:
    n = L.profil_lisse(rho, pt['ne_m3'], 0.5, ped, g)
    m = rho <= rp
    lignes.append(f'ρ_a {g} : écart max {100 * np.max(np.abs(n[m] / n0[m] - 1)):.2f} % ; n(0)/<n> {n[0] / pt["ne_m3"]:.4f}')

lignes.append('')
lignes.append('Piquage effectif n(0)/<n> par αn (point an0X_c082 de 087 ; αn 1,0 : m_c082) : forme PROCESS / lissée ρ_a 0,75 / lissée ρ_a 0,575')
for an in (0.5, 0.6, 0.7, 0.8, 0.9, 1.0):
    nom = f'an{int(round(an * 10)):02d}_c082' if an < 1 else 'm_c082'
    pt = P.lire_point('087_piquage_coherence_h082_085', nom)
    a = pt['R0_m'] / pt['A']; nGW = pt['Ip_MA'] / (math.pi * a**2) * 1e20
    ped = (rp, base0.get('f_nd_plasma_pedestal_greenwald', 0.85) * nGW, base0['f_nd_plasma_separatrix_greenwald'] * nGW)
    v = [P.profil_process(rho, pt['ne_m3'], an, ped, 2.0)[0]] + [L.profil_lisse(rho, pt['ne_m3'], an, ped, g)[0] for g in (0.75, 0.575)]
    lignes.append(f'{nom} (αn {an:.1f}) : ' + ' / '.join(f'{x / pt["ne_m3"]:.4f}' for x in v))
open(os.path.join(ICI, 'proxy_ane.txt'), 'w').write('\n'.join(lignes) + '\n')
print('\n'.join(lignes))
