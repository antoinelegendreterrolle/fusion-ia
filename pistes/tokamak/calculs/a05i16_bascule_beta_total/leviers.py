"""A-05i16 : leviers de la machine de 400 MWe avant (beta thermique) et apres (beta total) la bascule.

Usage : python -I leviers.py ; ecrit leviers.txt a cote. Toutes les valeurs viennent des resultats.csv cites.
Figure 7 (048/081, 056/082, 072) : capex relatif a c7. Figure R0 (044/083, 037/084) : R0 et coe relatifs a ref
(coe = colonne coe_mUSD_kWh_1990, le 'cout' des analyses 037 et 044).
"""
import csv
from pathlib import Path

CAMP = Path(__file__).resolve().parents[2] / "campagnes"


def lire(n):
    d = next(CAMP.glob(f"{n}_*"))
    return {r["nom"]: r for r in csv.DictReader((d / "resultats.csv").open())}


def v(R, nom, k):
    return float(R[nom][k])


L = []
F7 = [("048", "081", ["p7_dn2_00", "f7_dn2_00", "f7_dn1_80", "f7_dn1_90", "f7_q2_00", "p7_q2_00", "f7_q2_05",
                       "f7_q2_15"]),
      ("056", "082", ["p7_dn2_00", "b_dn2_00", "d_q2_00", "d_dn2_q2_00", "a_q2_00", "a_q2_90", "b_dn1_10",
                      "b_dn1_50", "w_q2_00_w20", "w_q2_30_w30"])]
L.append("== Figure 7 : capex relatif a c7 (meme campagne)")
for o, n, noms in F7:
    A, B = lire(o), lire(n)
    ca, cb = v(A, "c7", "capex_MUSD1990"), v(B, "c7", "capex_MUSD1990")
    L.append(f"-- {o} -> {n} ; c7 {ca:.2f} -> {cb:.2f}")
    for x in noms:
        sa = A[x]["statut"]
        a = f"{v(A, x, 'capex_MUSD1990'):.2f} ({v(A, x, 'capex_MUSD1990') / ca - 1:+.2%}) bN {v(A, x, 'betaN'):.4f} q95 {A[x].get('q95', '')}" if sa == "ok" else sa
        b = f"{v(B, x, 'capex_MUSD1990'):.2f} ({v(B, x, 'capex_MUSD1990') / cb - 1:+.2%}) bN {v(B, x, 'betaN'):.4f}" if B[x]["statut"] == "ok" else B[x]["statut"]
        L.append(f"{x:14s} {a:45s} -> {b}")
T = lire("072")
ct = v(T, "t_c7", "capex_MUSD1990")
for x in ["t_dn2_00", "t_dn2_q2_00", "s_bn3_60"]:
    L.append(f"072 {x:12s} {v(T, x, 'capex_MUSD1990'):.2f} ({v(T, x, 'capex_MUSD1990') / ct - 1:+.2%} vs t_c7)")
B = lire("082")
for x, y in [("d_dn2_q2_00", "t_dn2_q2_00"), ("p7_dn2_00", "t_dn2_00"), ("b_dn2_00", "t_dn2_00")]:
    L.append(f"082 {x} {v(B, x, 'capex_MUSD1990'):.2f} contre 072 {y} {v(T, y, 'capex_MUSD1990'):.2f} : "
             f"{v(B, x, 'capex_MUSD1990') / v(T, y, 'capex_MUSD1990') - 1:+.3%}")

L.append("== Figure R0 : R0 et coe relatifs a ref (meme campagne)")
FR = [("044", "083", ["l_dn1_50", "l_dn1_60", "l_dn2_00", "l_q2_30", "l_q2_25", "l_q2_00"]),
      ("037", "084", ["h_dnh1_6", "h_dnh2_0", "l_dnh2_0", "h_q2_25", "h_q2_0", "l_q2_0", "h_hf1_5", "l_hf1_5"])]
for o, n, noms in FR:
    A, B = lire(o), lire(n)
    for ref in ["ref"] + (["ref_h"] if o == "037" else []):
        L.append(f"-- {o} -> {n} contre {ref}")
        for x in noms:
            s = []
            for R in (A, B):
                r0, c = v(R, x, "R0_m") / v(R, ref, "R0_m") - 1, v(R, x, "coe_mUSD_kWh_1990") / v(R, ref, "coe_mUSD_kWh_1990") - 1
                s.append(f"R0 {v(R, x, 'R0_m'):.5f} ({r0:+.2%}) coe {v(R, x, 'coe_mUSD_kWh_1990'):.2f} ({c:+.2%}) "
                         f"Pinj {v(R, x, 'Pinj_MW'):.1f} bN {v(R, x, 'betaN'):.3f} beta_actif {'β⟩ upper' in R[x]['actives']}")
            L.append(f"{x:10s} {s[0]}\n{'':10s} {s[1]}")
txt = "\n".join(L) + "\n"
(Path(__file__).resolve().parent / "leviers.txt").write_text(txt)
print(txt)
