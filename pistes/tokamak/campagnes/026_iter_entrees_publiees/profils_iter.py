"""A-03 : indices de profil parabolique équivalents aux profils ITER inductifs publiés.

Source : arXiv 2408.14404 (Liu & Stacey 2024), figure 3a, « reproduced with permission
from IAEA (2002) » (ITER Technical Basis), scénario inductif 2 (15 MA, Q = 10).
Valeurs relevées à l'œil sur la figure (agrandie à 400 dpi) : incertitude de lecture
≈ ±0,3 keV et ±0,1e19 m-3. On suppose rho = r/a (l'axe de la figure n'est pas défini).

Profil parabolique PROCESS (i_plasma_pedestal = 0) : X(rho) = X0 (1 - rho^2)^alpha,
donc <X>_vol = X0 / (1 + alpha) ; on cherche alpha tel que X0/<X> soit celui de la figure.
"""
rho = [0.0, 0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8, 0.9, 0.95, 0.97, 1.0]
te = [23.1, 22.0, 20.4, 18.2, 15.6, 13.2, 10.4, 7.8, 5.2, 3.9, 3.2, 2.7, 1.0]   # keV
ne = [10.4, 10.45, 10.4, 10.4, 10.4, 10.35, 10.3, 10.25, 10.15, 10.0, 9.8, 9.3, 6.5]  # 1e19 m-3


def moy_vol(x):
    """Moyenne volumique <x> = int 2 rho x drho (trapèzes), géométrie cylindrique."""
    s = 0.0
    for i in range(len(rho) - 1):
        f0, f1 = 2 * rho[i] * x[i], 2 * rho[i + 1] * x[i + 1]
        s += 0.5 * (f0 + f1) * (rho[i + 1] - rho[i])
    return s


def moy_lin(x):
    s = 0.0
    for i in range(len(rho) - 1):
        s += 0.5 * (x[i] + x[i + 1]) * (rho[i + 1] - rho[i])
    return s


for nom, x, publie in (("Te", te, 8.8), ("ne", ne, 10.1)):
    m = moy_vol(x)
    alpha = x[0] / m - 1
    print(f"{nom}: X0 = {x[0]:.2f}, <X>_vol = {m:.3f} (table : {publie}), "
          f"<X>_lin = {moy_lin(x):.3f}, X0/<X> = {x[0]/m:.3f} -> alpha = {alpha:.2f}")
