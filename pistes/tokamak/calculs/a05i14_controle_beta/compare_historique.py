"""A-05i14 (suite) : les 6 points de controle non identiques au bit pres a leur campagne d'origine
sont-ils des valeurs deja produites, avant le changement de base, par la meme configuration ?

Pour chaque point de 064-071, on cherche dans toutes les campagnes anterieures (numero < 064)
les configurations de meme base, memes params et meme depart_de, et on liste leurs valeurs.
Usage : python -I compare_historique.py ; ecrit compare_historique.txt a cote.
"""
import csv, json
from pathlib import Path

ICI = Path(__file__).resolve().parent
CAMP = ICI.parents[1] / "campagnes"
CLES = ["R0_m", "Pfus_MW", "Q", "capex_MUSD1990"]
CTL = [f"{n:03d}" for n in range(64, 72)]


def charge(d):
    j = json.loads((d / "campagne.json").read_text())
    f = d / "resultats.csv"
    res = {r["nom"]: r for r in csv.DictReader(f.open())} if f.exists() else {}
    return j, res


camps = sorted(p for p in CAMP.iterdir() if (p / "campagne.json").exists())
hist = {}  # (base, params, depart_de) -> list of (campagne, tuple)
for d in camps:
    if d.name[:3] >= "064":
        continue
    j, res = charge(d)
    for c in j["configs"]:
        r = res.get(c["nom"])
        if not r or r.get("statut") != "ok":
            continue
        cle = (j["base"], json.dumps(c.get("params", {}), sort_keys=True), c.get("depart_de"))
        hist.setdefault(cle, []).append((d.name[:3], tuple(r[k] for k in CLES)))

lignes, n_vu, n_tot = [], 0, 0
for d in camps:
    if d.name[:3] not in CTL:
        continue
    j, res = charge(d)
    for c in j["configs"]:
        r = res[c["nom"]]
        t = tuple(r[k] for k in CLES)
        cle = (j["base"], json.dumps(c.get("params", {}), sort_keys=True), c.get("depart_de"))
        h = hist.get(cle, [])
        distincts = sorted(set(v for _, v in h))
        egal = [n for n, v in h if v == t]
        ecart = max((abs(float(a) - float(b)) / abs(float(b)) for v in distincts for a, b in zip(t, v)
                     if float(b) != 0), default=float("nan"))
        n_tot += 1
        n_vu += bool(egal)
        lignes.append(f"{d.name[:3]}/{c['nom']} : {len(h)} calculs anterieurs, {len(distincts)} valeurs distinctes ; "
                      f"identique au bit pres a {len(egal)} d'entre eux ({', '.join(egal) or '-'}) ; "
                      f"ecart relatif max aux valeurs anterieures {ecart:.1e}")
lignes.append(f"Bilan : {n_vu}/{n_tot} points de controle egaux au bit pres a au moins un calcul anterieur "
              f"de la meme configuration (R0, Pfus, Q, capex)")
txt = "\n".join(lignes) + "\n"
(ICI / "compare_historique.txt").write_text(txt)
print(txt)
