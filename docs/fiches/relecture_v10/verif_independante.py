"""Relecture V-10 : vérification indépendante de l'équilibre ι = 2 de Landreman
(arXiv:2609.26742v3, éq. 2.1-2.4, p. 3), sans sympy ni le script de l'auteur.

1) Équilibre : dérivées par différences finies centrées d'ordre élevé (mpmath.diff, 40 chiffres)
   sur B recopié à nouveau depuis le PDF ; résidus div B, |(∇×B)×B − ∇p|, B·∇ψ en 50 points.
2) Transformée rotationnelle : tracé de lignes de champ (RK4 numpy), comptage des tours poloïdaux
   autour de l'axe magnétique par tour toroïdal ; la fiche affirme ι = 2 uniforme.
Usage : python -I docs/fiches/relecture_v10/verif_independante.py
"""
import math, random
import mpmath as mp
import numpy as np
np.seterr(invalid="ignore")

mp.mp.dps = 40

def champ(x, y, z, e, m=mp):
    a, b = m.sqrt(1 + e), m.sqrt(1 - e)
    s = x**2 / a**2 + y**2 / b**2
    F = m.sqrt(1 - (1 - s) ** 2 - 4 * z**2)
    return [(2*z*x - (a/b)*F*y) / s, (2*z*y + (b/a)*F*x) / s, 1 - s]

def psi(x, y, z, e):
    B = champ(x, y, z, e)
    return (x**2 + y**2 + 4*z**2 + sum(c**2 for c in B) - 2 + e**2) / 4

def grad(f, P):
    out = []
    for i in range(3):
        def g(t, i=i):
            Q = list(P); Q[i] = t
            return f(*Q)
        out.append(mp.diff(g, P[i]))
    return out

random.seed(1)
pire = {"div B": 0, "force": 0, "B.grad psi": 0}
n = 0
while n < 50:
    e = mp.mpf(random.choice(["0.3", "0.6"]))
    R, ph, Z = random.uniform(0.4, 1.2), random.uniform(0, 2*math.pi), random.uniform(-0.4, 0.4)
    P = [mp.mpf(R*math.cos(ph)), mp.mpf(R*math.sin(ph)), mp.mpf(Z)]
    a, b = mp.sqrt(1+e), mp.sqrt(1-e)
    s = P[0]**2/a**2 + P[1]**2/b**2
    if 1 - (1-s)**2 - 4*P[2]**2 < mp.mpf("0.05"):
        continue
    n += 1
    J = [grad(lambda x, y, z, k=k: champ(x, y, z, e)[k], P) for k in range(3)]  # J[k][i] = dB_k/dx_i
    B = champ(*P, e)
    div = J[0][0] + J[1][1] + J[2][2]
    rot = [J[2][1] - J[1][2], J[0][2] - J[2][0], J[1][0] - J[0][1]]
    cr = [rot[1]*B[2] - rot[2]*B[1], rot[2]*B[0] - rot[0]*B[2], rot[0]*B[1] - rot[1]*B[0]]
    gp = grad(lambda x, y, z: psi(x, y, z, e), P)  # p = pa - 2 psi => grad p = -2 grad psi
    f = mp.sqrt(sum((cr[i] + 2*gp[i])**2 for i in range(3)))
    bg = sum(B[i]*gp[i] for i in range(3))
    for k, v in (("div B", abs(div)), ("force", f), ("B.grad psi", abs(bg))):
        pire[k] = max(pire[k], v)
print(f"1) Équilibre, {n} points (eps 0,3 / 0,6), différences finies mpmath 40 chiffres :")
for k, v in pire.items():
    print(f"   max |{k}| = {mp.nstr(v, 3)}")

