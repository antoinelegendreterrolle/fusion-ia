"""A-11v — Contre-expertise de A-11d : chiffres refaits par un code indépendant de `tableau.py` et `verif_eqdsk.py`.

1. Q moyen de `d1` et `d2` (et des recalculs de `lancer.sh`) depuis les séries brutes, par la méthode des
   trapèzes sur la fenêtre [t0, t_final] (`tableau.py`/`cas_n.py` utilisent une somme à gauche pondérée).
2. Convention du flux du fichier EQDSK par l'équation de Grad-Shafranov, sans recherche de contour :
   Δ*ψ (différences finies sur la grille du fichier) comparé à −μ0 R jφ = −μ0 R² p'(ψ) − FF'(ψ), où p' et FF'
   sont les colonnes du fichier. Rapport 1 si ψ est « par radian » (COCOS 1-8), 2π s'il est en Wb (COCOS 11-18).
   Puis Ip = ∫ jφ dA sur ψN < 1 (doit redonner 8,7 MA).
3. Position du piédestal : dans `volume_piedestal.py` (géométrie TORAX).

Usage (depuis ce dossier) : python -I chiffres.py > chiffres.txt   (numpy seul)
"""
import glob, json, os
import numpy as np

ICI = os.path.dirname(os.path.abspath(__file__))
HAUT = os.path.dirname(ICI)
MU0 = 4e-7 * np.pi


def q_trapezes(fichier, t0=None):
    d = json.load(open(fichier))
    s = d['serie']; t = np.array(s['t']); q = np.array(s['Q'])
    t0 = d['fenetre_debut_s'] if t0 is None else t0
    m = t >= t0
    tt, qq = t[m], q[m]
    return float(np.sum(0.5 * (qq[1:] + qq[:-1]) * np.diff(tt)) / (tt[-1] - tt[0])), float(d['Q_moy']), t0, float(tt[-1])


print('== 1. Q moyen par trapèzes (indépendant de cas_n.py / tableau.py)')
fichiers = sorted(glob.glob(os.path.join(HAUT, 'serie_d[12]_*.json'))) + sorted(glob.glob(os.path.join(ICI, 'serie_r*.json')))
res = {}
for f in fichiers:
    qt, qm, t0, tf = q_trapezes(f)
    nom = os.path.basename(f)[6:-5]
    res[nom] = qt
    print(f'{nom:28s} fenêtre {t0:5.1f}-{tf:5.1f} s : Q trapèzes {qt:.4f} ; Q_moy du fichier {qm:.6f} ; écart {100 * (qt / qm - 1):+.3f} %')
res.update({'d9_sparc_eped_lsf0998': q_trapezes(os.path.join(HAUT, 'serie_d9_sparc_eped_lsf0998.json'))[0]})
print(f"d9_sparc_eped_lsf0998 (pour le rapport à lsf 0,998) : Q trapèzes {res['d9_sparc_eped_lsf0998']:.4f}")
for a, b in [('d1_sparc_eped', 'd2_sparc_ttop12'), ('r1_sparc_eped_t30', 'r2_sparc_ttop12_t30'),
             ('d9_sparc_eped_lsf0998', 'r2_sparc_ttop12_lsf0998')]:
    if a in res and b in res:
        print(f'rapport Q(1/2)/Q(EPED) {b}/{a} : {res[b]:.4f} / {res[a]:.4f} = {res[b] / res[a]:.4f} (publié 3,063/9,047 = {3.063 / 9.047:.4f})')
for nom, pub in (('d1_sparc_eped', 9.047), ('r1_sparc_eped_t30', 9.047), ('d2_sparc_ttop12', 3.063),
                 ('r2_sparc_ttop12_t30', 3.063), ('r2_sparc_ttop12_lsf0998', 3.063)):
    if nom in res:
        print(f'{nom} : écart au publié ({pub}) {100 * (res[nom] / pub - 1):+.1f} %')


def lire_geqdsk(chemin):
    lignes = open(chemin).read().splitlines()
    nw, nh = map(int, lignes[0].split()[-2:])
    nombres = []
    i = 1
    def lire(n):
        nonlocal i
        out = []
        while len(out) < n:
            l = lignes[i]; i += 1
            out += [float(l[k:k + 16]) for k in range(0, len(l.rstrip()), 16)]
        return out
    rdim, zdim, rcentr, rleft, zmid = lire(5)
    rmaxis, zmaxis, simag, sibry, bcentr = lire(5)
    current, _, _, _, _ = lire(5)
    lire(5)
    fpol = np.array(lire(nw)); pres = np.array(lire(nw)); ffp = np.array(lire(nw)); pp = np.array(lire(nw))
    psi = np.array(lire(nw * nh)).reshape(nh, nw)
    R = rleft + np.linspace(0, rdim, nw); Z = zmid - zdim / 2 + np.linspace(0, zdim, nh)
    return dict(R=R, Z=Z, psi=psi, simag=simag, sibry=sibry, ffp=ffp, pp=pp, current=current, rmaxis=rmaxis, zmaxis=zmaxis)


