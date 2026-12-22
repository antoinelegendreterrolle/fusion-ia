"""A-05i12, campagne 059 : lecture de resultats.csv et resultats.jsonl (pas une simulation).
1) Controles : ref, c7, p7_dn2_00, d_dn2_q2_00 contre 056 ; u_bn3_60 contre d_dn2_q2_00 ; k_c7_bn5_00 contre c7.
2) Pour chaque point : beta_norm_max applique, R0, capex, ecarts, q95 effectif, betaN (total, thermique
   si disponible), marges des contraintes candidates, bornes atteintes.
3) Contraintes saturees propres a chaque point.
Lancer : python3 -I verif_059.py"""
import csv
import json
from pathlib import Path

ICI = Path(__file__).resolve().parent
r = {x["nom"]: x for x in csv.DictReader(open(ICI / "resultats.csv"))}
j = {d["nom"]: d for d in map(json.loads, open(ICI / "resultats.jsonl"))}
r56 = {x["nom"]: x for x in csv.DictReader(open(ICI.parent / "056_figure7_densite_q95" / "resultats.csv"))}
g = lambda x, c: float(x[c])
OK = [n for n in ["ref", "c7", "p7_dn2_00", "d_dn2_q2_00", "u_bn3_60", "b_bn3_80", "pb_bn4_00", "pb_bn5_00",
                  "l_dn2_q2_bn3_00", "l_dn2_bn3_00", "l_c7_bn3_00", "k_c7_bn5_00"]]
KO = [n for n in r if n not in OK]

print("1) Controles :")
for n in ["ref", "c7", "p7_dn2_00", "d_dn2_q2_00"]:
    a, b = r[n], r56[n]
    print(f"   {n:12s} capex 059 {g(a,'capex_MUSD1990'):.4f} / 056 {g(b,'capex_MUSD1990'):.4f} : "
          f"{g(a,'capex_MUSD1990')/g(b,'capex_MUSD1990')-1:+.4%}")
for a, b in [("u_bn3_60", "d_dn2_q2_00"), ("k_c7_bn5_00", "c7"), ("l_c7_bn3_00", "c7")]:
    print(f"   {a} / {b} : capex {g(r[a],'capex_MUSD1990'):.4f} / {g(r[b],'capex_MUSD1990'):.4f} : "
          f"{g(r[a],'capex_MUSD1990')/g(r[b],'capex_MUSD1990')-1:+.4%}")


def marge(n, nom):
    for c in j[n]["contraintes"]:
        if c["nom"] == nom:
            return c["marge"]
    return float("nan")


c7 = g(r["c7"], "capex_MUSD1990")
u0 = g(r["u_bn3_60"], "capex_MUSD1990")
CANDIDATES = [("beta", "⟨β⟩ upper limit"), ("ne", "Electron density upper limit (nₑ<)"),
              ("ta/tE", "Alpha to energy confinement ratio (τ α/τₑ) lower limit"),
              ("PsepB", "(PₛₑₚBₜ / q₉₅AR₀) upper limit"),
              ("TFcase", "TF coil case stress upper limit"),
              ("dump", "TF quench dump voltage upper limit")]
print(f"2) Points faisables (c7 = {c7:.2f} ; u_bn3_60 = limite 3,6 appliquee = {u0:.2f})")
print("   nom              bn_max R0     B0     Ip     capex    vs_c7    vs_u36   q95eff  betaN  "
      + "  ".join(f"m_{k:6s}" for k, _ in CANDIDATES) + "  Pfus   Q     ne/1e20 Te   qdiv  bornes")
for n in OK:
    x = r[n]
    p = j[n]["params"]
    bm = p.get("beta_norm_max", 3.6) if p.get("i_beta_norm_max", 1) == 0 else 3.6
    q = j[n]["solution"].get("q95", float("nan"))
    b = [y for y in x["bornes_atteintes"].split(" | ") if y and y != "hfact (max)"]
    ms = "  ".join(f"{marge(n, c):8.1e}" for _, c in CANDIDATES)
    print(f"   {n:16s} {bm:4.2f}  {g(x,'R0_m'):.4f} {g(x,'B0_T'):.3f} {g(x,'Ip_MA'):6.3f} "
          f"{g(x,'capex_MUSD1990'):8.2f} {g(x,'capex_MUSD1990')/c7-1:+7.2%} {g(x,'capex_MUSD1990')/u0-1:+7.2%}  "
          f"{q:.4f}  {g(x,'betaN'):.3f}  {ms}  {g(x,'Pfus_MW'):6.1f} {g(x,'Q'):5.2f} {g(x,'ne_m3')/1e20:.4f} "
          f"{g(x,'Te_keV'):5.2f} {g(x,'q_div_MW_m2'):5.2f} {', '.join(b)}")
print("   Sans solution :", ", ".join(f"{n} ({r[n]['statut']}, {r[n]['duree_s']} s, depart {r[n]['depart_de']})" for n in KO))
print("   Durees des faisables (s) :", ", ".join(f"{n} {r[n]['duree_s']}" for n in OK))
print("3) Contraintes saturees (|marge|<1e-3) propres a chaque point :")
toutes = {n: {c["nom"] for c in j[n]["contraintes"] if abs(c["marge"]) < 1e-3} for n in OK}
commun = set.intersection(*toutes.values())
for n in OK:
    print(f"   {n:16s} +{sorted(toutes[n]-commun)}")
print("   communes a tous :", sorted(commun))
