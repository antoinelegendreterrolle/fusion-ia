"""A-11d — Contrôles de l'équilibre SPARC (FreeGS, double nul) avant de le donner à TORAX.

Lit `geo/SPARC_DN_PRD_freegs_20221013.geqdsk` sans conversion COCOS et affiche :
- en-tête (R, B, Ip), forme de la frontière (R0, a, κ, δ haut/bas), q du fichier à 0,95 ;
- la convention du flux (par radian ou par 2π) par la loi d'Ampère sur des surfaces fermées ;
- la cohérence entre la frontière écrite (xbdry, zbdry) et le flux de frontière psibdry :
  ψ normalisé sur la frontière écrite, et extension des surfaces 0,95-0,999 face à la boîte de la frontière
  (TORAX 2.0.0 ne cherche les surfaces que dans cette boîte + 1 cm, `eqdsk.py`).
Usage : python -I verif_eqdsk.py > verif_eqdsk.txt
"""
import os
import numpy as np
import eqdsk
from scipy.interpolate import RectBivariateSpline

ICI = os.path.dirname(os.path.abspath(__file__))
e = eqdsk.EQDSKInterface.from_file(os.path.join(ICI, 'geo', 'SPARC_DN_PRD_freegs_20221013.geqdsk'), no_cocos=True)
R = np.linspace(e.xgrid1, e.xgrid1 + e.xdim, e.nx); Z = np.linspace(e.zmid - e.zdim / 2, e.zmid + e.zdim / 2, e.nz)
sp = RectBivariateSpline(R, Z, np.asarray(e.psi))
print(f'grille {e.nx}x{e.nz}, R {R[0]:.3f}-{R[-1]:.3f} m, Z {Z[0]:.3f}-{Z[-1]:.3f} m')
print(f'xcentre {e.xcentre} m, bcentre {e.bcentre} T -> B0 à 1,85 m = {e.xcentre*e.bcentre/1.85:.4f} T ; '
      f'axe ({e.xmag:.4f}, {e.zmag:.2e}) ; cplasma {e.cplasma/1e6:.4f} MA ; psimag {e.psimag}, psibdry {e.psibdry}')
xb, zb = np.asarray(e.xbdry), np.asarray(e.zbdry)
R0 = (xb.max() + xb.min()) / 2; a = (xb.max() - xb.min()) / 2
print(f'frontière écrite ({len(xb)} points) : R0 {R0:.4f} m, a {a:.4f} m, κ {(zb.max()-zb.min())/2/a:.4f}, '
      f'δ haut {(R0-xb[np.argmax(zb)])/a:.4f}, δ bas {(R0-xb[np.argmin(zb)])/a:.4f}, '
      f'boîte R {xb.min():.4f}-{xb.max():.4f}, Z {zb.min():.4f}-{zb.max():.4f}')
x = np.linspace(0, 1, e.nx)
print(f'q du fichier : q0 {e.qpsi[0]:.4f}, q(0,95) {np.interp(0.95, x, e.qpsi):.4f}, q(1) {e.qpsi[-1]:.4f}')
pn_b = (sp.ev(xb, zb) - e.psimag) / (e.psibdry - e.psimag)
print(f'ψ normalisé sur la frontière écrite : min {pn_b.min():.5f}, max {pn_b.max():.5f}, médiane {np.median(pn_b):.5f}')


def contour(fn, rmax=1.2):
    pts = []
    for th in np.linspace(0, 2 * np.pi, 1441)[:-1]:
        rs = np.linspace(0, rmax, 6000); xx = e.xmag + rs * np.cos(th); zz = e.zmag + rs * np.sin(th)
        p = (sp.ev(xx, zz) - e.psimag) / (e.psibdry - e.psimag)
        i = int(np.argmax(p >= fn))
        if i == 0:
            return None
        r = rs[i - 1] + (fn - p[i - 1]) / (p[i] - p[i - 1]) * (rs[i] - rs[i - 1])
        pts.append((e.xmag + r * np.cos(th), e.zmag + r * np.sin(th)))
    return np.array(pts)


for fn in [0.5, 0.9, 0.95, 0.98, 0.99, 0.995, 0.999]:
    c = contour(fn)
    if c is None:
        print(f'ψN {fn}: rayon depuis l axe sans franchissement'); continue
    c2 = np.vstack([c, c[:1]])
    dl = np.hypot(np.diff(c2[:, 0]), np.diff(c2[:, 1])); xm = (c2[1:, 0] + c2[:-1, 0]) / 2; zm = (c2[1:, 1] + c2[:-1, 1]) / 2
    g = np.hypot(sp.ev(xm, zm, dx=1), sp.ev(xm, zm, dy=1))
    Ip = np.sum(g / xm * dl) / (4e-7 * np.pi)
    aa = (c[:, 0].max() - c[:, 0].min()) / 2; rr = (c[:, 0].max() + c[:, 0].min()) / 2
    print(f'ψN {fn}: Ip(ψ par radian) {Ip/1e6:.4f} MA, (ψ/2π) {Ip/2/np.pi/1e6:.4f} MA ; R {c[:,0].min():.4f}-{c[:,0].max():.4f}, '
          f'Z {c[:,1].min():.4f}-{c[:,1].max():.4f} ; κ {(c[:,1].max()-c[:,1].min())/2/aa:.4f}, '
          f'δ haut {(rr-c[np.argmax(c[:,1]),0])/aa:.4f}, δ bas {(rr-c[np.argmin(c[:,1]),0])/aa:.4f}')
