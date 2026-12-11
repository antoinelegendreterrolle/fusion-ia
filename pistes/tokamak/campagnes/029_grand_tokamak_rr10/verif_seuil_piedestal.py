"""Vérification numérique (règle 7) de la prédiction de A-05c7, appliquée à la campagne 029 (rr 1,0 ; copie de 025).

Seuil analytique (voir ../023_densite_autres_branches/verif_mur_piedestal.py) :
    f_lim_min = rho_ped * f_ped + (1 - rho_ped) * (f_ped + f_sep) / 2
avec rho_ped = 0,94 et f_sep = 0,5 (references/large_tokamak_IN.DAT).
Pour chaque f_ped, la marge normalisée de la contrainte 81 (ineq_con081) des
points faisables doit être linéaire en f_lim et s'annuler au seuil analytique.
Contrôle aussi que, à f_lim égal, R0 ne dépend presque pas de f_ped.

Usage : python -I verif_seuil_piedestal.py   (depuis n'importe où)
"""
import json
from pathlib import Path

ICI = Path(__file__).resolve().parent
RHO_PED, F_SEP = 0.94, 0.5


def seuil(f_ped):
    return RHO_PED * f_ped + (1 - RHO_PED) * (f_ped + F_SEP) / 2


pts = {}
r0 = {}
for ligne in (ICI / "resultats.jsonl").read_text().splitlines():
    d = json.loads(ligne)
    p = d.get("params") or {}
    fp = p.get("f_nd_plasma_pedestal_greenwald", 0.85)
    fl = p.get("f_nd_plasma_electron_limit_max", 1.0)
    if not d.get("faisable"):
        print(f"  non faisable : {d['nom']:14s} f_ped={fp} f_lim={fl}")
        continue
    m = {c["id"]: c["marge"] for c in d.get("contraintes", [])}
    r0.setdefault(fl, []).append((fp, d["R0_m"], d["nom"]))
    if fl < 1.0:
        pts.setdefault(fp, []).append((fl, m["ineq_con081"]))

for fp, l in sorted(pts.items()):
    l = sorted(set(l))
    n = len(l)
    if n < 2:
        continue
    sx = sum(x for x, _ in l); sy = sum(y for _, y in l)
    sxx = sum(x * x for x, _ in l); sxy = sum(x * y for x, y in l)
    a = (n * sxy - sx * sy) / (n * sxx - sx ** 2)
    b = (sy - a * sx) / n
    res = max(abs(y - (a * x + b)) for x, y in l)
    z = -b / a
    print(f"f_ped={fp}: {n} points, zéro con081 = {z:.5f}, analytique = {seuil(fp):.5f}, "
          f"écart {z - seuil(fp):+.1e}, résidu {res:.1e}")
    if n >= 3:
        assert abs(z - seuil(fp)) < 1e-3, f"prédiction réfutée pour f_ped={fp}"

print("R0 à f_lim égal selon f_ped :")
for fl, l in sorted(r0.items()):
    if len(l) > 1:
        vals = [v for _, v, _ in l]
        print(f"  f_lim={fl}: " + ", ".join(f"{n} (f_ped {fp}) {v:.4f} m" for fp, v, n in sorted(l))
              + f"  -> écart max {100 * (max(vals) - min(vals)) / min(vals):.2f} %")
print("OK : seuils conformes à la prédiction là où il y a au moins 3 points.")
