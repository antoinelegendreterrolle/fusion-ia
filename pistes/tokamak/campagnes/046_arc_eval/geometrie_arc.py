"""A-04 : triangularite qui redonne le volume publie d'ARC (141 m3, Sorbom 2015 tableau 1)
avec les formules de PROCESS v3.4.2 (i_plasma_geometry 0, i_plasma_shape 0 = deux arcs),
et Ip estime par la loi ITER de q95 (i_plasma_current 4) pour fixer le balayage de q95.
Calcul analytique, pas une simulation. Lancer : .venv-process/bin/python -I <ce fichier>"""
import math
from process.models.physics.plasma_geometry import PlasmaGeom as G

R0, A_MIN, KAPPA, B0 = 3.3, 1.13, 1.84, 9.2


def volume(tri):
    xi, thetai, xo, thetao = G.plasma_angles_arcs(A_MIN, KAPPA, tri)
    return G.plasma_volume(R0, A_MIN, xi, thetai, xo, thetao)


def ip_iter(q95, tri):
    """Loi ITER (Uckan 1990), forme utilisee par PROCESS pour i_plasma_current 4 [à vérifier dans le source]."""
    eps = A_MIN / R0
    fq = (1.17 - 0.65 * eps) / (1 - eps**2) ** 2 * (1 + KAPPA**2 * (1 + 2 * tri**2 - 1.2 * tri**3)) / 2
    return 5 * A_MIN**2 * B0 / (R0 * q95) * fq


if __name__ == "__main__":
    for tri in [0.0, 0.2, 0.3, 0.4, 0.45, 0.5, 0.55, 0.6, 0.7]:
        print(f"triang {tri:.2f}  V {volume(tri):7.2f} m3  Ip(q95 7,2) {ip_iter(7.2, tri):5.2f} MA  q95(Ip 7,8) {7.2*ip_iter(7.2, tri)/7.8:5.2f}")
    # le volume n'est pas monotone en triang : balayage fin
    tris = [i / 1000 for i in range(0, 901)]
    ok = [t for t in tris if abs(volume(t) - 141.0) < 0.05]
    print("V = 141 m3 (a 0,05 m3 pres) pour triang =", [round(t, 3) for t in ok][:5], "...")
    print(f"Ip(q95 7,2) = 7,8 MA pour triang ~ 0,40 : Ip = {ip_iter(7.2, 0.40):.3f} MA")
