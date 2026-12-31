"""A-06 : prix de chaque verrou (campagne 089). Lit resultats.csv, écrit prix.txt.

Gain = (config − base) / base, en %, pour R0 et coe_mUSD_kWh_1990.
Bases : f_ → `ref` (démarrage à froid, comme ref) ; r_ → `ref` ; h_ → `ref_h`.
Plancher de bruit : configs « sans effet » (limite non active ou à prix nul).
Relais : contraintes/bornes actives dans la config et pas dans sa base, et inversement.
Usage : python -I prix.py (depuis n'importe quel dossier).
"""
import csv, pathlib
ici = pathlib.Path(__file__).resolve().parent
R = {r["nom"]: r for r in csv.DictReader(open(ici / "resultats.csv"))}
base = {"f": "ref", "r": "ref", "h": "ref_h"}

def ens(r):
    s = set(x.strip() for x in r["actives"].split("|") if x.strip())
    s |= set("borne " + x.strip() for x in r["bornes_atteintes"].split("|") if x.strip())
    return s

limites = sorted({n[2:] for n in R if n[:2] in ("f_", "r_", "h_")})
out = []
p = out.append
p("Contrôles (084 : ref 8,34772 m / 535,52 ; ref_h 8,30607 m / 603,61) :")
for n in ("ref", "ref_h"):
    p(f"  {n}: R0 {float(R[n]['R0_m']):.6f} m, coe {float(R[n]['coe_mUSD_kWh_1990']):.3f}")
p("")
p(f"{'limite':28s} | {'dR0 f':>7s} {'dR0 r':>7s} {'dR0 h':>7s} | {'dcoe f':>7s} {'dcoe r':>7s} {'dcoe h':>7s} | relais (f) ; relais (h)")
lignes = []
for L in limites:
    d = {}
    for k in "frh":
        n = f"{k}_{L}"; b = R[base[k]]; c = R[n]
        assert c["faisable"] == "True", n
        dr = 100 * (float(c["R0_m"]) / float(b["R0_m"]) - 1)
        dc = 100 * (float(c["coe_mUSD_kWh_1990"]) / float(b["coe_mUSD_kWh_1990"]) - 1)
        plus = sorted(ens(c) - ens(b)); moins = sorted(ens(b) - ens(c))
        d[k] = (dr, dc, plus, moins)
    lignes.append((d["f"][0], L, d))
for _, L, d in sorted(lignes):
    rel = lambda t: ("+" + ", +".join(t[2]) if t[2] else "") + ((" ; −" + ", −".join(t[3])) if t[3] else "")
    p(f"{L:28s} | {d['f'][0]:+7.2f} {d['r'][0]:+7.2f} {d['h'][0]:+7.2f} | {d['f'][1]:+7.2f} {d['r'][1]:+7.2f} {d['h'][1]:+7.2f} | {rel(d['f'])} ;; {rel(d['h'])}")
p("")
p("Pinj (MW) des « tout » : " + ", ".join(f"{k}_tout {float(R[k+'_tout']['Pinj_MW']):.1f}" for k in "frh"))
p("Somme des gains individuels de R0 (hors c16, tout) vs gain « tout » :")
for k in "frh":
    s = sum(d[k][0] for _, L, d in lignes if L not in ("c16_pnet_objectif", "tout"))
    t = [d[k][0] for _, L, d in lignes if L == "tout"][0]
    p(f"  {k}: somme {s:+.2f} %, tout {t:+.2f} %")
txt = "\n".join(out)
(ici / "prix.txt").write_text(txt + "\n")
print(txt)
