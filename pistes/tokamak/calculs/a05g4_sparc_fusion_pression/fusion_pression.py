"""A-05g4 : SPARC, fusion par unité de pression.

Question : à <ne> 3,1e20 et <T> 7,3 keV, quels piquages de densité et de température redonnent Pfus 140 MW ?
Combien de fusion chaque jeu de profils (POPCON publié, base PROCESS, PROCESS 057, TRANSP de Rodriguez-Fernandez
2020) produit-il par unité de pression thermique au carré ?

Calcul à la main, aucune simulation. Lancer depuis la racine du dépôt :
    python3 -I pistes/tokamak/calculs/a05g4_sparc_fusion_pression/fusion_pression.py > .../fusion_pression.txt

Sources :
- Creely et al. 2020 (doi:10.1017/S0022377820001257), tableau 2 et § 4, avec Body, Hasse & Creely 2023
  (arXiv:2311.05016) : <ne> 3,1e20, <ni> 2,7e20, <Te> = <Ti> 7,3 keV volumiques, nu_Te 2,5, nu_ni 1,33, nu_ne 1,43,
  n_DT/ne 0,85, profils paraboliques, Pfus 140 MW (relevés de `../a02d_convention_popcon/conventions_q.py`).
- V = 21,123 m3 : volume PROCESS (campagnes 031/057).
- Base PROCESS `references/sparc_IN.DAT` : alphan 0,53, alphat 1,5 ; composition reconstruite en A-05g2 (n_DT/ne
  0,8353, ni/ne 0,9008 : `../a05g2_sparc_tau_e/decomposition.txt`).
- PROCESS : `campagnes/057_sparc_piquage_publie/resultats.csv` (Pfus, <Te> volumique, V, W).
- TRANSP + TGLF (Rodriguez-Fernandez et al. 2020, doi:10.1017/S0022377820001075) : profils Te, Ti, ne de la fig. 3(b)
  numérisés en A-11c (`torax/a11c_sparc_rf2020/rf2020_courbes.json`), n_DT/ne 0,85 (§ 3.1.3) ; Pfus ≈ 108,5 MW
  déduite du § 3.3 (`torax/a11c_sparc_rf2020/tableau.md`). Profils pris au sommet d'un cycle de dents de scie.
  Hypothèse : élément de volume proportionnel à rho drho (rho de la figure pris comme rayon normalisé) ; ni/ne 0,871.
- <sigma v> D-T : Bosch & Hale 1992 (coefficients de `../a02c_sparc_portee/fusion_piquage.py`, [à vérifier],
  contrôlés contre PROCESS à 1e-5 près sur des rapports). E_fus 17,59 MeV [à vérifier].
Pression thermique : p = ne Te + ni Ti (Ti = Te sauf TRANSP), moyenne volumique <p> ; on donne aussi la
« pression des moyennes » (<ne> + <ni>) <T>, convention du W publié (A-02d).
Indicateur : Phi = Pfus / (<p>^2 V), en MW m^-3 MPa^-2 (Pfus ∝ <p>^2 <sigma v / T^2> à profils plats).
"""
import csv
import json
from pathlib import Path
import numpy as np

ICI = Path(__file__).resolve().parent
PISTE = ICI.parents[1]
KEV = 1.602176634e-16
E_FUS = 17.59e3 * KEV
V = 21.12295294244969
NE, NI, FDT = 3.1e20, 2.7e20, 0.85

N = 20000
rho = (np.arange(N) + 0.5) / N
wv = 2 * rho / N


def sigv_dt(T):
    BG, mrc2 = 34.3827, 1124656.0
    C = [1.17302e-9, 1.51361e-2, 7.51886e-2, 4.60643e-3, 1.35e-2, -1.0675e-4, 1.366e-5]
    th = T / (1 - T * (C[1] + T * (C[3] + T * C[5])) / (1 + T * (C[2] + T * (C[4] + T * C[6]))))
    xi = (BG**2 / (4 * th)) ** (1 / 3)
    return C[0] * th * np.sqrt(xi / (mrc2 * T**3)) * np.exp(-3 * xi) * 1e-6


def prof(moy, nu):
    return moy * nu * (1 - rho**2) ** (nu - 1)


