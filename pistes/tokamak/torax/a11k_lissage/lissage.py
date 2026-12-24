"""A-11k — Profil de densité PROCESS à piédestal avec la marche lissée au haut du piédestal.

Forme PROCESS (passerelle A-11) : n(ρ) = n_ped + (n0 − n_ped)(1 − (ρ/ρ_ped)²)^αn pour ρ ≤ ρ_ped, puis droite
jusqu'à n_sep. Pour αn < 1, la pente est infinie en ρ_ped⁻ (A-11j). Ici, sur [ρ_a, ρ_ped], on remplace la forme
par une cubique d'Hermite : valeur et pente de la forme PROCESS en ρ_a ; valeur n_ped et pente de la forme
αn = 1 (−2(n0 − n_ped)/ρ_ped, finie) en ρ_ped. n0 est recalculé par dichotomie pour garder la même moyenne
volumique (2ρdρ, comme `passerelle.profil_process`).
"""
import numpy as np


def profil_lisse(rho, moyenne, alpha, ped, rho_a):
    rp, xped, xsep = ped

    def prof(x0):
        u = np.clip(1 - (rho / rp) ** 2, 0, None)
        dedans = xped + (x0 - xped) * u ** alpha
        dehors = xsep + (xped - xsep) * (1 - rho) / (1 - rp)
        y = np.where(rho <= rp, dedans, dehors)
        ua = 1 - (rho_a / rp) ** 2
        ya = xped + (x0 - xped) * ua ** alpha
        pa = (x0 - xped) * alpha * ua ** (alpha - 1) * (-2 * rho_a / rp**2)
        pb = -2 * (x0 - xped) / rp
        h = rp - rho_a
        m = (rho > rho_a) & (rho <= rp)
        s = (rho[m] - rho_a) / h
        h00, h10, h01, h11 = 2*s**3 - 3*s**2 + 1, s**3 - 2*s**2 + s, -2*s**3 + 3*s**2, s**3 - s**2
        y[m] = h00 * ya + h10 * h * pa + h01 * xped + h11 * h * pb
        return y

    lo, hi = xped, 20 * moyenne
    for _ in range(200):
        mid = 0.5 * (lo + hi)
        if np.trapezoid(2 * rho * prof(mid), rho) < moyenne:
            lo = mid
        else:
            hi = mid
    return prof(0.5 * (lo + hi))


def rln_noeuds(n, pas=0.05, R0=None, a=None):
    """R/L_n entre nœuds successifs du profil prescrit (différence finie sur ln n), en unités de a si R0/a donnés."""
    r = np.arange(0, 1 + 1e-9, pas)
    g = -np.diff(np.log(n)) / pas
    return r, g * (R0 / a if R0 else 1.0)
