"""A-04 / relecture de 049 (autre execution que l'analyse) : lecture de resultats.csv et resultats.jsonl,
pas une simulation.
1) Equivalent en H98 du passage He 5 % -> 3 % (interpolation lineaire de Pfus sur la lecture a).
2) Pfus / betaN^2 (a B0, V, <n> presque fixes, Pfus ~ beta^2 a T optimale) : PROCESS contre le tableau 1
   de Sorbom 2015 (525 MW, betaN 2,59).
3) Contraintes d'inegalite violees (marge < 0) : en mode evaluation (i_process_run_mode = -2), PROCESS ne
   resout que les egalites ; la colonne `faisable` signifie ifail = 1, pas « toutes contraintes tenues ».
Lancer : python3 -I relu_049.py"""
import csv
import json
from pathlib import Path

ICI = Path(__file__).resolve().parent
R = {r["nom"]: r for r in csv.DictReader(open(ICI / "resultats.csv"))}
f = lambda n, c: float(R[n][c])

h = f("he3_h1_80", "Pfus_MW")
a90, a95 = f("a_h1_90", "Pfus_MW"), f("a_h1_95", "Pfus_MW")
heq = 1.90 + (h - a90) / (a95 - a90) * 0.05
print(f"1) he3_h1_80 Pfus {h:.2f} MW = lecture a a H98 {heq:.3f} ({heq / 1.8 - 1:+.1%} sur 1,8)")

print(f"2) Pfus/betaN^2 publie : {525 / 2.59 ** 2:.1f} MW")
for n in ["a_h1_80", "a_h2_10", "he3_h1_80", "k_h1_80", "t_h1_80"]:
    print(f"   {n:10s} Pfus {f(n, 'Pfus_MW'):7.2f}  betaN {f(n, 'betaN'):.3f}  "
          f"Pfus/betaN^2 {f(n, 'Pfus_MW') / f(n, 'betaN') ** 2:5.1f}  V {f(n, 'V_m3'):.2f}")

print("3) Contraintes violees (marge < 0), par configuration :")
for l in open(ICI / "resultats.jsonl"):
    r = json.loads(l)
    v = [(c["id"], round(c["marge"], 3)) for c in r["contraintes"] if c["marge"] is not None and c["marge"] < 0]
    print(f"   {r['nom']:10s} ifail {r['ifail']}  {v}")