def bilan(ne, ni, te, ti, ndt, lab="", pfus_ref=None):
    """ne, ni, ndt en m-3 ; te, ti en keV (tableaux sur rho)."""
    te, ti = np.maximum(te, 1e-3), np.maximum(ti, 1e-3)
    pf = np.sum(wv * (ndt / 2) ** 2 * sigv_dt(ti) * E_FUS) * V / 1e6
    p = np.sum(wv * (ne * te + ni * ti)) * KEV / 1e6            # MPa
    nem, nim, tem, tim = (np.sum(wv * x) for x in (ne, ni, te, ti))
    p_moy = (nem * tem + nim * tim) * KEV / 1e6
    t_pond = np.sum(wv * ne * te) / nem
    d = dict(lab=lab, Pfus=pf, p=p, p_moy=p_moy, Phi=pf / (p**2 * V), Te=tem, Tpond=t_pond, ne=nem,
             nu_T=te[0] / tem, nu_ne=ne[0] / nem, c=p / p_moy)
    if pfus_ref is not None:
        d["Phi_ref"] = pfus_ref / (p**2 * V)
    return d


def ligne(d):
    s = (f"  {d['lab']:52s} Pfus {d['Pfus']:7.2f} MW | <p> {d['p']:.4f} MPa (moyennes {d['p_moy']:.4f}, x{d['c']:.3f}) | "
         f"Phi {d['Phi']:.4f} | <Te> {d['Te']:.3f} keV (pondéré {d['Tpond']:.3f}) | nu_T {d['nu_T']:.2f}, nu_ne {d['nu_ne']:.2f}")
    if "Phi_ref" in d:
        s += f" | Phi avec Pfus publiée/PROCESS {d['Phi_ref']:.4f}"
    return s


def popcon(T=7.3, nu_ne=1.43, nu_ni=1.33, nu_T=2.5, fdt=FDT, ni_moy=NI, lab=""):
    ne, ni = prof(NE, nu_ne), prof(ni_moy, nu_ni)
    t = prof(T, nu_T)
    return bilan(ne, ni, t, t, ni * fdt * NE / ni_moy, lab)


print(f"Contrôle : sigv(10 keV) = {sigv_dt(np.array(10.0)):.4e} m3/s ; V = {V:.3f} m3\n")
print("1) Point publié (POPCON, profils paraboliques, <ne> 3,1e20, <T> 7,3 keV volumique)")
pub = popcon(lab="nu_ne 1,43, nu_ni 1,33, nu_T 2,5, n_DT/ne 0,85")
pub["Phi_ref"] = 140 / (pub["p"] ** 2 * V)
print(ligne(pub))
print(ligne(popcon(fdt=NI / NE, lab="idem, n_DT = ni (borne, = profils_piedestal 157,4)")))
print(ligne(popcon(T=7.3, nu_ne=1.33, nu_ni=1.33, lab="nu 1,33 pour ne et ni")))
print(f"  -> Pfus calculée / publiée = {pub['Pfus']/140:.4f} (Pfus publiée 140 MW : Phi {pub['Phi_ref']:.4f})")

print("\n2) Base PROCESS (alphan 0,53, alphat 1,5 : nu 1,53 / 2,5), composition A-05g2 (n_DT/ne 0,8353, ni/ne 0,9008)")
FDT_B, FI_B = 0.8353, 0.9008
def base(T, an=0.53, lab=""):
    ne = prof(NE, 1 + an); t = prof(T, 2.5)
    return bilan(ne, FI_B * ne, t, t, FDT_B * ne, lab)
b73 = base(7.3, lab="<T> 7,3 keV volumique")
print(ligne(b73))
# <T> pondéré 7,3 keV : contrôle de A-05g2 (108,31 MW attendus)
k = 7.3 / b73["Tpond"]
print(ligne(base(7.3 * k, lab="<T> pondéré 7,3 keV (contrôle A-05g2 : 108,31 MW)")))

