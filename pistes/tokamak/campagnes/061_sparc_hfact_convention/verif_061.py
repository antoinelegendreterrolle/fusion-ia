"""A-02e : interpolation linéaire, dans resultats.csv de 061, du hfact qui redonne
Pfus 140 MW et Q 11 (Creely 2020) pour alphan 0,33 et 0,43, et comparaison à la
prédiction de calculs/a02d_convention_popcon/conventions_q.txt (1,082 et 1,057).
Usage : python -I verif_061.py  (depuis n'importe où)."""
import csv, os
ici = os.path.dirname(os.path.abspath(__file__))
lignes = list(csv.DictReader(open(os.path.join(ici, "resultats.csv"))))
f = lambda r, k: float(r[k])
pred = {"an33": 1.082, "an43": 1.057}
pred_T = {"an33": 7.300, "an43": 6.920}  # <T> prédit à Pfus 140 MW (conventions_q.txt)
ctrl057 = {"an33": 112.99235490751973, "an43": 120.81794223145558}  # 057 an33_q3_44 / an43_q3_44

def croisement(pts, kx, ky, cible):
    for a, b in zip(pts, pts[1:]):
        ya, yb = f(a, ky), f(b, ky)
        if (ya - cible) * (yb - cible) <= 0:
            t = (cible - ya) / (yb - ya)
            return t, a, b
    return None

for fam in ("an33", "an43"):
    pts = sorted([r for r in lignes if r["nom"].startswith(fam + "_h") and "fni" not in r["nom"]
                  and r["statut"] == "ok"], key=lambda r: f(r, "H"))
    ko = [r["nom"] for r in lignes if r["nom"].startswith(fam) and r["statut"] != "ok"]
    print(f"== {fam} : {len(pts)} points ok (hfact {f(pts[0],'H')}-{f(pts[-1],'H')}), échecs : {ko}")
    h0 = pts[0]
    print(f"  contrôle hfact 1,00 : Pfus {f(h0,'Pfus_MW'):.4f} MW, 057 {ctrl057[fam]:.4f} MW, écart {f(h0,'Pfus_MW')-ctrl057[fam]:.2e}")
    for r in pts:
        print(f"  hfact {f(r,'H'):.3f} : Pfus {f(r,'Pfus_MW'):7.2f} Q {f(r,'Q'):6.3f} Pinj {f(r,'Pinj_MW'):6.3f} "
              f"Pohm {f(r,'Pohm_MW'):5.3f} <Te> {f(r,'Te_keV'):5.3f} tauE {f(r,'tauE_s'):.4f} W {f(r,'W_J')/1e6:6.2f} MJ fBS {f(r,'fBS'):.4f}")
    for ky, cible in (("Pfus_MW", 140.0), ("Q", 11.0)):
        t, a, b = croisement(pts, "H", ky, cible)
        h = f(a, "H") + t * (f(b, "H") - f(a, "H"))
        interp = lambda k: f(a, k) + t * (f(b, k) - f(a, k))
        print(f"  {ky} = {cible} : hfact {h:.4f} (entre {f(a,'H')} et {f(b,'H')}) ; prédit {pred[fam]} ; écart {h-pred[fam]:+.4f}"
              f" ; |écart| < 0,02 : {abs(h-pred[fam]) < 0.02}")
        print(f"     au croisement : Pfus {interp('Pfus_MW'):.2f} Q {interp('Q'):.3f} Pinj {interp('Pinj_MW'):.3f} "
              f"Pohm {interp('Pohm_MW'):.3f} Pinj+Pohm {interp('Pinj_MW')+interp('Pohm_MW'):.3f} <Te> {interp('Te_keV'):.3f}"
              f" (prédit {pred_T[fam]}, {100*(interp('Te_keV')/pred_T[fam]-1):+.2f} %) fBS {interp('fBS'):.4f}")
    # sensibilité locale
    a, b = pts[0], pts[-1]
    print(f"  d ln Pfus / d ln hfact (1,00 -> {f(b,'H')}) : {( (f(b,'Pfus_MW')/f(a,'Pfus_MW')) ** (1) ):.4f} rapport ; "
          f"exposant {__import__('math').log(f(b,'Pfus_MW')/f(a,'Pfus_MW'))/__import__('math').log(f(b,'H')/f(a,'H')):.3f}")

print("== variantes fni 0,25 (CD ajoutée : surestiment Pfus, cf. 060) ==")
for r in lignes:
    if "fni" in r["nom"]:
        base = next((x for x in lignes if x["nom"] == r["nom"].replace("_fni25", "")), None)
        cmp = f" ; fni 0,2 : Pfus {f(base,'Pfus_MW'):.2f} ({100*(f(r,'Pfus_MW')/f(base,'Pfus_MW')-1):+.2f} %)" if base and base["statut"] == "ok" else " ; fni 0,2 : échec"
        print(f"  {r['nom']} : Pfus {f(r,'Pfus_MW'):.2f} Q {f(r,'Q'):.3f} Pinj {f(r,'Pinj_MW'):.3f} fBS {f(r,'fBS'):.4f}{cmp}")

# Part de l'écart due au biais connu du modèle à la main (A-02d : Q à la main / Q PROCESS
# à hfact 1 = -5,6 % (an33) et -6,4 % (an43), conventions_q.txt) : à exposant local p de
# Pfus en hfact, ce biais décale le hfact prédit d'un facteur (1 - biais)^(1/p).
import math
print("== correction du biais du modèle à la main ==")
for fam, biais, p in (("an33", 0.056, 3.305), ("an43", 0.064, 3.547)):
    corr = pred[fam] * (1 - biais) ** (1 / p)
    print(f"  {fam} : prédit {pred[fam]} -> corrigé {corr:.4f} (exposant {p})")
