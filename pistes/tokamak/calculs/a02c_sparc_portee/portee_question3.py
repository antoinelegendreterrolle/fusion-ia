"""A-02c, question 3 : portee de l'ecart de SPARC pour ITER, ARC et le grand tokamak ; critere de reproduction.

Trois questions chiffrees, sans simulation (lecture des resultats.csv deja calcules) :
  1. Convention de l'energie stockee : chaque publication donne-t-elle W avec les profils (W = 3/2 V <n T>) ou avec les
     moyennes (W = 3/2 V <n><T>) ? On compare W publie a W_moyennes = 3/2 V (<ne><Te> + <ni><Ti>) et au facteur de
     correlation des profils c = <n T> / (<n><T>) de chaque base.
  2. Sensibilite de la fusion au piquage de densite a <n> et <T> fixes (alphan +/- 0,1) pour chaque base.
  3. Critere de reproduction plus strict (W, <Te>, tauE a +/-15 %) : chaque point de reference le passe-t-il ?

Sources des valeurs publiees :
  SPARC : Creely et al. 2020, doi:10.1017/S0022377820001257, tableau 2 (Pfus 140 MW, Q 11, <T> 7,3 keV volumique,
          tauE 0,77 s, <ne> 3,1e20, <ni> 2,7e20) ; W publie implique = tauE x (P_heat - Prad modele publie) = 22,00-22,59 MJ
          (rayonnement_coeur.txt, partie 4) ; V 21,12 m3 (volume PROCESS, campagne 031).
  ITER  : scenario inductif 2, ITER Technical Basis (IAEA 2002), tableau 1 d'arXiv 2408.14404 (Pfus 400 MW, Q 10,
          <ne> 1,01e20, <Te> 8,8 keV, <Ti> 8,0 keV, tauE 3,7 s, W 321 MJ, V 831 m3, He 3,2 %, Be 2 %, Ar 0,12 %).
  ARC   : Sorbom et al. 2015, arXiv:1409.3540, tableau 1 (Pfus 525 MW, Q 13,6, <T> 14 keV, <n> 1,3e20, V 141 m3,
          tauE 0,64 s) ; W = 3/2 <p> V = 138,4 MJ deduit du betaN publie (../a04e_tau_e_publie/tau_e_publie.txt).
          Composition non publiee : ni/ne 0,886 de la base (He 5 %, O 0,18 %, choix du projet), ni = ne en borne haute.
Profils : bases references/*_IN.DAT et campagne 027 (ITER : profils a piedestal ajustes a la figure, ped_rr10).
Forme a piedestal de PROCESS v3.4.2 et sigma v de Bosch & Hale : recopiees de profils_piedestal.py (coefficients
[a verifier], controles dans fusion_piquage.txt).
Lancer : python3 -I portee_question3.py > portee_question3.txt
"""
import csv
from pathlib import Path
import numpy as np

KEV = 1.602176634e-16
CAMP = Path(__file__).resolve().parents[2] / "campagnes"
N = 20000
rho = (np.arange(N) + 0.5) / N
w = 2 * rho / N


def sigv_dt(T):
    BG, mrc2 = 34.3827, 1124656.0
    C = [1.17302e-9, 1.51361e-2, 7.51886e-2, 4.60643e-3, 1.35e-2, -1.0675e-4, 1.366e-5]
    th = T / (1 - T * (C[1] + T * (C[3] + T * C[5])) / (1 + T * (C[2] + T * (C[4] + T * C[6]))))
    xi = (BG**2 / (4 * th)) ** (1 / 3)
    return C[0] * th * np.sqrt(xi / (mrc2 * T**3)) * np.exp(-3 * xi) * 1e-6


def moy(x):
    return float(np.sum(w * x))


def parab(alpha, m=1.0):
    return m * (1 + alpha) * (1 - rho**2) ** alpha


