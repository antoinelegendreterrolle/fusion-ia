"""A-02c, question 2 : existe-t-il une forme de profil a piedestal (forme de PROCESS v3.4.2, i_plasma_pedestal 1)
qui respecte les piquages publies de SPARC ET redonne a la fois W/tau_E = P_sep publie et Pfus 140 MW ?

Donnees publiees (Creely et al., J. Plasma Phys. 86, 865860502 (2020), doi:10.1017/S0022377820001257, tableau 2 et § 4) :
<Te> = <Ti> = 7,3 keV (volumique, legende fig. 4), <ne> 3,1e20, <ni> 2,7e20, nu_Te 2,5, nu_ni 1,33,
nu_ne 1,43 (§ 4, lecture [a verifier]), tau_E 0,77 s, P_sep = 191 MW T/m x R0/B0 = 28,96 MW, Pfus 140 MW.
V = 21,12 m3 (volume PROCESS, campagne 031). Forme PROCESS (process/models/physics/profiles.py, recopiee dans
campagnes/026_iter_entrees_publiees/ajuste_piedestal.py) : rho <= rho_ped : X = X_ped + (X0 - X_ped)(1-(rho/rho_ped)^b)^a
(b = 2 pour n, b = tbeta pour T) ; au-dela lineaire jusqu'a X_sep en rho = 1. Element de volume ~ rho drho (sans
deplacement de Shafranov ni elongation variable : hypothese du 0D de PROCESS).
Pour chaque (rho_ped, X_ped, X_sep, b), l'exposant a est choisi pour que X0/<X> = nu publie (dichotomie).
Sigma v D-T : Bosch & Hale 1992 (fusion_piquage.py, coefficients [a verifier]).
Hypotheses : Ti = Te ; ions de <ni> 2,7e20 tous D-T a 50/50 (borne haute de Pfus) ; densite ligne = integrale de n sur
le rayon (corde mediane). Lancer : python3 -I profils_piedestal.py > profils_piedestal.txt
"""
import math
import numpy as np

KEV, EFUS = 1.602176634e-16, 17.59e3 * 1.602176634e-16
R0, A, B0, IP, KA, M = 1.85, 0.57, 12.2, 8.7, 1.75, 2.5
V, TAU, TM, NE, NI = 21.12, 0.77, 7.3, 3.1e20, 2.7e20
PSEP, PFUS_PUB = 191 * R0 / B0, 140.0
NU_TE, NU_NI, NU_NE = 2.5, 1.33, 1.43

N = 4000
rho = (np.arange(N) + 0.5) / N
w = 2 * rho / N  # poids volumiques (somme 1)
dr = 1.0 / N


def sigv_dt(T):
    BG, mrc2 = 34.3827, 1124656.0
    C = [1.17302e-9, 1.51361e-2, 7.51886e-2, 4.60643e-3, 1.35e-2, -1.0675e-4, 1.366e-5]
    th = T / (1 - T * (C[1] + T * (C[3] + T * C[5])) / (1 + T * (C[2] + T * (C[4] + T * C[6]))))
    xi = (BG**2 / (4 * th)) ** (1 / 3)
    return C[0] * th * np.sqrt(xi / (mrc2 * T**3)) * np.exp(-3 * xi) * 1e-6


def tau98(p, n19):
    return 0.0562 * IP**0.93 * B0**0.15 * p**-0.69 * n19**0.41 * M**0.19 * R0**1.97 * (A / R0)**0.58 * KA**0.78


def forme(x0, xp, xs, rp, a, b):
    core = xp + (x0 - xp) * np.clip(1 - (rho / rp) ** b, 0, None) ** a
    edge = xs + (xp - xs) * (1 - rho) / (1 - rp)
    return np.where(rho <= rp, core, edge)


def profil(nu, xp, xs, rp, b):
    """profil de moyenne volumique 1 et de pic nu ; None si impossible."""
    def moy(a):
        return float(np.sum(w * forme(nu, xp, xs, rp, a, b)))
    lo, hi = 1e-3, 50.0
    if not (moy(lo) >= 1 >= moy(hi)):
        return None
    for _ in range(60):
        mid = 0.5 * (lo + hi)
        lo, hi = (mid, hi) if moy(mid) > 1 else (lo, mid)
    a = 0.5 * (lo + hi)
    return a, forme(nu, xp, xs, rp, a, b)


