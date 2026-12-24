"""A-02d, relecture de la PR #5 (2026-12-24) : copie de conventions_q.py avec un seul changement, l'interrupteur
SANS_RAD. Avec SANS_RAD=1, la puissance de la loi d'échelle est P_in = P_aux + P_ohm + P_alpha (rayonnement NON
retiré), comme dans la version publiée de cfsPOPCON (mémo arXiv:2311.05016, tableau p. 4, « P in tau_E calc. » : P_in)
et, selon l'ITER Physics Basis (1999), dans la base de données d'IPB98 [à vérifier : définition de P_loss sans
correction de rayonnement]. Sans la variable, le script redonne conventions_q.txt.
Lancer : SANS_RAD=1 python3 -I variante_p_in.py > variante_p_in.txt"""
"""A-02d, question 1 : effet des conventions du POPCON publié de SPARC sur Q, à H98 = 1.

Calcul à la main (aucune simulation). Lancer : python3 -I conventions_q.py > conventions_q.txt

Sources :
- Creely et al. 2020, tableau 2 (doi:10.1017/S0022377820001257) et Body, Hasse & Creely 2023, « The SPARC Primary
  Reference Discharge defined by cfsPOPCON », arXiv:2311.05016 (tableaux p. 2-4) : B0 12,2 T, Ip 8,7 MA, R0 1,85 m,
  eps 0,3081, kappa_A 1,75, H98 1,0, P_RF 11,1 MW, P_ohm 1,7 MW, <Te> = <Ti> 7,3 keV (volumiques), <ne> 3,1e20,
  <ni> 2,7e20, n_DT/ne 0,85, Zeff 1,5, nu_Te 2,5, nu_ni 1,33, offsets nu_ne -0,1 / nu_ni -0,2 (donc nu_ne 1,43),
  Prad = 2,25 x bremsstrahlung, « P in tau_E calc. » = P_loss = P_in - P_rad, profils paraboliques, Pfus 140 MW, Q 11,0,
  tau_E 0,77 s. Le mémo écrit W_p ~ <ne><Te> (p. 6) et dit que le point a été défini avec « a precursor to the
  cfsPOPCON scoping tool » (p. 1).
- nu = pic / moyenne volumique ; pour (1 - rho^2)^alpha, nu = 1 + alpha.
- Volume : 21,12 m3 (PROCESS, 031/060), comme dans `../a02c_sparc_portee/`.
- IPB98(y,2) : C 0,0562, exposants de l'ITER Physics Basis 1999 (Nucl. Fusion 39 2175) [de mémoire : à vérifier] ;
  M = 2,5.
- <sigma v> D-T : Bosch & Hale 1992 (coefficients de `../a02c_sparc_portee/fusion_piquage.py`, contrôlés contre PROCESS
  à 1e-5 près sur des rapports). Bremsstrahlung : NRL, 1,69e-38 Zeff ne^2 sqrt(Te[eV]) W/m3 [de mémoire : à vérifier].
- Densité ligne : corde médiane, nbar = int_0^1 n(rho) d rho (formule de PROCESS pour dnla).

Conventions comparées (seules W et la densité de tau98 changent ; profils, fusion et rayonnement identiques) :
  « POPCON »  : W = 3/2 (<ne><Te> + <ni><Ti>) V (moyennes volumiques), tau98 avec <ne> volumique ;
  « cohérente » (PROCESS) : W = 3/2 int (ne Te + ni Ti) dV (profils), tau98 avec nbar (densité ligne).
Deux modes :
  1) POPCON « à rebours » : <n>, <T> fixés, on cherche la puissance de chauffage nécessaire, puis Q ;
  2) PROCESS « à l'endroit » : P_RF 11,1 MW fixé, on cherche <T> par le bilan de puissance, puis Pfus et Q.
"""
import numpy as np

R0, EPS, KA, B0, IP, M, H = 1.85, 0.3081, 1.75, 12.2, 8.7, 2.5, 1.0
V = 21.12295294244969
NE, NI, FDT, ZEFF = 3.1e20, 2.7e20, 0.85, 1.5
PRF, POHM = 11.1, 1.7
KEV = 1.602176634e-16
E_FUS, E_ALPHA = 17.59e3 * KEV, 3.52e3 * KEV   # J (17,59 MeV ; alpha 3,52 MeV) [à vérifier]

rho = np.linspace(0, 1, 20001)[:-1] + 0.5 / 20000
wv = 2 * rho / 20000           # poids volumique (somme 1)
wl = np.full_like(rho, 1 / 20000)  # poids de la corde médiane


