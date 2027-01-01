"""Contre-expertise de la PR #10 (A-06c) : recalcul indépendant du mécanisme des cendres d'hélium.

PROCESS v3.4.2 (process/models/physics/physics.py, l. 1559-1563 et 1592) :
  t_alpha_confinement = nd_plasma_alphas_thermal_vol_avg / fusden_alpha_total
  f_t_alpha_energy_confinement = t_alpha_confinement / t_energy_confinement
contrainte 62 (process/core/solver/constraints.py) : f_t_alpha_energy_confinement >= f_t_alpha_energy_confinement_min.
D'où f_He = n_He / n_e >= r_min * tauE * S_alpha / n_e, avec S_alpha = P_alpha / (3,52 MeV * V).
La borne f_He <= 0,10 (boundu(109) de la base) plafonne donc tauE, donc H.
Ce script recalcule f_He minimal (r_min = 5, ou 4,5 pour s_c62_cendres_he) à partir des seules colonnes
Palpha_MW, V_m3, tauE_s, ne_m3 de resultats.csv, et le H qu'autoriserait une autre borne f_He max
(hypothèse : f_He minimal proportionnel à H, à contraintes actives fixées ; approximation).
Usage : python -I cendres_independant.py
"""
import csv, pathlib
ici = pathlib.Path(__file__).resolve().parent
E_alpha = 3.52e6 * 1.602176634e-19  # J
R = {r["nom"]: r for r in csv.DictReader(open(ici.parent / "resultats.csv"))}
out = []; p = out.append
p(f"{'config':22s} {'H':>7s} {'r_min':>5s} {'fHe_min':>8s} {'borne fHe active':>16s}")
for n in ["p400", "r500", "r600", "r700", "s_b_hfact_max", "s_c62_cendres_he", "s_b_fraction_he_max", "s_c05_densite"]:
    r = R[n]; rmin = 4.5 if n == "s_c62_cendres_he" else 5.0
    S = float(r["Palpha_MW"]) * 1e6 / E_alpha / float(r["V_m3"])
    f = rmin * float(r["tauE_s"]) * S / float(r["ne_m3"])
    p(f"{n:22s} {float(r['H']):7.4f} {rmin:5.1f} {f:8.4f} {str('f_nd_alpha_thermal_electron' in r['bornes_atteintes']):>16s}")
r = R["r700"]; S = float(r["Palpha_MW"]) * 1e6 / E_alpha / float(r["V_m3"])
f700 = 5 * float(r["tauE_s"]) * S / float(r["ne_m3"]); H700 = float(r["H"])
p("")
p(f"r700 : f_He nécessaire pour H = 1,2 ≈ {f700 * 1.2 / H700:.4f} (090 : borne 0,11 → H = {float(R['s_b_fraction_he_max']['H']):.4f})")
r = R["p400"]; S = float(r["Palpha_MW"]) * 1e6 / E_alpha / float(r["V_m3"])
f400 = 5 * float(r["tauE_s"]) * S / float(r["ne_m3"])
p(f"p400 : la borne f_He plafonnerait H sous 1,2 si f_He max < {f400:.4f}")
for fmax in (0.045, 0.05, 0.075, 0.10, 0.15):
    p(f"  f_He max {fmax:.3f} : H plafonné ≈ {min(1.2, H700 * fmax / f700):.3f} à 700 MWe, {min(1.2, 1.2 * fmax / f400):.3f} à 400 MWe")
txt = "\n".join(out); (ici / "cendres_independant.txt").write_text(txt + "\n"); print(txt)