def bilan(ne, ni, T):
    """ne, ni, T normalises (moyenne 1) -> W (MJ), W/tau, H98 (n ligne, P = P_sep), Pfus (MW)."""
    W = 1.5 * KEV * TM * V * (NE * np.sum(w * ne * T) + NI * np.sum(w * ni * T)) / 1e6
    nl19 = NE * np.sum(ne * dr) / 1e19
    pf = (NI / 2) ** 2 * EFUS * V * np.sum(w * ni**2 * sigv_dt(TM * T)) / 1e6
    return W, W / TAU, TAU / tau98(PSEP, nl19), pf, nl19 / (NE / 1e19)


def parab(nu):
    a = nu - 1
    return (1 + a) * (1 - rho**2) ** a


print("Cible : W/tau_E = P_sep publie %.2f MW (W %.2f MJ) ; Pfus %.0f MW ; H98 = 1" % (PSEP, PSEP * TAU, PFUS_PUB))
W, P, H, pf, lr = bilan(parab(NU_NE), parab(NU_NI), parab(NU_TE))
print(f"\nReference parabolique (nu publies) : W {W:.2f} MJ, W/tau {P:.2f} MW ({100*(P/PSEP-1):+.1f} %), "
      f"H98(P_sep, n ligne) {H:.3f}, n_ligne/n_vol {lr:.4f}, Pfus {pf:.1f} MW ({100*(pf/PFUS_PUB-1):+.1f} %)")
W, P, H, pf, lr = bilan(parab(1.53), parab(1.53), parab(NU_TE))
print(f"Base sparc_IN.DAT (alphan 0,53 pour ne et ni, alphat 1,5) : W {W:.2f} MJ, W/tau {P:.2f} MW, Pfus {pf:.1f} MW")

res = []
for rp in (0.90, 0.92, 0.94, 0.96):
    for nsep in (0.3, 0.5):
        for nped in np.arange(0.70, 1.151, 0.05):
            pe, pi = profil(NU_NE, nped, nsep, rp, 2.0), profil(NU_NI, nped, nsep, rp, 2.0)
            if pe is None or pi is None:
                continue
            for tped in np.arange(0.15, 0.851, 0.05):
                for tb in (1.5, 2.0, 2.5, 3.0):
                    pt = profil(NU_TE, tped, 0.1 / TM, rp, tb)
                    if pt is None:
                        continue
                    W, P, H, pf, lr = bilan(pe[1], pi[1], pt[1])
                    res.append((rp, nsep, nped, pi[0], tped, tb, pt[0], W, P, H, pf, lr))
res = np.array(res)
print(f"\nFamille a piedestal : {len(res)} formes admissibles (rho_ped 0,90-0,96 ; n_sep/<n> 0,3-0,5 ; n_ped/<n> 0,70-1,15 ;"
      " T_ped/<T> 0,15-0,85 ; tbeta 1,5-3 ; T_sep 0,1 keV)")
for j, lab, u in ((8, "W/tau_E (MW)", PSEP), (10, "Pfus (MW)", PFUS_PUB), (9, "H98 (P_sep, n ligne)", 1.0)):
    print(f"   {lab:22s} min {res[:, j].min():7.2f} ({100*(res[:, j].min()/u-1):+.1f} %) ; "
          f"max {res[:, j].max():7.2f} ({100*(res[:, j].max()/u-1):+.1f} %)")
ok = res[np.abs(res[:, 8] / PSEP - 1) <= 0.05]
print(f"\nFormes avec W/tau_E a +-5 % de P_sep : {len(ok)}")
if len(ok):
    print(f"   Pfus de ces formes : {ok[:, 10].min():.1f} a {ok[:, 10].max():.1f} MW "
          f"({100*(ok[:, 10].min()/PFUS_PUB-1):+.1f} a {100*(ok[:, 10].max()/PFUS_PUB-1):+.1f} %)")
    print(f"   T_ped/<T> de ces formes : {ok[:, 4].min():.2f} a {ok[:, 4].max():.2f} ; n_ped/<n> : {ok[:, 2].min():.2f} a {ok[:, 2].max():.2f}")
    b = ok[np.argmax(ok[:, 10])]
    print("   forme de Pfus maximale : rho_ped %.2f, n_sep %.2f, n_ped %.2f (alphan %.2f), T_ped/<T> %.2f (%.2f keV), tbeta %.1f "
          "(alphat %.2f) : W/tau %.2f MW, H98 %.3f, Pfus %.1f MW" % (b[0], b[1], b[2], b[3], b[4], b[4] * TM, b[5], b[6], b[8], b[9], b[10]))
