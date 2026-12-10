"""A-03 (suite de 026) : ajuste les profils à piédestal de PROCESS v3.4.2
(i_plasma_pedestal = 1, process/models/physics/profiles.py : TeProfile, NeProfile) aux profils
ITER relevés sur la figure 3a d'arXiv 2408.14404 (voir profils_iter.py), puis recalcule la
puissance de fusion avec verif_fusion_profils.py.

Forme PROCESS (rho <= rho_ped) : X = X_ped + (X0 - X_ped) (1 - (rho/rho_ped)^beta)^alpha
(beta = tbeta pour T, beta = 2 pour n) ; au-delà : linéaire de X_ped à X_sep en rho = 1.
X0 est fixé par la moyenne volumique (celle de la figure), comme le fait PROCESS.
Recherche par grille (pas de scipy). Lancer : python -I ajuste_piedestal.py
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import verif_fusion_profils as v  # noqa: E402

RHO, TE, NE = v.rho, v.te_pub, v.ne_pub


def forme(x0, xped, xsep, rp, a, b):
    def f(r):
        if r <= rp:
            return xped + (x0 - xped) * max(1 - (r / rp) ** b, 0.0) ** a
        return xsep + (xped - xsep) * (1 - r) / (1 - rp)
    return f


def x0_pour_moyenne(moy, xped, xsep, rp, a, b):
    # la moyenne est affine en x0 : deux évaluations suffisent
    m0 = v.integ(forme(0.0, xped, xsep, rp, a, b), 800)
    m1 = v.integ(forme(1.0, xped, xsep, rp, a, b), 800)
    return (moy - m0) / (m1 - m0)


def ajuste(data, xsep, grille_rp, grille_ped, grille_a, grille_b):
    moy = v.integ(v.interp(RHO, data), 800)
    best = None
    for rp in grille_rp:
        for xp in grille_ped:
            for a in grille_a:
                for b in grille_b:
                    x0 = x0_pour_moyenne(moy, xp, xsep, rp, a, b)
                    f = forme(x0, xp, xsep, rp, a, b)
                    err = sum((f(r) - d) ** 2 for r, d in zip(RHO, data))
                    if best is None or err < best[0]:
                        best = (err, rp, xp, a, b, x0)
    return moy, best


def frange(a, b, p):
    n = int(round((b - a) / p))
    return [round(a + i * p, 6) for i in range(n + 1)]


if __name__ == "__main__":
    mt, (et, rpt, tp, at, bt, t0) = ajuste(TE, 1.0, frange(0.90, 0.97, 0.01), frange(2.5, 5.0, 0.1),
                                          frange(0.8, 2.5, 0.05), frange(1.5, 3.0, 0.1))
    print(f"Te : <Te> {mt:.3f} keV ; rho_ped {rpt}, T_ped {tp} keV, T_sep 1,0, alphat {at}, tbeta {bt}, "
          f"T0 {t0:.2f} keV, écart quadratique moyen {(et / len(RHO)) ** 0.5:.2f} keV")
    mn, (en, rpn, npd, an, _, n0) = ajuste(NE, 6.5, frange(0.90, 0.97, 0.01), frange(9.0, 10.4, 0.05),
                                          frange(0.0, 1.0, 0.02), [2.0])
    print(f"ne : <ne> {mn:.3f}e19 ; rho_ped {rpn}, n_ped {npd}e19, n_sep 6,5e19, alphan {an}, "
          f"n0 {n0:.2f}e19, écart quadratique moyen {(en / len(RHO)) ** 0.5:.3f}e19")
    tf = forme(t0, tp, 1.0, rpt, at, bt)
    nf = forme(n0, npd, 6.5, rpn, an, 2.0)
    print(f"Pfus (profils ajustés, moyennes de la figure) = {v.pfus(nf, tf):.1f} MW "
          f"(profils lus : {v.pfus(v.interp(RHO, NE), v.interp(RHO, TE)):.1f} MW)")
    for nm, tm in ((10.1, 8.8),):
        t0b = x0_pour_moyenne(tm, tp, 1.0, rpt, at, bt)
        n0b = x0_pour_moyenne(nm, npd * nm / mn, 6.5 * nm / mn, rpn, an, 2.0)
        print(f"Pfus (profils ajustés, moyennes du tableau 10,1 ; 8,8, T_ped fixe) = "
              f"{v.pfus(forme(n0b, npd * nm / mn, 6.5 * nm / mn, rpn, an, 2.0), forme(t0b, tp, 1.0, rpt, at, bt)):.1f} MW")
    ngw = 15.0 / (3.141592653589793 * 2.0 ** 2) * 10  # 1e19 m-3
    print(f"n_GW = {ngw:.2f}e19 : f_ped = {npd / ngw:.3f}, f_sep = {6.5 / ngw:.3f}")
