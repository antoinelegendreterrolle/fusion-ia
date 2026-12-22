"""A-02c, question 2b : rayonnement de cœur de PROCESS contre le modèle de rayonnement publié de SPARC.

Calcul à la main (aucune simulation). Lancer avec l'environnement PROCESS (pour lire ses tables Lz) :
    .venv-process/bin/python -I pistes/tokamak/calculs/a02c_sparc_portee/rayonnement_coeur.py

Sources :
- Creely et al. 2020, § 4 (doi:10.1017/S0022377820001257) : « Radiated power is taken to be the sum of
  bremsstrahlung and impurity radiation calculated with the average ion model » ; 6 % He, W ≈ 1,5e-5, impureté
  groupée Z = 8 ; Zeff 1,5, fraction D-T 0,85 ; le calcul complet équivaut à peu près à « multiplying the calculated
  bremsstrahlung power by 2.25 » ; aucun synchrotron mentionné ; P_loss sans le rayonnement. Tableau 2 : ⟨ne⟩ 3,1e20,
  ⟨T⟩ 7,3 keV (volumique), ν_T 2,5, P_RF 11,1, P_ohm 1,7, Pfus 140 MW. ν_ne 1,43 (A-02c, relecture du § 4, [à vérifier]).
- PROCESS v3.4.2 : tables Lz ADAS (`process/data/lz_non_corona_14_elements/*_lz_tau.dat`, « infinite confinement »),
  intégration de `impurity_radiation.py` (moyenne volumique = 2 ∫ p ρ dρ, cœur = ρ < 0,75).
- Valeurs de contrôle PROCESS : test local non versionné de `campagnes/060_sparc_piedestal/ctrl_an33_q3_44`
  (= `060/resultats.csv` au bit près : Prad 14,1746, cœur soustrait 9,8859 MW) ; MFILE : synchrotron 2,3366 MW,
  bord 4,2887 MW.
- Bremsstrahlung indépendant : formule du NRL Plasma Formulary, P_br = 1,69e-38 Zeff ne² √Te[eV] W/m³ (de mémoire,
  [à vérifier]).
"""
from pathlib import Path
import numpy as np
from importlib import resources
from process.models.physics.impurity_radiation import read_impurity_file

V = 21.12295294244969          # m³, PROCESS (060/resultats.csv, V_m3)
RHO = np.linspace(0, 1, 2001)
ESPECES = {"H": 0.835268798233449683, "He": 0.06, "O": 0.0055, "W": 1.5e-5}   # f_nd PROCESS (MFILE ctrl)
Z = {"H": 1, "He": 2, "O": 8}

def lire_lz(nom):
    d = resources.files("process") / "data/lz_non_corona_14_elements" / f"{nom:_<2}_lz_tau.dat"
    te = lz = None
    for h in read_impurity_file(d):
        if "Te[eV]" in h.content: te = np.asarray(h.data, float)
        if "infinite confinement" in h.content: lz = np.asarray(h.data, float)
    return te / 1e3, lz

LZ = {k: lire_lz(k) for k in ESPECES}

def lz(nom, t):
    te, l = LZ[nom]
    t = np.clip(t, te[0], te[-1])
    return np.exp(np.interp(np.log(t), np.log(te), np.log(l)))

def moy(p, masque=None):
    """Moyenne volumique à la PROCESS : 2 ∫ p ρ dρ (option : ρ < 0,75)."""
    q = p * RHO * (1.0 if masque is None else masque)
    return 2 * np.trapezoid(q, RHO)

def profils(n_moy, t_moy, an, at):
    n = n_moy * (1 + an) * (1 - RHO**2) ** an
    t = t_moy * (1 + at) * (1 - RHO**2) ** at
    return n, np.maximum(t, 1e-3)