def sigv_dt(T):
    BG, mrc2 = 34.3827, 1124656.0
    C = [1.17302e-9, 1.51361e-2, 7.51886e-2, 4.60643e-3, 1.35e-2, -1.0675e-4, 1.366e-5]
    th = T / (1 - T * (C[1] + T * (C[3] + T * C[5])) / (1 + T * (C[2] + T * (C[4] + T * C[6]))))
    xi = (BG**2 / (4 * th)) ** (1 / 3)
    return C[0] * th * np.sqrt(xi / (mrc2 * T**3)) * np.exp(-3 * xi) * 1e-6


def prof(moy, nu):
    a = nu - 1
    return moy * nu * (1 - rho**2) ** a


def etat(T, nu_ne=1.43, nu_ni=1.33, nu_T=2.5):
    ne, ni, t = prof(NE, nu_ne), prof(NI, nu_ni), np.maximum(prof(T, nu_T), 1e-3)
    ndt = ni * FDT * NE / NI                    # n_DT/ne = 0,85 en moyenne, profil des ions
    pf = np.sum(wv * (ndt / 2) ** 2 * sigv_dt(t) * E_FUS) * V / 1e6
    br = np.sum(wv * 1.69e-38 * ZEFF * ne**2 * np.sqrt(t * 1e3)) * V / 1e6
    w_moy = 1.5 * (NE + NI) * T * KEV * V / 1e6
    w_prof = 1.5 * np.sum(wv * (ne + ni) * t) * KEV * V / 1e6
    nbar = np.sum(wl * ne)
    return dict(Pfus=pf, Palpha=pf * E_ALPHA / E_FUS, Prad=2.25 * br, W_moy=w_moy, W_prof=w_prof, nbar=nbar)


import os
SANS_RAD = os.environ.get("SANS_RAD") == "1"
def ploss_requise(W, n):
    """tau = H C P^-0,69 et tau = W/P  =>  P = (W / (H C))^(1/0,31). H global (modifiable par calage)."""
    c = 0.0562 * IP**0.93 * B0**0.15 * (n / 1e19) ** 0.41 * M**0.19 * R0**1.97 * EPS**0.58 * KA**0.78
    return (W / (H * c)) ** (1 / 0.31)


CONV = {"POPCON (W moy., n vol.)": ("W_moy", False), "W moy., n ligne": ("W_moy", True),
        "W profils, n vol.": ("W_prof", False), "cohérente (W profils, n ligne)": ("W_prof", True)}


def bilan(T, conv, **kw):
    e = etat(T, **kw)
    wk, ligne = CONV[conv]
    pl = ploss_requise(e[wk], e["nbar"] if ligne else NE)
    paux = pl + (0 if SANS_RAD else e["Prad"]) - e["Palpha"] - POHM
    return e, pl, paux


print(f"Contrôle : sigv(10 keV) = {sigv_dt(np.array(10.0)):.4e} m3/s")
e = etat(7.3)
print(f"Point publié (<T> 7,3 keV) : Pfus {e['Pfus']:.2f} MW (publié 140), Palpha {e['Palpha']:.2f}, "
      f"Prad (2,25 x brems) {e['Prad']:.2f} MW")
print(f"  W moyennes {e['W_moy']:.3f} MJ ; W profils {e['W_prof']:.3f} MJ (rapport {e['W_prof']/e['W_moy']:.4f}) ; "
      f"nbar/<ne> {e['nbar']/NE:.4f} => tau98(ligne)/tau98(vol) {(e['nbar']/NE)**0.41:.4f}")
FCAL = 140 / e["Pfus"]
print(f"  Calage de la fusion sur 140 MW : facteur {FCAL:.4f} appliqué partout (seuls les rapports comptent)")

_etat = etat
def etat(T, **kw):  # noqa: F811 - version calée
    r = _etat(T, **kw); r["Pfus"] *= FCAL; r["Palpha"] *= FCAL; return r

print("\nMode 1 — à rebours (<ne> 3,1e20, <T> 7,3 keV fixés, H98 = 1) : puissance nécessaire et Q = Pfus/(P_aux + P_ohm)")
q_ref = None
for conv in CONV:
    e, pl, paux = bilan(7.3, conv)
    q = e["Pfus"] / (paux + POHM)
    tau = e[CONV[conv][0]] / pl
    q_ref = q_ref or q
    print(f"  {conv:32s} P_loss {pl:6.2f} MW, tauE {tau:.3f} s, P_aux {paux:6.2f} MW, Q {q:6.2f} ({100*(q/q_ref-1):+.1f} %)")