# 2) ι par tracé de lignes de champ, autour de l'axe magnétique réel (minimum de ψ dans chaque section)
def psi_np(r, z, phi, e):
    a, b = math.sqrt(1+e), math.sqrt(1-e)
    x, y = a*r*np.cos(phi), b*r*np.sin(phi); s_ = r*r
    G = 1 - (1-s_)**2 - 4*z*z
    F = np.sqrt(np.where(G > 0, G, np.nan))
    B = champ(x, y, z, e, m=np)
    return (x*x + y*y + 4*z*z + B[0]**2 + B[1]**2 + B[2]**2 - 2 + e*e) / 4

def axe(e, nphi=128):
    """r = sqrt(s) et z de l'axe (minimum de ψ) pour nphi angles toroïdaux, par grilles raffinées."""
    tab = []
    for phi in np.linspace(0, 2*math.pi, nphi, endpoint=False):
        r0, z0, w = 1.0, 0.0, 0.5
        for _ in range(8):
            R_, Z_ = np.meshgrid(np.linspace(r0-w, r0+w, 81), np.linspace(z0-w, z0+w, 81))
            P_ = psi_np(R_, Z_, phi, e)
            k = np.nanargmin(P_); r0, z0 = R_.flat[k], Z_.flat[k]; w /= 8
        tab.append((r0, z0, float(np.nanmin(P_))))
    return np.array(tab)

def trace(P0, e, A, ntours=4, h=2e-3):
    a, b = math.sqrt(1+e), math.sqrt(1-e)
    nphi = len(A)
    def angles(P):
        phi = math.atan2(P[1]/b, P[0]/a) % (2*math.pi)   # angle toroïdal « elliptique »
        u = phi / (2*math.pi) * nphi; j = int(u) % nphi; t = u - int(u)
        ra = (1-t)*A[j, 0] + t*A[(j+1) % nphi, 0]; za = (1-t)*A[j, 1] + t*A[(j+1) % nphi, 1]
        rho = math.hypot(P[0]/a, P[1]/b)
        return phi, math.atan2(P[2] - za, rho - ra)       # angle poloïdal autour de l'axe réel
    def f(Q):
        v = np.array(champ(Q[0], Q[1], Q[2], e, m=np)); return v / np.linalg.norm(v)
    P = np.array(P0, float); phi_tot = theta_tot = 0.0
    phi0, th0 = angles(P)
    while abs(phi_tot) < 2*math.pi*ntours:
        k1 = f(P); k2 = f(P + h/2*k1); k3 = f(P + h/2*k2); k4 = f(P + h*k3)
        P = P + h/6*(k1 + 2*k2 + 2*k3 + k4)
        phi1, th1 = angles(P)
        phi_tot += (phi1 - phi0 + math.pi) % (2*math.pi) - math.pi
        theta_tot += (th1 - th0 + math.pi) % (2*math.pi) - math.pi
        phi0, th0 = phi1, th1
    return theta_tot / phi_tot

print("2) Axe magnétique (minimum de ψ) et transformée rotationnelle par tracé de lignes de champ (4 tours) :")
for e in (0.3, 0.6):
    A = axe(e)
    a = math.sqrt(1+e)
    Bax = [math.sqrt(sum(c**2 for c in champ(math.sqrt(1+e)*r*math.cos(p_), math.sqrt(1-e)*r*math.sin(p_), z, e, m=np)))
           for (r, z, _), p_ in zip(A, np.linspace(0, 2*math.pi, len(A), endpoint=False))]
    print(f"   eps {e} : sur l'axe, max |ψ| = {np.abs(A[:, 2]).max():.1e}, |B| entre {min(Bax):.3f} et {max(Bax):.3f} ; "
          f"sqrt(s) de l'axe {A[:, 0].min():.3f}-{A[:, 0].max():.3f}, z {A[:, 1].min():+.3f} à {A[:, 1].max():+.3f}")
    for d in (0.03, 0.1, 0.2):
        r0 = A[0, 0] + d
        print(f"     départ sqrt(s) = axe + {d} (phi = 0, z = 0) : iota = {trace([a*r0, 0.0, A[0, 1]], e, A):+.4f}")
