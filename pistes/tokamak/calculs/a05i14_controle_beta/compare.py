"""A-05i14 : compare les 16 points de controle (campagnes 064-071) a leur campagne d'origine.

Usage : python -I compare.py  (depuis n'importe quel dossier) ; ecrit compare.txt a cote.
Critere (DESK, A-05i14) : R0, Pfus, Q et cout identiques au bit pres.
"""
import csv
from pathlib import Path

ICI = Path(__file__).resolve().parent
CAMP = ICI.parents[1] / "campagnes"
PLAN = {
    "064_ctl_beta_large_tokamak": "034_grand_tokamak_rr10_plafonds_paralleles",
    "065_ctl_beta_large_tokamak_rr10": "062_piquage_coherence",
    "066_ctl_beta_sparc": "063_sparc_hfact_p_in",
    "067_ctl_beta_sparc_rr10": "036_base_rr10_sparc",
    "068_ctl_beta_iter": "012_iter_eval",
    "069_ctl_beta_iter_pub": "028_iter_rr10_robustesse",
    "070_ctl_beta_arc": "052_arc_bootstrap_cale",
    "071_ctl_beta_arc_wes": "055_arc_wesson_base",
}
CLES = ["R0_m", "Pfus_MW", "Q", "capex_MUSD1990", "coe_mUSD_kWh_1990", "betaN"]


def lire(d):
    f = CAMP / d / "resultats.csv"
    return {r["nom"]: r for r in csv.DictReader(f.open())} if f.exists() else None


lignes, n_ok, n_tot = [], 0, 0
for neuf, ancien in PLAN.items():
    a, b = lire(neuf), lire(ancien)
    if a is None:
        lignes.append(f"{neuf} : pas encore de resultats.csv")
        continue
    for nom, r in a.items():
        n_tot += 1
        o = b[nom]
        diff = [k for k in CLES if k in r and k in o and r[k] != o[k]]
        if r["statut"] == o["statut"] and not diff:
            n_ok += 1
            lignes.append(f"{neuf}/{nom} : identique ({', '.join(f'{k} {r[k]}' for k in CLES[:4])})")
        else:
            lignes.append(f"{neuf}/{nom} : DIFFERENT statut {o['statut']}->{r['statut']} ; "
                          + " ; ".join(f"{k} {o[k]} -> {r[k]}" for k in diff))
lignes.append(f"Bilan : {n_ok}/{n_tot} points identiques au bit pres sur {', '.join(CLES)}")
texte = "\n".join(lignes) + "\n"
(ICI / "compare.txt").write_text(texte)
print(texte)