print("\n3) PROCESS, campagne 057 (q95 3,44, Ip 8,705 MA, hfact 1, rr 1,0) : Pfus et <Te> de PROCESS, profils de la base")
rows = {r["nom"]: r for r in csv.DictReader(open(PISTE / "campagnes/057_sparc_piquage_publie/resultats.csv"))}
proc = {}
for an in (0.33, 0.43, 0.53):
    r = rows[f"an{int(round(an*100))}_q3_44"]
    T, ne_m, vol = float(r["Te_keV"]), float(r["ne_m3"]), float(r["V_m3"])
    ne = prof(ne_m, 1 + an); t = prof(T, 2.5)
    d = bilan(ne, FI_B * ne, t, t, FDT_B * ne, f"057 an{int(round(an*100))}_q3_44 (alphan {an:.2f})",
              pfus_ref=float(r["Pfus_MW"]))
    d["W_ctrl"] = 1.5 * d["p"] * 1e6 * vol / 1e6, float(r["W_J"]) / 1e6
    proc[an] = d
    print(ligne(d) + f" | W modèle {d['W_ctrl'][0]:.3f} MJ / PROCESS {d['W_ctrl'][1]:.3f} MJ")

print("\n4) TRANSP + TGLF (Rodriguez-Fernandez 2020, fig. 3(b) numérisée en A-11c), n_DT/ne 0,85, ni/ne 0,871")
fig = json.load(open(PISTE / "torax/a11c_sparc_rf2020/rf2020_courbes.json"))["fig3b"]["courbes"]
def courbe(nom, i=0):
    c = [c for c in fig if c["nom"] == nom][i]
    r, y, e = map(np.array, (c["rho"], c["y"], c["epaisseur"]))
    ok = e < 0.5
    return np.interp(rho, r[ok], y[ok])
ne_t = courbe("ne") * 1e20; ti_t = courbe("Ti")
for i in (0, 1):
    te_t = courbe("Te", i)
    d = bilan(ne_t, 0.871 * ne_t, te_t, ti_t, 0.85 * ne_t, f"fig. 3(b), courbe Te n°{i+1}", pfus_ref=108.5)
    print(ligne(d) + f" | <Ti> {np.sum(wv*ti_t):.3f} keV, nu_Ti {ti_t[0]/np.sum(wv*ti_t):.2f}")
    if i == 0:
        tr = d
print("  Décomposition de l'écart de Phi TRANSP / POPCON (profils de la courbe n°1) :")
te_t = courbe("Te", 0)
etapes = [("TRANSP (Ti de la figure)", bilan(ne_t, 0.871 * ne_t, te_t, ti_t, 0.85 * ne_t)),
          ("TRANSP avec Ti = Te", bilan(ne_t, 0.871 * ne_t, te_t, te_t, 0.85 * ne_t))]
nem, tem = np.sum(wv * ne_t), np.sum(wv * te_t)
nu_n, nu_t = ne_t[0] / nem, te_t[0] / tem
etapes.append((f"paraboliques aux moyennes et nu de TRANSP (nu_n {nu_n:.2f}, nu_T {nu_t:.2f}), Ti = Te",
               bilan(prof(nem, nu_n), 0.871 * prof(nem, nu_n), prof(tem, nu_t), prof(tem, nu_t), 0.85 * prof(nem, nu_n))))
etapes.append(("paraboliques, nu POPCON (1,43 / 1,33 / 2,5), moyennes TRANSP",
               bilan(prof(nem, 1.43), 0.871 * prof(nem, 1.33), prof(tem, 2.5), prof(tem, 2.5), 0.85 * prof(nem, 1.33))))
etapes.append(("POPCON publié recalculé (<T> 7,3, <ne> 3,1e20)", pub))
for lab, d in etapes:
    print(f"    {lab:78s} Phi {d['Phi']:.4f} ({100*(d['Phi']/etapes[0][1]['Phi']-1):+6.1f} % / TRANSP), Pfus {d['Pfus']:.2f} MW, <p> {d['p']:.4f} MPa")
print("  publié (tableau 3) : <Te> 8,2, <Ti> 7,8 keV ; nu_Te 2,7, nu_Ti 2,5, nu_ne 1,3 ; Pfus ≈ 108,5 MW (A-11c)")

print("\n5) Quel piquage redonne Pfus 140 MW à <ne> 3,1e20 et <T> 7,3 keV ? (Pfus calculée, sans calage)")
def chercher(f, a, b, cible=140.0):
    fa = f(a) - cible
    if fa * (f(b) - cible) > 0:
        return None
    for _ in range(60):
        m = 0.5 * (a + b)
        if (f(m) - cible) * fa > 0: a, fa = m, f(m) - cible
        else: b = m
    return 0.5 * (a + b)