def bilan(titre, n, t, f=ESPECES, zeff=None):
    coeur = (RHO < 0.75).astype(float)
    print(f"\n== {titre}")
    tot = tot_c = 0.0
    for k, fk in f.items():
        p = fk * n * n * lz(k, t)
        a, c = moy(p) * V / 1e6, moy(p, coeur) * V / 1e6
        tot += a; tot_c += c
        print(f"  {k:2s} f={fk:.3g} : total {a:7.3f} MW, cœur (ρ<0,75) {c:7.3f} MW")
    print(f"  impuretés+brems (tables ADAS) : total {tot:.3f} MW, cœur {tot_c:.3f} MW, bord {tot-tot_c:.3f} MW")
    if zeff is None:
        zeff = sum(f[k] * Z[k] ** 2 for k in Z) / sum(f[k] * Z[k] for k in Z)
    pbr = 1.69e-38 * zeff * n * n * np.sqrt(t * 1e3)
    br, br_c = moy(pbr) * V / 1e6, moy(pbr, coeur) * V / 1e6
    print(f"  bremsstrahlung NRL (Zeff {zeff:.3f}) : total {br:.3f} MW, cœur {br_c:.3f} MW ; ×2,25 = {2.25*br:.3f} MW")
    return tot, tot_c, br, br_c

print("Partie 1 — contrôle : profils paraboliques de ctrl_an33_q3_44 (⟨ne⟩ 3,1e20, ⟨Te⟩ 6,4746 keV, αn 0,33, αT 1,5)")
n, t = profils(3.1e20, 6.474596692603707, 0.33, 1.5)
tot, tot_c, br, br_c = bilan("PROCESS ctrl (f_nd du MFILE, sans W pour Zeff)", n, t)
sync = 2.33655760715510707
print(f"  reconstitution : cœur soustrait = {tot_c:.3f} + synchrotron {sync:.3f} = {tot_c+sync:.3f} MW (PROCESS 9,886) ;"
      f" total = {tot+sync:.3f} MW (PROCESS 14,175)")
print(f"  part de la raie du W et de O dans le cœur : voir lignes W et O ci-dessus")
ctrl = (tot, tot_c, br, br_c)

print("\nPartie 2 — conditions publiées (⟨T⟩ 7,3 keV vol., αT 1,5 ; ⟨ne⟩ 3,1e20) avec le modèle publié (2,25 × brems, Zeff 1,5)")
res = {}
for an in (0.33, 0.43):
    n, t = profils(3.1e20, 7.3, an, 1.5)
    res[an] = bilan(f"publié, αn {an}", n, t, zeff=1.5)

print("\nPartie 3 — budget publié reconstitué (fiches/sparc_0D.md) : P_heat 40,82 MW ; P_sep 28,96 MW ; W/τE (⟨n⟩⟨T⟩) 27,44 MW")
for an, (tot, tot_c, br, br_c) in res.items():
    prad = 2.25 * br
    print(f"  αn {an} : Prad publié-modèle (2,25 × brems) {prad:.2f} MW ; P_heat − Prad = {40.82-prad:.2f} MW"
          f" (P_sep publié 28,96 ; W/τE 27,44) ; tables ADAS mêmes profils : {tot:.2f} MW")
print(f"  PROCESS ctrl soustrait {ctrl[1]+sync:.2f} MW (cœur ρ<0,75 + synchrotron) sur {ctrl[0]+sync:.2f} MW rayonnés ;"
      f" le modèle publié soustrairait tout le rayonnement (sans synchrotron).")

print("\nPartie 4 — énergie stockée : W publié impliqué = τE × (P_heat − Prad modèle publié), contre W de PROCESS")
E = 1.602176634e-16
W_proc, tauE_proc, Ploss_proc = 22754570.1004, 0.8833351828365054, 25.759836744340465   # MFILE ctrl (= 060 csv)
ni_proc, ftn = 2.792429774523693e20, 1.174911660777                                      # MFILE ctrl
print(f"  PROCESS ctrl : W {W_proc/1e6:.3f} MJ = τE {tauE_proc:.4f} s × P_loss {Ploss_proc:.3f} MW "
      f"({tauE_proc*Ploss_proc:.3f}) ; ⟨Te⟩_n/⟨Te⟩ = {ftn:.4f} → ⟨Te⟩_n {6.474596692603707*ftn:.3f} keV")
for an, (tot, tot_c, br, br_c) in res.items():
    pl = 40.82 - 2.25 * br
    w = 0.77 * pl
    tplat = w * 1e6 / (1.5 * (3.1e20 + ni_proc) * E * V)
    print(f"  αn {an} : P_loss {pl:.2f} MW → W publié impliqué {w:.2f} MJ ; PROCESS/publié = {W_proc/1e6/w:.4f} ;"
          f" T « plat » W/(1,5 (ne+ni) V) = {tplat:.2f} keV (publié 7,3)")
