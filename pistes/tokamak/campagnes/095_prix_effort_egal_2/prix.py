"""A-06b2 : prix à effort égal, limites restantes (campagne 095). Lit resultats.csv (et ceux de 089, 091), écrit prix.txt.

Écart = (config − ref) / ref, en %, pour R0 (figure de mérite) et coe_mUSD_kWh_1990 ; ref = contrôle de 095.
Comparaison au prix pour +10 % de 089 (même base, même ref) et extrapolation linéaire de ce prix
au déplacement publié (contrôle de linéarité ; signe : un durcissement extrapole le gain en perte).
Usage : python -I prix.py (depuis n'importe quel dossier).
"""
import csv, pathlib
ici = pathlib.Path(__file__).resolve().parent
R = {r["nom"]: r for r in csv.DictReader(open(ici / "resultats.csv"))}
P = {r["nom"]: r for r in csv.DictReader(open(ici.parent / "089_prix_des_verrous" / "resultats.csv"))}
Q = {r["nom"]: r for r in csv.DictReader(open(ici.parent / "091_prix_effort_egal" / "resultats.csv"))}
out = []; p = out.append
def g(c, b, k): return 100 * (float(c[k]) / float(b[k]) - 1)
def f(x, k): return float(x[k])
ref = R["ref"]
p(f"ref 095 : R0 {f(ref,'R0_m'):.10f} m, coe {f(ref,'coe_mUSD_kWh_1990'):.6f}")
p(f"ref 089 : R0 {f(P['ref'],'R0_m'):.10f} m, coe {f(P['ref'],'coe_mUSD_kWh_1990'):.6f}")
p(f"ref 091 : R0 {f(Q['ref'],'R0_m'):.10f} m, coe {f(Q['ref'],'coe_mUSD_kWh_1990'):.6f}")
p("")
p("Non faisables : " + ", ".join(f"{n} (statut {r["statut"]}, {r['duree_s']} s, R0 {f(r,'R0_m'):.4f})" for n, r in sorted(R.items()) if r["faisable"] != "True"))
p("")
# (suffixe, libellé, déplacement relatif / 10 % (signe : + = relâchement), config 089 équivalente)
cas = [("cs667", "Tresca CS 750 → 667 MPa (ITER, −11,1 %)", -1.107, "c72_tresca_cs"),
       ("cs600", "Tresca CS 750 → 600 MPa (EU-DEMO, −20 %)", -2.0, "c72_tresca_cs"),
       ("cs500", "Tresca CS 750 → 500 MPa (−33 %)", -3.333, "c72_tresca_cs"),
       ("cs450", "Tresca CS 750 → 450 MPa (−40 %)", -4.0, "c72_tresca_cs"),
       ("cs375", "Tresca CS 750 → 375 MPa (fatigue, −50 %)", -5.0, "c72_tresca_cs"),
       ("cs1000", "Tresca CS 750 → 1000 MPa (CHSN01, +33 %)", 3.333, "c72_tresca_cs"),
       ("div9", "divertor 10 → 9 MW T/m (EU DEMO1, −10 %)", -1.0, "c68_divertor"),
       ("dens090", "densité 1,0 → 0,9 n_G (−10 %)", -1.0, "c05_densite"),
       ("tae40", "τα/τE min 5 → 4 (ITER FDR, relâchement 20 %)", 2.0, "c62_cendres_he"),
       ("prudent", "CS 600 + divertor 9 + boîtier TF 660", None, None)]
p(f"{'cas':46s} | {'dR0 r':>7s} {'dR0 d':>7s} {'dR0 f':>7s} | {'dcoe r':>7s} {'dcoe d':>7s} {'dcoe f':>7s} | 089 (+10 %, r) dR0 dcoe | linéaire dR0 dcoe")
nan = float("nan")
for c, lib, k, c89 in cas:
    v = []
    for pre in "rdf":
        n = f"{pre}_{c}"
        v.append((g(R[n], ref, "R0_m"), g(R[n], ref, "coe_mUSD_kWh_1990")) if n in R and R[n]["faisable"] == "True" else (nan, nan))
    s = f"{lib:46s} | {v[0][0]:+7.2f} {v[1][0]:+7.2f} {v[2][0]:+7.2f} | {v[0][1]:+7.2f} {v[1][1]:+7.2f} {v[2][1]:+7.2f}"
    if c89:
        a = P["r_" + c89]; d0, d1 = g(a, P["ref"], "R0_m"), g(a, P["ref"], "coe_mUSD_kWh_1990")
        s += f" | {d0:+7.2f} {d1:+7.2f} | {k*d0:+7.2f} {k*d1:+7.2f}"
    p(s)
p("")
p("Relais : contraintes actives et bornes atteintes qui changent par rapport à ref (faisables)")
A0 = set(ref["actives"].split(" | ")); B0 = set(ref["bornes_atteintes"].split(" | "))
for n, r in sorted(R.items()):
    if r["faisable"] != "True" or n == "ref": continue
    A = set(r["actives"].split(" | ")); B = set(r["bornes_atteintes"].split(" | "))
    d = [f"+{x}" for x in sorted(A - A0)] + [f"−{x}" for x in sorted(A0 - A)] + \
        [f"+borne {x}" for x in sorted(B - B0)] + [f"−borne {x}" for x in sorted(B0 - B)]
    p(f"  {n:10s} : " + ("; ".join(d) if d else "aucun"))
p("")
cols = ["R0_m", "B0_T", "ne_m3", "Pinj_MW", "Ip_MA", "Pfus_MW", "B_pk_T", "dr_tf_wp_m", "capex_MUSD1990", "coe_mUSD_kWh_1990"]
p(f"{'nom':10s} " + " ".join(f"{c:>17s}" for c in cols))
for n, r in sorted(R.items()):
    p(f"{n:10s} " + " ".join(f"{f(r,c):17.6g}" for c in cols))
p("")
# Chaîne CS : pente dR0/dσ entre paliers (convexité)
ch = [("ref", 750), ("r_cs667", 667), ("r_cs600", 600), ("r_cs500", 500), ("r_cs450", 450)]
p("Chaîne CS : pente de R0 (cm par MPa retiré) entre paliers")
for (a, sa), (b, sb) in zip(ch, ch[1:]):
    p(f"  {sa} → {sb} MPa : {100*(f(R[b],'R0_m')-f(R[a],'R0_m'))/(sa-sb):.3f} cm/MPa")
p("")
p("Chemins CS 600 : r (chaîne) / d (direct) / f (froid) R0 = " +
  " / ".join(f"{f(R[n],'R0_m'):.6f}" for n in ("r_cs600", "d_cs600", "f_cs600")))
p(f"Divertor 9 : r R0 {f(R['r_div9'],'R0_m'):.6f} coe {f(R['r_div9'],'coe_mUSD_kWh_1990'):.3f} Pinj {f(R['r_div9'],'Pinj_MW'):.1f} ; "
  f"f R0 {f(R['f_div9'],'R0_m'):.6f} coe {f(R['f_div9'],'coe_mUSD_kWh_1990'):.3f} Pinj {f(R['f_div9'],'Pinj_MW'):.1f}")
s = sum(g(R[n], ref, "R0_m") for n in ("r_cs600", "r_div9")) + g(Q["r_boitier660"], Q["ref"], "R0_m")
p(f"Prudent : somme des isolés (CS 600 r, div 9 r, boîtier 660 r de 091) {s:+.2f} %, ensemble r {g(R['r_prudent'], ref, 'R0_m'):+.2f} %")
txt = "\n".join(out)
(ici / "prix.txt").write_text(txt + "\n"); print(txt)