def pied(moyenne, xp, xs, rp, a, b):
    """forme PROCESS a piedestal (valeurs absolues xp, xs) ; X0 choisi pour que <X> = moyenne (lineaire en X0)."""
    def forme(x0):
        core = xp + (x0 - xp) * np.clip(1 - (rho / rp) ** b, 0, None) ** a
        return np.where(rho <= rp, core, xs + (xp - xs) * (1 - rho) / (1 - rp))
    m0, m1 = moy(forme(0.0)), moy(forme(1.0))
    return forme((moyenne - m0) / (m1 - m0))


def lire(camp, nom):
    for r in csv.DictReader(open(CAMP / camp / "resultats.csv")):
        if r["nom"] == nom:
            return {k: (float(v) if k not in ("nom", "depart_de", "statut", "actives", "proches", "violees",
                                              "bornes_atteintes", "faisable") else v) for k, v in r.items()}
    raise KeyError(nom)


def pc(x, ref):
    return 100 * (x / ref - 1)


print("=" * 100)
print("Partie 1 - convention de l'energie stockee dans chaque publication")
print("=" * 100)
# SPARC
V, ne, ni, T = 21.12, 3.1e20, 2.7e20, 7.3
Wm = 1.5 * KEV * T * (ne + ni) * V / 1e6
c_s = {an: moy(parab(an) * parab(1.5)) for an in (0.33, 0.43, 0.53)}
print(f"SPARC : W_moyennes = {Wm:.2f} MJ ; W publie implique 22,00-22,59 MJ -> rapport {22.00/Wm:.3f}-{22.59/Wm:.3f}")
print("        facteur de correlation c (paraboliques, alphat 1,5) : "
      + ", ".join(f"alphan {an}: {c:.3f}" for an, c in c_s.items()))
print(f"        W avec profils = c x W_moyennes = {c_s[0.33]*Wm:.2f}-{c_s[0.53]*Wm:.2f} MJ")
# ITER : profils ajustes de 027 (ped_rr10), Ti = 0,909 Te (base)
V, ne, Te, Ti = 831.0, 1.01e20, 8.8, 8.0
dil = 1 - 2 * 0.032 - 4 * 0.02 - 18 * 0.0012  # ions combustibles / ne (He, Be, Ar totalement ionises)
Zimp = (0.032 + 0.02 + 0.0012)  # ions d'impuretes / ne
nion = (dil + Zimp) * ne
Wm = 1.5 * KEV * V * (ne * Te + nion * Ti) / 1e6
n_it = pied(1.0, 9.34e19 / ne, 6.53e19 / ne, 0.97, 0.26, 2.0)
T_it = pied(1.0, 3.2 / 8.70, 1.0 / 8.70, 0.96, 1.5, 1.5)  # <Te> PROCESS 8,70 keV (028/rr10)
c_i = moy(n_it * T_it)
print(f"ITER  : ions/ne {dil+Zimp:.3f} (dont D-T {dil:.3f}) ; W_moyennes = {Wm:.1f} MJ ; W publie 321 MJ -> rapport {321/Wm:.3f}")
print(f"        facteur c des profils a piedestal ajustes (027 ped) : {c_i:.3f} (n0/<n> {n_it[0]:.3f}, T0/<T> {T_it[0]:.3f})")
# ARC
V, ne, T = 141.0, 1.3e20, 14.0
c_a = moy(parab(0.38) * parab(0.93))
for lab, r in (("ni/ne 0,886 (base)", 0.886), ("ni = ne (borne haute)", 1.0)):
    Wm = 1.5 * KEV * T * ne * (1 + r) * V / 1e6
    print(f"ARC   : {lab} : W_moyennes = {Wm:.1f} MJ ; W publie (betaN) 138,4 MJ -> rapport {138.4/Wm:.3f}")
print(f"        facteur c (paraboliques de la base, alphan 0,38, alphat 0,93) : {c_a:.3f}")
print("Lecture : rapport W_publie / W_moyennes ~ 1 -> convention des moyennes ; ~ c -> profils.")

print()
print("=" * 100)
print("Partie 2 - fusion a <n> et <T> fixes : effet de alphan +/- 0,1 (alphat et forme de T de chaque base)")
print("=" * 100)


def fus(n, T, Tm):
    return moy(n**2 * sigv_dt(Tm * T))


