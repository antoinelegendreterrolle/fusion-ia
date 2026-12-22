"""A-02c : fusion D-T par unite de densite au carre selon le piquage de densite (profils paraboliques).

Profils PROCESS sans piedestal : n(rho) = n0 (1 - rho^2)^alphan, T(rho) = T0 (1 - rho^2)^alphat,
element de volume proportionnel a rho drho ; <x> = moyenne volumique.
<sigma v>_DT : Bosch & Hale, Nucl. Fusion 32 (1992) 611, doi:10.1088/0029-5515/32/4/I07
(coefficients recopies de memoire : [a verifier] ; controle : ~1,1e-22 m3/s a 10 keV, et comparaison a PROCESS ci-dessous).
Controle principal : rapports de Pfus entre configurations de la campagne 057 (memes <ne>, V, Ip) a comparer
aux rapports calcules ici avec les <Te> volumiques de PROCESS.
"""
import csv, sys
from pathlib import Path
import numpy as np

def sigv_dt(T):  # T en keV -> m3/s
    BG, mrc2 = 34.3827, 1124656.0
    C = [1.17302e-9, 1.51361e-2, 7.51886e-2, 4.60643e-3, 1.35e-2, -1.0675e-4, 1.366e-5]
    th = T / (1 - T * (C[1] + T * (C[3] + T * C[5])) / (1 + T * (C[2] + T * (C[4] + T * C[6]))))
    xi = (BG**2 / (4 * th)) ** (1 / 3)
    return C[0] * th * np.sqrt(xi / (mrc2 * T**3)) * np.exp(-3 * xi) * 1e-6

rho = np.linspace(0, 1, 20001)[:-1] + 0.5 / 20000
w = 2 * rho / 20000  # poids du volume (somme = 1)

def facteur(an, at, Tmoy):
    """<n^2 sigv(T)> / (<n>^2) pour <n> = 1 et <T> = Tmoy (keV)."""
    n = (1 + an) * (1 - rho**2) ** an
    T = Tmoy * (1 + at) * (1 - rho**2) ** at
    return np.sum(w * n**2 * sigv_dt(T))

print(f"controle Bosch-Hale : sigv(10 keV) = {sigv_dt(np.array(10.0)):.4e} m3/s")
at = 1.5
print("\n1) A <n> et <T> fixes (7,3 keV et 6,25 keV volumiques) : effet du seul piquage de densite")
for T in (6.2524, 7.3):
    f53 = facteur(0.53, at, T)
    for an in (0.33, 0.43, 0.53):
        print(f"   <T> {T:6.4f} keV, alphan {an:.2f} : facteur/facteur(0,53) = {facteur(an, at, T)/f53:.4f}")
print("   loi simple (1+an)^2/(1+2an) (sigv independant de T) : "
      + ", ".join(f"{an}: {((1+an)**2/(1+2*an))/((1.53)**2/2.06):.4f}" for an in (0.33, 0.43)))

camp = Path(__file__).resolve().parents[2] / "campagnes/057_sparc_piquage_publie/resultats.csv"
if camp.exists():
    rows = {r["nom"]: r for r in csv.DictReader(open(camp))}
    print("\n2) Controle contre PROCESS (campagne 057) : Pfus(an)/Pfus(0,53) au meme q95, <Te> de PROCESS")
    for q in ("3_44", "3_4", "3_3"):
        r0 = rows.get(f"an53_q{q}")
        if not r0: continue
        for an in (0.33, 0.43):
            r = rows.get(f"an{int(an*100)}_q{q}")
            if not r: continue
            proc = float(r["Pfus_MW"]) / float(r0["Pfus_MW"])
            mod = facteur(an, at, float(r["Te_keV"])) / facteur(0.53, at, float(r0["Te_keV"]))
            piq = facteur(an, at, float(r0["Te_keV"])) / facteur(0.53, at, float(r0["Te_keV"]))
            print(f"   q95 {q} alphan {an:.2f} : PROCESS {proc:.4f} ; modele {mod:.4f} (ecart {100*(mod/proc-1):+.2f} %) "
                  f"= piquage {piq:.4f} x temperature {mod/piq:.4f}")
else:
    print("\n(campagne 057 pas encore calculee : controle contre PROCESS non fait)")
