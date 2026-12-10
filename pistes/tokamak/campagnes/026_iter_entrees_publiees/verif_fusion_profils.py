"""A-03 (analyse de 026) : puissance de fusion recalculée à la main, profils publiés contre
profils paraboliques de la base, et contrôle IPB98(y,2) du tau_E publié.

Réactivité D-T : Bosch & Hale, Nucl. Fusion 32 (1992) 611, tableau VII (ajustement valable
0,2-100 keV). Profils : ceux relevés sur la figure 3a d'arXiv 2408.14404 (profils_iter.py).
Géométrie : moyenne volumique cylindrique en rho = r/a (hypothèse de profils_iter.py),
volume V = 831 m3 (IAEA 2002). Dilution : n_DT/ne = 1 - 2 fHe - 4 fBe - 18 fAr (ions
complètement ionisés), D:T = 50:50. Ti = 0,909 Te (tableau). Énergie par réaction 17,59 MeV.
Lancer : python -I verif_fusion_profils.py
"""
import math

rho = [0.0, 0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8, 0.9, 0.95, 0.97, 1.0]
te_pub = [23.1, 22.0, 20.4, 18.2, 15.6, 13.2, 10.4, 7.8, 5.2, 3.9, 3.2, 2.7, 1.0]
ne_pub = [10.4, 10.45, 10.4, 10.4, 10.4, 10.35, 10.3, 10.25, 10.15, 10.0, 9.8, 9.3, 6.5]
V, TI_TE = 831.0, 0.909
F_DT = 1 - 2 * 0.032 - 4 * 0.02 - 18 * 0.0012
E_J = 17.59e6 * 1.602176634e-19


def sigv(T):
    """<sigma v> D-T en m3/s, Bosch-Hale 1992 (T en keV)."""
    BG, mrc2 = 34.3827, 1124656.0
    C1, C2, C3 = 1.17302e-9, 1.51361e-2, 7.51886e-2
    C4, C5, C6, C7 = 4.60643e-3, 1.35e-2, -1.0675e-4, 1.366e-5
    th = T / (1 - T * (C2 + T * (C4 + T * C6)) / (1 + T * (C3 + T * (C5 + T * C7))))
    xi = (BG ** 2 / (4 * th)) ** (1 / 3)
    return C1 * th * math.sqrt(xi / (mrc2 * T ** 3)) * math.exp(-3 * xi) * 1e-6


def integ(f, n=4000):
    """int_0^1 2 rho f(rho) drho (moyenne volumique cylindrique), point milieu."""
    h = 1.0 / n
    return sum(2 * (i + 0.5) * h * f((i + 0.5) * h) * h for i in range(n))


def interp(xs, ys):
    def f(x):
        for i in range(len(xs) - 1):
            if xs[i] <= x <= xs[i + 1]:
                t = (x - xs[i]) / (xs[i + 1] - xs[i])
                return ys[i] + t * (ys[i + 1] - ys[i])
        return ys[-1]
    return f


def pfus(ne_f, te_f):
    """Puissance de fusion D-T totale (MW), ne en 1e19 m-3, Te en keV."""
    def dens(r):
        n = ne_f(r) * 1e19 * F_DT
        return (n / 2) ** 2 * sigv(max(TI_TE * te_f(r), 0.2))
    return integ(dens) * V * E_J / 1e6


def parab(moy, alpha):
    return lambda r: moy * (1 + alpha) * (1 - r * r) ** alpha


if __name__ == "__main__":
    ne_p, te_p = interp(rho, ne_pub), interp(rho, te_pub)
    nm, tm = integ(ne_p), integ(te_p)
    print(f"profils publiés : <ne> = {nm:.3f}e19, <Te> = {tm:.3f} keV, Pfus = {pfus(ne_p, te_p):.1f} MW")


    for (nmoy, tmoy, an, at, lab) in ((nm, tm, 0.03, 1.57, "base, mêmes moyennes que la figure"),
                                      (10.1, 8.8, 0.03, 1.57, "base, moyennes du tableau (10,1 ; 8,8)"),
                                      (10.1, 8.8, 0.1, 1.0, "profils v1 (012), moyennes du tableau")):
        print(f"parabolique alphan {an}, alphat {at} ({lab}) : Pfus = {pfus(parab(nmoy, an), parab(tmoy, at)):.1f} MW")

    # Contrôle IPB98(y,2) : tau = 0,0562 Ip^0.93 B^0.15 P^-0.69 n19^0.41 M^0.19 R^1.97 eps^0.58 ka^0.78
    Ip, B, n19, M, R, a = 15.0, 5.3, 10.1, 2.5, 6.2, 2.0
    ka = V / (2 * math.pi ** 2 * R * a * a)
    c = 0.0562 * Ip ** 0.93 * B ** 0.15 * n19 ** 0.41 * M ** 0.19 * R ** 1.97 * (a / R) ** 0.58 * ka ** 0.78
    for tau, lab in ((3.7, "publié (IAEA 2002)"), (2.71630, "PROCESS, 026/pub")):
        print(f"tau_E = {tau} s ({lab}) -> P_perte IPB98 (H = 1) = {(c / tau) ** (1 / 0.69):.1f} MW")
    fi = F_DT + 0.032 + 0.02 + 0.0012
    W = 1.5 * 1.602176634e-16 * 10.1e19 * (8.8 + fi * 8.0) * V / 1e6
    print(f"W_th du tableau = 1,5 <ne>(<Te> + n_i/n_e <Ti>) V = {W:.0f} MJ (n_i/n_e = {fi:.3f}) ; W/3,7 s = {W/3.7:.1f} MW")
