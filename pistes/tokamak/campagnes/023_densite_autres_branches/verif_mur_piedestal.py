"""Vérification numérique (règle 7, théorie) du mur à x0,84 de la limite de densité.

Hypothèse : avec `i_plasma_pedestal = 1` et `i_nd_plasma_pedestal_separatrix = 1`
(défaut PROCESS v3.4.2), la densité de piédestal vaut
f_ped * n_GW (f_ped = `f_nd_plasma_pedestal_greenwald`, défaut 0,85, non fixé dans
`references/large_tokamak_IN.DAT`) et la densité de séparatrice f_sep * n_GW (0,5,
fixé dans le fichier). La contrainte 81 impose n0 >= n_ped ; la contrainte 5 avec
`i_density_limit = 7` impose n_line <= f_lim * n_GW, où n_line = ∫ n(ρ) dρ.
Le plus petit n_line possible est atteint pour un cœur plat (n0 = n_ped) :
    n_line_min / n_GW = ρ_ped * f_ped + (1 - ρ_ped) * (f_ped + f_sep) / 2
Avec ρ_ped = 0,94 : 0,8395. Sous f_lim = 0,8395, les deux contraintes sont
incompatibles quel que soit le reste du point.

Contrôle empirique : la marge normalisée de la contrainte 81 (ineq_con081) des
points faisables de 016, 022 et 023 doit être une fonction de f_lim seule, et
s'annuler en f_lim ≈ 0,8395.

Usage : python -I verif_mur_piedestal.py   (depuis n'importe où)
"""
import json
from pathlib import Path

ICI = Path(__file__).resolve().parent
CAMP = ICI.parent

RHO_PED = 0.94   # radius_plasma_pedestal_density_norm (large_tokamak_IN.DAT)
F_SEP = 0.5      # f_nd_plasma_separatrix_greenwald (large_tokamak_IN.DAT)
F_PED = 0.85     # f_nd_plasma_pedestal_greenwald, défaut PROCESS v3.4.2
                 # (process/data_structure/physics_variables.py)

analytique = RHO_PED * F_PED + (1 - RHO_PED) * (F_PED + F_SEP) / 2
print(f"Seuil analytique n_line_min/n_GW = {analytique:.5f}")

points = []
for camp in ["016_densite_bas_fin", "022_prix_divertor", "023_densite_autres_branches"]:
    for ligne in (CAMP / camp / "resultats.jsonl").read_text().splitlines():
        d = json.loads(ligne)
        if not d.get("faisable"):
            continue
        f = (d.get("params") or {}).get("f_nd_plasma_electron_limit_max")
        if f is None:
            continue
        m = {c["id"]: c["marge"] for c in d.get("contraintes", [])}
        if "ineq_con081" in m:
            points.append((f, m["ineq_con081"], camp[:3], d["nom"]))

points.sort()
print(f"{len(points)} points faisables avec f_lim explicite :")
for f, marge, c, nom in points:
    print(f"  {c} {nom:12s} f_lim={f:.3f}  marge con081={marge:.6f}")

# Dispersion à f_lim égal (même valeur quelle que soit la branche ?)
par_f = {}
for f, marge, _, _ in points:
    par_f.setdefault(f, []).append(marge)
ecart_max = max(max(v) - min(v) for v in par_f.values())
print(f"Écart max de la marge à f_lim égal, toutes branches : {ecart_max:.2e}")

# Régression linéaire marge = a*f + b, zéro en -b/a
n = len(points)
sx = sum(p[0] for p in points); sy = sum(p[1] for p in points)
sxx = sum(p[0] ** 2 for p in points); sxy = sum(p[0] * p[1] for p in points)
a = (n * sxy - sx * sy) / (n * sxx - sx ** 2)
b = (sy - a * sx) / n
zero = -b / a
res = max(abs(p[1] - (a * p[0] + b)) for p in points)
print(f"Ajustement : marge = {a:.5f} * f_lim + {b:.5f} (résidu max {res:.2e})")
print(f"Zéro empirique de la marge con081 : f_lim = {zero:.5f}")
print(f"Écart au seuil analytique : {zero - analytique:+.2e}")
assert abs(zero - analytique) < 1e-3, "le mur n'est pas expliqué par le piédestal"
print("OK : le mur sous x0,84 est l'incompatibilité des contraintes 5 et 81 "
      "imposée par n_ped = 0,85 n_GW.")