cas = [("nu_T (nu_ne 1,43, nu_ni 1,33, <T> volumique)", lambda x: popcon(nu_T=x)["Pfus"], 1.01, 4.0),
       ("nu_ni = nu_ne - 0,1 (nu_T 2,5, <T> volumique)", lambda x: popcon(nu_ne=x + 0.1, nu_ni=x)["Pfus"], 1.01, 2.5)]
for lab, f, a, b in cas:
    x = chercher(f, a, b)
    print(f"  {lab:52s} : {'aucune racine' if x is None else f'{x:.3f}'}")
def popcon_pond(x, **kw):
    """<T> pondéré en densité fixé à 7,3 keV (lecture « pondérée » d'avant la relecture de la PR #2)."""
    d = popcon(T=7.3, **kw)
    return popcon(T=7.3 * 7.3 / d["Tpond"], **kw)
for lab, f, a, b in [("nu_T, <T> pondéré 7,3 keV (nu publiés pour n)", lambda x: popcon_pond(0, nu_T=x)["Pfus"], 1.01, 4.0),
                     ("nu_ni = nu_ne - 0,1, <T> pondéré 7,3 keV", lambda x: popcon_pond(0, nu_ne=x + 0.1, nu_ni=x)["Pfus"], 1.01, 2.5)]:
    x = chercher(f, a, b)
    print(f"  {lab:52s} : {'aucune racine' if x is None else f'{x:.3f}'}")
d = popcon_pond(0)
xs = np.linspace(1.01, 4.0, 300)
pm = [popcon_pond(0, nu_T=x)["Pfus"] for x in xs]
print(f"  (nu_T de 1,01 à 4,0 à <T> pondéré 7,3 keV : Pfus maximale {max(pm):.2f} MW à nu_T {xs[int(np.argmax(pm))]:.2f})")
print(f"  (à nu publiés et <T> pondéré 7,3 keV : <T> volumique {d['Te']:.3f} keV, Pfus {d['Pfus']:.2f} MW)")

print("\n6) Même question avec la composition de la base PROCESS (n_DT/ne 0,8353, nu_ne = nu_ni) à <T> 7,3 keV volumique")
def base_nu(nu_n, nu_T=2.5, T=7.3):
    ne = prof(NE, nu_n); t = prof(T, nu_T)
    return bilan(ne, FI_B * ne, t, t, FDT_B * ne)["Pfus"]
for lab, f in [("nu_T à nu_n 1,33", lambda x: base_nu(1.33, x)), ("nu_T à nu_n 1,43", lambda x: base_nu(1.43, x)),
               ("nu_n à nu_T 2,5", lambda x: base_nu(x))]:
    x = chercher(f, 1.01, 4.0)
    print(f"  {lab:52s} : {'aucune racine' if x is None else f'{x:.3f}'}")

print("\n7) Synthèse : Phi = Pfus/(<p>^2 V) (MW m^-3 MPa^-2), rapporté au point publié (Pfus 140 MW)")
ref = pub["Phi_ref"]
lst = [("publié POPCON (Pfus 140 MW)", pub["Phi_ref"]), ("POPCON recalculé (Bosch-Hale)", pub["Phi"]),
       ("base PROCESS à 7,3 keV vol. (modèle)", b73["Phi"])]
lst += [(f"PROCESS 057 alphan {an:.2f}", proc[an]["Phi_ref"]) for an in (0.33, 0.43, 0.53)]
lst += [("TRANSP fig. 3(b), Pfus publiée 108,5 MW", tr["Phi_ref"]), ("TRANSP fig. 3(b), Pfus recalculée", tr["Phi"])]
for lab, v in lst:
    print(f"  {lab:42s} Phi {v:.4f}  ({100*(v/ref-1):+6.1f} %)")
print("  Pfus à pression égale à celle du point publié (<p> {:.4f} MPa) : ".format(pub["p"])
      + " ; ".join(f"{lab} {v*pub['p']**2*V:.1f} MW" for lab, v in lst[3:6]))
