"""A-05i11, campagne 058 : lecture de resultats.csv et resultats.jsonl (pas une simulation).
1) Controles : ref, c7, p7_dn2_00, d_dn2_q2_00 contre 056.
2) Pour chaque point : R0, B0, capex, ecart a c7 et a d_dn2_q2_00, q95 effectif, betaN, marges des
   contraintes candidates au relais (beta, densite, tau_alpha/tau_E, Psep B/qAR, TF), bornes atteintes.
3) Coherence chaine b_ / departs paralleles pb_.
Lancer : python3 -I verif_058.py"""
import csv
import json
from pathlib import Path

ICI = Path(__file__).resolve().parent
r = {x["nom"]: x for x in csv.DictReader(open(ICI / "resultats.csv"))}
j = {d["nom"]: d for d in map(json.loads, open(ICI / "resultats.jsonl"))}
r56 = {x["nom"]: x for x in csv.DictReader(open(ICI.parent / "056_figure7_densite_q95" / "resultats.csv"))}
g = lambda x, c: float(x[c])
ORDRE = ["ref", "c7", "p7_dn2_00", "d_dn2_q2_00", "b_bn3_25", "b_bn3_5", "b_bn3_75", "b_bn4_0",
         "pb_bn3_5", "pb_bn4_0", "n_dn2_bn3_5", "n_dn2_bn4_0", "k_c7_bn3_5", "k_c7_bn4_0"]

print("1) Controles 058 vs 056 (R0, capex) :")
for n in ["ref", "c7", "p7_dn2_00", "d_dn2_q2_00"]:
    a, b = r[n], r56[n]
    print(f"   {n:12s} R0 {g(a,'R0_m'):.6f} / {g(b,'R0_m'):.6f} ; capex {g(a,'capex_MUSD1990'):.4f} / "
          f"{g(b,'capex_MUSD1990'):.4f} ; ecart {g(a,'capex_MUSD1990')/g(b,'capex_MUSD1990')-1:+.4%}")


def marge(n, nom):
    for c in j[n]["contraintes"]:
        if c["nom"] == nom:
            return c["marge"]
    return float("nan")


c7 = g(r["c7"], "capex_MUSD1990")
d0 = g(r["d_dn2_q2_00"], "capex_MUSD1990")
p0 = g(r["p7_dn2_00"], "capex_MUSD1990")
CANDIDATES = [("beta", "⟨β⟩ upper limit"), ("ne", "Electron density upper limit (nₑ<)"),
              ("ta/tE", "Alpha to energy confinement ratio (τ α/τₑ) lower limit"),
              ("PsepB", "(PₛₑₚBₜ / q₉₅AR₀) upper limit")]
print(f"2) Points (c7 = {c7:.2f} ; d_dn2_q2_00 = {d0:.2f} ; p7_dn2_00 = {p0:.2f})")
print("   nom           fais beta_max R0     B0     Ip     capex    vs_c7    vs_d0   q95eff  betaN  "
      + "  ".join(f"m_{k:6s}" for k, _ in CANDIDATES) + "  Pfus   Q     ne/1e20 Te   qdiv  bornes")
for n in ORDRE:
    x = r[n]
    bm = j[n]["params"].get("beta_norm_max", 3.0)
    q = j[n]["solution"].get("q95", float("nan"))
    b = [y for y in x["bornes_atteintes"].split(" | ") if y and y != "hfact (max)"]
    ms = "  ".join(f"{marge(n, c):8.1e}" for _, c in CANDIDATES)
    print(f"   {n:13s} {x['faisable'][:1]}  {bm:4.2f}   {g(x,'R0_m'):.4f} {g(x,'B0_T'):.3f} {g(x,'Ip_MA'):6.3f} "
          f"{g(x,'capex_MUSD1990'):8.2f} {g(x,'capex_MUSD1990')/c7-1:+7.2%} {g(x,'capex_MUSD1990')/d0-1:+7.2%}  "
          f"{q:.4f}  {g(x,'betaN'):.3f}  {ms}  {g(x,'Pfus_MW'):6.1f} {g(x,'Q'):5.2f} {g(x,'ne_m3')/1e20:.4f} "
          f"{g(x,'Te_keV'):5.2f} {g(x,'q_div_MW_m2'):5.2f} {', '.join(b)}")

print("3) Chaine b_ contre departs paralleles pb_ (meme beta_norm_max) :")
for bb, pb in [("b_bn3_5", "pb_bn3_5"), ("b_bn4_0", "pb_bn4_0")]:
    print(f"   {bb} {g(r[bb],'capex_MUSD1990'):.2f} / {pb} {g(r[pb],'capex_MUSD1990'):.2f} : "
          f"{g(r[pb],'capex_MUSD1990')/g(r[bb],'capex_MUSD1990')-1:+.3%}")
print("4) Contraintes saturees (|marge|<1e-3) qui changent d'un point a l'autre :")
toutes = {}
for n in ORDRE:
    toutes[n] = {c["nom"] for c in j[n]["contraintes"] if abs(c["marge"]) < 1e-3}
commun = set.intersection(*toutes.values())
for n in ORDRE:
    print(f"   {n:13s} +{sorted(toutes[n]-commun)}")
print("   communes a tous :", sorted(commun))