both = res[(np.abs(res[:, 8] / PSEP - 1) <= 0.05) & (np.abs(res[:, 10] / PFUS_PUB - 1) <= 0.05)]
print(f"\nFormes avec W/tau_E ET Pfus a +-5 % des valeurs publiees : {len(both)}")
for b in both[:10]:
    print("   rho_ped %.2f, n_sep %.2f, n_ped %.2f (alphan %.2f), T_ped/<T> %.2f (%.2f keV), tbeta %.1f (alphat %.2f) : "
          "W/tau %.2f MW, H98 %.3f, Pfus %.1f MW" % (b[0], b[1], b[2], b[3], b[4], b[4] * TM, b[5], b[6], b[8], b[9], b[10]))
# correlation : le facteur <nT>/<n><T> commande W/tau ; Pfus commande par <n^2 sigv>
print("\nLecture : W/tau_E = P_sep demande <nT>/(<n><T>) ~ %.3f (parabolique : %.3f)."
      % (PSEP * TAU / (1.5 * KEV * TM * V * (NE + NI) / 1e6), (NU_NI * NU_TE) / (NU_NI + NU_TE - 1)))

# Formes "regulieres" : exposant de coeur de la densite ionique <= 1,5 (pas de pointe centrale etroite)
reg = res[res[:, 3] <= 1.5]
print(f"\nFormes regulieres (alphan ionique <= 1,5) : {len(reg)}")
if len(reg):
    print(f"   W/tau_E {reg[:, 8].min():.2f} a {reg[:, 8].max():.2f} MW ({100*(reg[:, 8].min()/PSEP-1):+.1f} a "
          f"{100*(reg[:, 8].max()/PSEP-1):+.1f} %) ; Pfus {reg[:, 10].min():.1f} a {reg[:, 10].max():.1f} MW ; "
          f"H98 {reg[:, 9].min():.3f} a {reg[:, 9].max():.3f}")
    r5 = reg[np.abs(reg[:, 8] / PSEP - 1) <= 0.05]
    print(f"   dont W/tau_E a +-5 % de P_sep : {len(r5)}" + (f" ; leur Pfus {r5[:, 10].min():.1f} a {r5[:, 10].max():.1f} MW" if len(r5) else ""))
    r10 = reg[np.abs(reg[:, 8] / PSEP - 1) <= 0.10]
    print(f"   dont W/tau_E a +-10 % de P_sep : {len(r10)}" + (f" ; leur Pfus {r10[:, 10].min():.1f} a {r10[:, 10].max():.1f} MW" if len(r10) else ""))

# Lecture coherente avec IPB98 : P_loss = W/tau_E (regime stationnaire, rayonnement de coeur soustrait), donc
# P_sep <= P_loss <= P_heat (Palpha + P_RF + P_ohm = 40,8 MW). Condition H98 = 1 avec P = W/tau_E et n ligne de la forme.
h_auto = np.array([TAU / tau98(r[8], NE * r[11] / 1e19) for r in res])
print("\nLecture P_loss = W/tau_E (P_sep <= P_loss <= 40,8 MW) : H98 auto-coherent (P = W/tau_E, n ligne de la forme)")
for lab, sub, h in (("toutes", res, h_auto), ("regulieres", res[res[:, 3] <= 1.5], h_auto[res[:, 3] <= 1.5])):
    k = np.abs(h - 1) <= 0.05
    print(f"   {lab} : H98 {h.min():.3f} a {h.max():.3f} ; formes a H98 1 +-5 % : {k.sum()}"
          + (f", Pfus {sub[k, 10].min():.1f} a {sub[k, 10].max():.1f} MW, rayonnement de coeur implicite "
             f"P_loss - P_sep {sub[k, 8].min() - PSEP:.1f} a {sub[k, 8].max() - PSEP:.1f} MW" if k.sum() else ""))
    k2 = k & (np.abs(sub[:, 10] / PFUS_PUB - 1) <= 0.05)
    print(f"      dont Pfus a +-5 % de 140 MW : {k2.sum()}")
    if k2.sum():
        s = sub[k2]
        print(f"      rho_ped {s[:, 0].min():.2f}-{s[:, 0].max():.2f} ; n_ped/<n> {s[:, 2].min():.2f}-{s[:, 2].max():.2f} ; "
              f"T_ped {TM*s[:, 4].min():.2f}-{TM*s[:, 4].max():.2f} keV ; tbeta {s[:, 5].min():.1f}-{s[:, 5].max():.1f}")