cas = [
    ("SPARC (alphan 0,53, alphat 1,5, 7,3 keV)", lambda an: parab(an), parab(1.5), 7.3, 0.53),
    ("ARC (alphan 0,38, alphat 0,93, 14 keV)", lambda an: parab(an), parab(0.93), 14.0, 0.38),
    ("ITER (piedestal 027, alphan coeur 0,26, 8,7 keV)",
     lambda an: pied(1.0, 9.34e19 / 1.01e20, 6.53e19 / 1.01e20, 0.97, an, 2.0), T_it, 8.70, 0.26),
    ("grand tokamak, proxy parabolique (alphan 1,0, alphat 1,45, 12 keV) [sans piedestal : indicatif]",
     lambda an: parab(an), parab(1.45), 12.0, 1.0),
]
for lab, fn, Tp, Tm, an0 in cas:
    f0 = fus(fn(an0), Tp, Tm)
    lo, hi = fus(fn(an0 - 0.1), Tp, Tm) / f0, fus(fn(an0 + 0.1), Tp, Tm) / f0
    print(f"{lab:95s}: alphan -0,1 -> x{lo:.3f} ; +0,1 -> x{hi:.3f} ; c = {moy(fn(an0)*Tp):.3f}")

print()
print("=" * 100)
print("Partie 3 - critere plus strict : W, <Te> volumique, tauE a +/-15 % (en plus de Pfus et Q)")
print("=" * 100)
pts = [
    ("SPARC 031 = 057/an53_q3_44 (point de A-02)", "057_sparc_piquage_publie", "an53_q3_44",
     dict(Pfus=140, Q=11.0, W=(22.00, 22.59), Te=7.3, tauE=0.77)),
    ("SPARC 057/an33_q3_44 (piquage ionique publie)", "057_sparc_piquage_publie", "an33_q3_44",
     dict(Pfus=140, Q=11.0, W=(22.00, 22.59), Te=7.3, tauE=0.77)),
    ("ITER 028/rr10 (= 027/ped_rr10, point de A-03)", "028_iter_rr10_robustesse", "rr10",
     dict(Pfus=400, Q=10.0, W=(321, 321), Te=8.8, tauE=3.7)),
    ("ARC 055/a_h1_80 (H98 1,8 publie, point de A-04)", "055_arc_wesson_base", "a_h1_80",
     dict(Pfus=525, Q=13.6, W=(138.4, 138.4), Te=14.0, tauE=0.64)),
]
for lab, camp, nom, pub in pts:
    r = lire(camp, nom)
    W = r["W_J"] / 1e6
    e = dict(Pfus=pc(r["Pfus_MW"], pub["Pfus"]), Q=pc(r["Q"], pub["Q"]),
             W=(pc(W, pub["W"][1]), pc(W, pub["W"][0])), Te=pc(r["Te_keV"], pub["Te"]), tauE=pc(r["tauE_s"], pub["tauE"]))
    ok = lambda x: "ok" if abs(x) <= 15 else "HORS"
    print(f"{lab}")
    print(f"   Pfus {r['Pfus_MW']:.2f} MW ({e['Pfus']:+.1f} % {ok(e['Pfus'])}) ; Q {r['Q']:.3f} ({e['Q']:+.1f} % {ok(e['Q'])})")
    print(f"   W {W:.2f} MJ ({e['W'][0]:+.1f}/{e['W'][1]:+.1f} % {ok(max(map(abs, e['W'])))}) ; <Te> {r['Te_keV']:.3f} keV "
          f"({e['Te']:+.1f} % {ok(e['Te'])}) ; tauE {r['tauE_s']:.4f} s ({e['tauE']:+.1f} % {ok(e['tauE'])}) ; "
          f"Ploss {r['Ploss_MW']:.2f} MW")
print("Note ARC : tauE publie 0,64 s incoherent avec son propre W (a04e : W/P = 0,964 s) ; contre 0,964 s :",
      f"{pc(lire('055_arc_wesson_base', 'a_h1_80')['tauE_s'], 0.964):+.1f} %")
