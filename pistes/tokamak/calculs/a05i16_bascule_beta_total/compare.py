"""A-05i16 : compare les campagnes 073-084 (bases au beta total) a leur campagne d'origine.

Usage : python -I compare.py ; ecrit compare.txt a cote.
Pour chaque point : statut, betaN (total) d'origine et nouveau, ecart relatif de R0 et de capex.
Classement : 'bas' = betaN total d'origine <= 3,6 (inchange attendu, <= 0,04 %) ; 'haut' = > 3,6 (plafonne attendu).
"""
import csv
from pathlib import Path

ICI = Path(__file__).resolve().parent
CAMP = ICI.parents[1] / "campagnes"
PLAN = {
    "073": "064", "074": "065", "075": "066", "076": "067", "077": "068", "078": "069",
    "079": "070", "080": "071", "081": "048", "082": "056", "083": "044", "084": "037",
}


def dossier(n):
    return next(CAMP.glob(f"{n}_*"))


def lire(n):
    return {r["nom"]: r for r in csv.DictReader((dossier(n) / "resultats.csv").open())}


def f(x):
    try:
        return float(x)
    except ValueError:
        return float("nan")


def rel(a, b):
    try:
        a, b = float(a), float(b)
        return (a - b) / b
    except (ValueError, ZeroDivisionError):
        return float("nan")


L = []
resume = {}
for n, o in PLAN.items():
    A, B = lire(n), lire(o)
    L.append(f"== {dossier(n).name} contre {dossier(o).name}")
    st = {"bas_max": 0.0, "bas_n": 0, "haut_n": 0, "statut_change": 0, "faisables": 0, "n": len(A),
          "bas_hors": []}
    for nom, r in A.items():
        b = B[nom]
        st["faisables"] += r["statut"] == "faisable" or r.get("faisable") in ("True", "1")
        bn_o, bn_n = f(b["betaN"]), f(r["betaN"])
        dR, dC = rel(r["R0_m"], b["R0_m"]), rel(r["capex_MUSD1990"], b["capex_MUSD1990"])
        cl = "haut" if bn_o > 3.6 + 1e-9 else "bas"
        if r["statut"] != b["statut"]:
            st["statut_change"] += 1
        if cl == "bas":
            st["bas_n"] += 1
            m = max(abs(dR), abs(dC)) if dR == dR else 0.0
            st["bas_max"] = max(st["bas_max"], m)
            if m > 4e-4:
                st["bas_hors"].append(nom)
        else:
            st["haut_n"] += 1
        L.append(f"{nom:16s} {cl:4s} statut {b['statut']}->{r['statut']} betaN {bn_o:.4f}->{bn_n:.4f} "
                 f"R0 {f(b['R0_m']):.5f}->{f(r['R0_m']):.5f} ({dR:+.3e}) "
                 f"capex {f(b['capex_MUSD1990']):.2f}->{f(r['capex_MUSD1990']):.2f} ({dC:+.3e})")
    resume[n] = st
    L.append(f"   -> {st['faisables']}/{st['n']} faisables ; {st['statut_change']} statuts changes ; "
             f"{st['bas_n']} points bas (ecart max R0/capex {st['bas_max']:.2e}, hors 0,04 % : {st['bas_hors']}) ; "
             f"{st['haut_n']} points hauts")
texte = "\n".join(L) + "\n"
(ICI / "compare.txt").write_text(texte)
print(texte)