print('\n== 2. Convention du flux par Grad-Shafranov (fichier geo/SPARC_DN_PRD_freegs_20221013.geqdsk)')
g = lire_geqdsk(os.path.join(HAUT, 'geo', 'SPARC_DN_PRD_freegs_20221013.geqdsk'))
R, Z, psi = g['R'], g['Z'], g['psi']
dR, dZ = R[1] - R[0], Z[1] - Z[0]
RR = np.broadcast_to(R[None, :], psi.shape)
# Δ*ψ = R ∂/∂R (1/R ∂ψ/∂R) + ∂²ψ/∂Z² = ∂²ψ/∂R² − (1/R) ∂ψ/∂R + ∂²ψ/∂Z²
d2R = (psi[1:-1, 2:] - 2 * psi[1:-1, 1:-1] + psi[1:-1, :-2]) / dR ** 2
d1R = (psi[1:-1, 2:] - psi[1:-1, :-2]) / (2 * dR)
d2Z = (psi[2:, 1:-1] - 2 * psi[1:-1, 1:-1] + psi[:-2, 1:-1]) / dZ ** 2
Rin = RR[1:-1, 1:-1]
gs = d2R - d1R / Rin + d2Z
psin = (psi - g['simag']) / (g['sibry'] - g['simag'])
pn = psin[1:-1, 1:-1]
x = np.linspace(0, 1, len(g['pp']))
# Masque : intérieur du plasma (ψN < 0,9, et près de l'axe en Z pour exclure les régions privées sous les points X).
dedans = (pn < 0.9) & (np.abs(np.broadcast_to(Z[1:-1, None], pn.shape) - g['zmaxis']) < 0.9)
pp_ = np.interp(pn[dedans], x, g['pp']); ffp_ = np.interp(pn[dedans], x, g['ffp'])
droite = -MU0 * Rin[dedans] ** 2 * pp_ - ffp_
fort = np.abs(droite) > 0.3 * np.max(np.abs(droite))
rapport = gs[dedans][fort] / droite[fort]
print(f'Δ*ψ / (−μ0 R² p\' − FF\') sur {fort.sum()} points (ψN < 0,9, |second membre| > 30 % du max) : '
      f'médiane {np.median(rapport):.4f}, 10-90 % {np.percentile(rapport, 10):.4f}-{np.percentile(rapport, 90):.4f}')
print('  (1 attendu si ψ est par radian, 2π = 6,2832 si ψ est en Wb)')
jphi = np.zeros_like(psi)
m = (psin < 1.0) & (np.abs(Z[:, None] - g['zmaxis']) < 1.2)
jphi[m] = RR[m] * np.interp(psin[m], x, g['pp']) + np.interp(psin[m], x, g['ffp']) / (MU0 * RR[m])
print(f'Ip = ∫ jφ dA (ψN < 1, |Z| < 1,2 m) : {jphi.sum() * dR * dZ / 1e6:.4f} MA ; courant du fichier {g["current"] / 1e6:.4f} MA')

print('\n== 3. Position du piédestal : voir volume_piedestal.py -> volume_piedestal.txt')

print('\n== 4. Convention de Q : Pfus / P_ICRF (11 MW) au lieu de Pfus / (P_ICRF + P_ohm)')
paires = [('d1_sparc_eped', 'd2_sparc_ttop12', HAUT), ('r1_sparc_eped_t30', 'r2_sparc_ttop12_t30', ICI)]
for a, b, rep in paires:
    pa = json.load(open(os.path.join(HAUT if a.startswith('d') else ICI, f'serie_{a}.json')))
    pb = json.load(open(os.path.join(rep, f'serie_{b}.json')))
    fa, fb = pa['Pfus_MW_moy'], pb['Pfus_MW_moy']
    print(f'{a} / {b} : Pfus {fa:.2f} / {fb:.2f} MW ; P_ohm {pa["Pohm_MW_moy"]:.2f} / {pb["Pohm_MW_moy"]:.2f} MW ; '
          f'Q(P_ICRF seul) {fa / 11:.3f} / {fb / 11:.3f} ; rapport {fb / fa:.4f}')
