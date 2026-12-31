"""V-10 : vérification de la famille iota = 2 de Landreman (arXiv:2609.26742v3, éq. 2.1-2.4, p. 3).

B = ((2zx - (a/b) F y)/s, (2zy + (b/a) F x)/s, 1 - s), s = x²/a² + y²/b²,
F = sqrt(1 - (1-s)² - 4z²), a = sqrt(1+eps), b = sqrt(1-eps),
psi = (x² + y² + 4z² + B² - 2 + eps²)/4, p = p_a - 2 psi.
On vérifie div B = 0, (rot B) x B - grad p = 0 et B . grad psi = 0 :
1) en 200 points tirés dans le domaine (mpmath, 30 chiffres) ;
2) symboliquement : F traité comme un symbole (dF/dv = d(F²)/dv / 2F), numérateurs réduits
   modulo F² = 1 - (1-s)² - 4z² et b² = 2 - a² (eps = a² - 1) : le reste doit être 0.
Usage : python -I docs/fiches/verif_landreman_iota2.py  (sympy requis)
"""
import random
import mpmath as mp
import sympy as sp

x, y, z, A, Bb, Fs = sp.symbols("x y z a b F", positive=True)
X = (x, y, z)
eps = A**2 - 1
s = x**2 / A**2 + y**2 / Bb**2
G = 1 - (1 - s) ** 2 - 4 * z**2  # F² = G


def d(e, v):
    """Dérivée en tenant compte de F = sqrt(G)."""
    return sp.diff(e, v) + sp.diff(e, Fs) * sp.diff(G, v) / (2 * Fs)


B = [(2 * z * x - (A / Bb) * Fs * y) / s, (2 * z * y + (Bb / A) * Fs * x) / s, 1 - s]
B2 = sum(c**2 for c in B)
psi = (x**2 + y**2 + 4 * z**2 + B2 - 2 + eps**2) / 4
p = -2 * psi
div = sum(d(B[i], X[i]) for i in range(3))
rot = [d(B[2], y) - d(B[1], z), d(B[0], z) - d(B[2], x), d(B[1], x) - d(B[0], y)]
cross = [rot[1] * B[2] - rot[2] * B[1], rot[2] * B[0] - rot[0] * B[2], rot[0] * B[1] - rot[1] * B[0]]
force = [cross[i] - d(p, X[i]) for i in range(3)]
bgpsi = sum(B[i] * d(psi, X[i]) for i in range(3))
exprs = {"div B": div, "B.grad psi": bgpsi, "force_x": force[0], "force_y": force[1], "force_z": force[2]}

# 1) numérique
mp.mp.dps = 30
fns = {k: sp.lambdify((x, y, z, A, Bb, Fs), e, "mpmath") for k, e in exprs.items()}
random.seed(0)
pire, n = {k: 0 for k in exprs}, 0
while n < 200:
    e_ = random.choice([0.25, 0.5, 0.7])
    R, phi, Z = random.uniform(0.3, 1.3), random.uniform(0, 6.283), mp.mpf(random.uniform(-0.45, 0.45))
    xx, yy = R * mp.cos(phi), R * mp.sin(phi)
    aa, bb = mp.sqrt(1 + e_), mp.sqrt(1 - e_)
    ss = xx**2 / aa**2 + yy**2 / bb**2
    gg = 1 - (1 - ss) ** 2 - 4 * Z**2
    if gg <= 1e-3:
        continue
    n += 1
    for k, f in fns.items():
        pire[k] = max(pire[k], abs(f(xx, yy, Z, aa, bb, mp.sqrt(gg))))
print(f"Numérique : {n} points du domaine (eps 0,25 / 0,5 / 0,7), 30 chiffres")
for k, v in pire.items():
    print(f"  max |{k}| = {mp.nstr(v, 3)}")

# 2) symbolique
print("Symbolique (reste du numérateur modulo F² = G et b² = 2 - a²) :")
for k, e in exprs.items():
    num = sp.numer(sp.together(e))
    num = sp.expand(num)
    r = sp.rem(sp.Poly(num, Fs), sp.Poly(Fs**2 - sp.numer(sp.together(G)) / sp.denom(sp.together(G)), Fs))
    r = sp.numer(sp.together(r.as_expr()))
    r = sp.rem(sp.Poly(sp.expand(r), Bb), sp.Poly(Bb**2 - (2 - A**2), Bb)).as_expr()
    print(f"  {k} : reste = {sp.simplify(sp.expand(r))}")
