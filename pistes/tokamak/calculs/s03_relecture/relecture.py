"""S-03, relecture (2026-12-25) : refait les chiffres clés des décisions 1 et 3 à partir des resultats.csv,
et chiffre la convention qui pourrait renverser la décision 3 (limite 4 li appliquée au βN total, pas thermique).
Usage : python -I relecture.py  (depuis n'importe où ; chemins relatifs au fichier)."""
import csv, pathlib

C = pathlib.Path(__file__).resolve().parents[2] / "campagnes"

def lire(camp):
    d = next(C.glob(camp + "_*"))
    return {r["nom"]: r for r in csv.DictReader(open(d / "resultats.csv"))}

def ecart(x, ref):
    return 100 * (float(x) / ref - 1)

print("== Décision 1 : critère de reproduction (Pfus et Q ±15 % aux piquages publiés)")
c028 = lire("028")
for n in ("rr10", "rr10_q2_95", "rr10_q3_05", "rr10_at13", "rr10_at17"):
    r = c028[n]
    print(f"ITER 028/{n:11s} Pfus {ecart(r['Pfus_MW'],400):+6.1f} %  Q {ecart(r['Q'],10):+6.1f} %")
c057 = lire("057")
for n in ("an33_q3_44", "an43_q3_44"):
    r = c057[n]
    print(f"SPARC 057/{n} Pfus {ecart(r['Pfus_MW'],140):+6.1f} %  Q {ecart(r['Q'],11.0):+6.1f} %")
r = lire("047")["q95_5_6"]
print(f"ARC 047/q95_5_6       Pfus {ecart(r['Pfus_MW'],525):+6.1f} %  Q {ecart(r['Q'],13.6):+6.1f} %")

print("\n== Décision 3 : limite de β (option 1, Wesson 4 li)")
li = 0.9
print(f"4 x li = {4*li:.2f}")
c059 = lire("059")
u, l = c059["u_bn3_60"], c059["l_dn2_q2_bn3_00"]
# rapport βN thermique / βN total aux deux points saturés (limite thermique saisie 3,6 et 3,0)
f_u = 3.6 / float(u["betaN"]); f_l = 3.0 / float(l["betaN"])
print(f"βN total au point saturé : {float(u['betaN']):.3f} (limite thermique 3,6) ; {float(l['betaN']):.3f} (3,0)")
print(f"part thermique : {f_u:.3f} / {f_l:.3f}  (α rapides {100*(1-f_u):.1f} % / {100*(1-f_l):.1f} %)")
# si 4 li = 3,6 s'applique au βN total (convention des βN mesurés, qui comptent les ions rapides) :
f = 0.5 * (f_u + f_l)
bth = 3.6 * f
print(f"Limite 3,6 sur le βN total -> βN thermique équivalent ≈ {bth:.2f}")
cu, cl = float(u["capex_MUSD1990"]), float(l["capex_MUSD1990"])
cap = cu + (3.6 - bth) / 0.6 * (cl - cu)   # interpolation linéaire entre 3,6 et 3,0 thermiques
print(f"capex : 3,6 th {cu:.1f} ; 3,0 th {cl:.1f} ({ecart(cl,cu):+.2f} %) ; "
      f"{bth:.2f} th (interpolé) ≈ {cap:.0f} ({ecart(cap,cu):+.1f} %)")
c7 = float(c059["c7"]["capex_MUSD1990"])
print(f"levier densité x2 + q95 2,0 sur c7 : {ecart(cu,c7):+.1f} % (3,6 th) ; {ecart(cl,c7):+.1f} % (3,0 th) ; "
      f"≈ {ecart(cap,c7):+.1f} % (limite sur βN total, interpolé)")