print("\nMode 2 — à l'endroit (P_RF 11,1 MW et P_ohm 1,7 MW fixés, H98 = 1) : <T> par le bilan, puis Pfus et Q")
def resoudre(conv, **kw):
    Ts = np.linspace(3, 20, 341)
    f = [bilan(T, conv, **kw)[2] - PRF for T in Ts]
    for i in range(len(Ts) - 1):
        if f[i] * f[i + 1] < 0:   # première racine en montant en température (branche thermiquement stable)
            a, b = Ts[i], Ts[i + 1]
            for _ in range(60):
                m = 0.5 * (a + b)
                if (bilan(a, conv, **kw)[2] - PRF) * (bilan(m, conv, **kw)[2] - PRF) <= 0: b = m
                else: a = m
            return 0.5 * (a + b)
    return None

CAS = [("piquages publiés (nu_ne 1,43, nu_ni 1,33)", {}),
       ("nu 1,33 pour ne et ni (= 057 an33)", dict(nu_ne=1.33, nu_ni=1.33)),
       ("nu 1,43 pour ne et ni (= 057 an43)", dict(nu_ne=1.43, nu_ni=1.43)),
       ("piquage de la base PROCESS (nu 1,53 pour ne et ni, = 057 an53)", dict(nu_ne=1.53, nu_ni=1.53))]
res = {}
for kw_lab, kw in CAS:
    print(f"  -- {kw_lab}")
    q0 = None
    for conv in CONV:
        T = resoudre(conv, **kw)
        if T is None:
            print(f"  {conv:32s} pas de solution entre 3 et 20 keV"); continue
        e, pl, paux = bilan(T, conv, **kw)
        q = e["Pfus"] / (PRF + POHM)
        q0 = q0 or q
        res[(kw_lab[:8], conv)] = q
        print(f"  {conv:32s} <T> {T:5.3f} keV, Pfus {e['Pfus']:6.2f} MW, Q {q:6.2f} ({100*(q/q0-1):+.1f} %), "
              f"tauE {e[CONV[conv][0]]/pl:.3f} s")

# Calage de H : le mode 1 en convention POPCON doit redonner P_RF 11,1 MW à 7,3 keV (piquages publiés)
a, b = 0.8, 1.2
for _ in range(60):
    H = 0.5 * (a + b)
    if bilan(7.3, "POPCON (W moy., n vol.)")[2] > PRF: a = H
    else: b = H
H_CAL = H
e, pl, paux = bilan(7.3, "POPCON (W moy., n vol.)")
print(f"\nCalage : H98 = {H_CAL:.4f} redonne en convention POPCON P_aux {paux:.2f} MW, tauE {e['W_moy']/pl:.3f} s (publié 0,77), "
      f"P_loss {pl:.2f} MW, Q {e['Pfus']/(paux+POHM):.2f} (publié 11,0)")
print("Mode 2 avec ce H98 calé (même H pour toutes les conventions) :")
for kw_lab, kw in CAS:
    print(f"  -- {kw_lab}")
    q0 = None
    for conv in CONV:
        T = resoudre(conv, **kw)
        if T is None:
            print(f"  {conv:32s} pas de solution entre 3 et 20 keV"); continue
        e, pl, paux = bilan(T, conv, **kw)
        q = e["Pfus"] / (PRF + POHM)
        q0 = q0 or q
        print(f"  {conv:32s} <T> {T:5.3f} keV, Pfus {e['Pfus']:6.2f} MW, Q {q:6.2f} ({100*(q/q0-1):+.1f} %), "
              f"tauE {e[CONV[conv][0]]/pl:.3f} s, W {e[CONV[conv][0]]:.2f} MJ")

print("\nRepère PROCESS (campagne 057, `campagnes/057_sparc_piquage_publie/resultats.csv`) : au calage d'Ip,"
      "\n  q95 3,44 (Ip 8,705 MA), rr 1,0, hfact 1,0, P_RF + P_ohm ~ 12,4 MW : an33 Q 8,083 (<Te> 6,475 keV, tauE 0,883 s, W 22,75 MJ) ;"
      "\n  an43 Q 8,900 (6,350 keV, 0,882 s, 23,18 MJ) ; an53 Q 9,815 (6,252 keV, 0,879 s, 23,61 MJ).")

print("\nH98 qui redonne Pfus 140 MW (Q 10,94) avec P_RF 11,1 MW en convention cohérente :")
for kw_lab, kw in CAS:
    a, b = 0.9, 1.6
    for _ in range(50):
        H = 0.5 * (a + b)
        T = resoudre("cohérente (W profils, n ligne)", **kw)
        pf = bilan(T, "cohérente (W profils, n ligne)", **kw)[0]["Pfus"] if T else 0
        if pf < 140: a = H
        else: b = H
    print(f"  {kw_lab:62s} H98 {H:.3f} (<T> {T:.3f} keV, soit H/H_calé {H/H_CAL:.3f})")
