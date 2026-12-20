"""A-04d reprise 2 : loi de Wilson (bootstrap) de PROCESS v3.4.2 recalculée aux points de 049.

Lancer depuis la racine du dépôt :
    .venv-process/bin/python -I pistes/tokamak/calculs/a04d_bootstrap/wilson.py > pistes/tokamak/calculs/a04d_bootstrap/wilson.txt

Entrées :
- `campagnes/049_arc_calage_h98/resultats.jsonl` : Ip, R0, B0, Pinj, βN et β total (solution) ;
- `calculs/a04c_arc_pfus_beta/bilan.txt` : βN thermique (α rapides retirés) de chaque point ;
- base `references/arc_IN.DAT` : alphan 0,38, alphat 0,93 (alphap = somme), q0 1,0, alphaj 1,0
  (défaut, `i_alphaj` 0 = entrée), `cboot` 1,0 (défaut), `i_plasma_current` 4 (Bp = μ0 Ip / périmètre).
Fonctions statiques de PROCESS appelées telles quelles (aucune simulation) :
`PlasmaBootstrapCurrent.bootstrap_fraction_wilson`, `PlasmaGeom.plasma_angles_arcs`,
`plasma_poloidal_perimeter`.
"""
import json
import math
from pathlib import Path

from process.models.physics.bootstrap_current import PlasmaBootstrapCurrent as BS
from process.models.physics.plasma_geometry import PlasmaGeom

RACINE = Path(__file__).resolve().parents[2]
MU0 = 4e-7 * math.pi
R0, ASPECT, B0 = 3.3, 2.9204, 9.2
A = R0 / ASPECT
ALPHAN, ALPHAT, Q0, ALPHAJ = 0.38, 0.93, 1.0, 1.0
GAMMA_CD, N20 = 0.32, 1.3  # base arc_IN.DAT, relation utilisée par verif_049.py

pts = [json.loads(l) for l in (RACINE / "campagnes/049_arc_calage_h98/resultats.jsonl").read_text().splitlines()]
bn_th = {}
for ligne in (RACINE / "calculs/a04c_arc_pfus_beta/bilan.txt").read_text().splitlines():
    m = ligne.split()
    if len(m) >= 10 and m[0] in {p["nom"] for p in pts}:
        bn_th[m[0]] = (float(m[8]), float(m[9]))  # βN PROCESS, βN thermique


def bp_moyen(ip_ma, kappa, triang):
    xi, thetai, xo, thetao = PlasmaGeom.plasma_angles_arcs(A, kappa, triang)
    per = PlasmaGeom.plasma_poloidal_perimeter(xi, thetai, xo, thetao)
    return MU0 * ip_ma * 1e6 / per, per


def wilson(beta_th, ip_ma, q95, kappa, triang):
    bp, per = bp_moyen(ip_ma, kappa, triang)
    betpth = beta_th * (B0**2 + bp**2) / bp**2
    f = BS.bootstrap_fraction_wilson(ALPHAJ, ALPHAN + ALPHAT, ALPHAT, betpth, Q0, q95, R0, A)
    return f, betpth, bp, per


print("A-04d : loi de Wilson (PROCESS v3.4.2) aux 19 points de 049")
print(f"{'nom':10s} {'Ip':>6s} {'q95':>6s} {'Bp':>6s} {'beta_th':>8s} {'betp_th':>7s} {'fBS Wilson':>10s} {'fBS de Pinj':>11s} {'ecart':>7s}")
ref = None
for p in pts:
    nom = p["nom"]
    kappa = p["params"].get("kappa", 1.84)
    triang = p["params"].get("triang", 0.4)
    q95 = p["params"]["q95"]
    bn, bnth = bn_th[nom]
    beta_tot = p["solution"]["beta_total_vol_avg"]
    beta_th = beta_tot * bnth / bn
    f, betpth, bp, per = wilson(beta_th, p["Ip_MA"], q95, kappa, triang)
    fpinj = 1 - (p["Pinj_MW"] - 0.1) * GAMMA_CD / (p["Ip_MA"] * N20 * R0)
    print(f"{nom:10s} {p['Ip_MA']:6.3f} {q95:6.3f} {bp:6.3f} {beta_th:8.5f} {betpth:7.4f} {f:10.4f} {fpinj:11.4f} {f/fpinj-1:+7.2%}")
    if nom == "a_h1_80":
        ref = dict(beta_th=beta_th, bnth=bnth, ip=p["Ip_MA"], f=f)

print()
print("Point publié (Sorbom 2015, tableau 1 : βN 2,59, Ip 7,8 MA, q95 7,2, fBS 0,63 ; κ 1,84, δ 0,4 de la base)")
print("Hypothèse : βN publié = βN thermique, même définition que PROCESS (β ∝ βN·Ip à a, B0 fixés).")
for etiquette, q95, ip in (("q95 5,6 (loi q95 de PROCESS, Ip calé 7,77)", 5.6, 7.7700), ("q95 7,2 publié, Ip 7,8", 7.2, 7.8)):
    beta_pub = ref["beta_th"] * (2.59 / ref["bnth"]) * (ip / ref["ip"])
    f, betpth, bp, per = wilson(beta_pub, ip, q95, 1.84, 0.4)
    print(f"  {etiquette:42s} beta_th {beta_pub:.5f}  betp_th {betpth:.4f}  fBS Wilson {f:.4f}  ({f/0.63-1:+.1%} vs 0,63)")

print()
print("Sensibilité de Wilson au point a_h1_80 (un paramètre à la fois)")
p = next(x for x in pts if x["nom"] == "a_h1_80")
bth = ref["beta_th"]
base = wilson(bth, p["Ip_MA"], 5.6, 1.84, 0.4)[0]
bp, _ = bp_moyen(p["Ip_MA"], 1.84, 0.4)
betpth = bth * (B0**2 + bp**2) / bp**2
for nom, kw in (("alphaj 1,0 -> 1,5", dict(alphaj=1.5)), ("alphaj 1,0 -> 2,0", dict(alphaj=2.0)),
                ("q0 1,0 -> 0,9", dict(q0=0.9)), ("alphat 0,93 -> 1,10", dict(alphat=1.10)),
                ("alphan 0,38 -> 0,50", dict(alphan=0.50)), ("q95 5,6 -> 7,2", dict(q95=7.2))):
    a = dict(alphaj=ALPHAJ, q0=Q0, alphat=ALPHAT, alphan=ALPHAN, q95=5.6)
    a.update(kw)
    f = BS.bootstrap_fraction_wilson(a["alphaj"], a["alphan"] + a["alphat"], a["alphat"], betpth, a["q0"], a["q95"], R0, A)
    print(f"  {nom:22s} fBS {f:.4f} ({f/base-1:+.1%})")

print()
print("alphaj qui ramène Wilson à fBS 0,63 au point publié (q95 5,6, Ip 7,77, β thermique publié)")
beta_pub = ref["beta_th"] * (2.59 / ref["bnth"])
bp, _ = bp_moyen(7.77, 1.84, 0.4)
betpth = beta_pub * (B0**2 + bp**2) / bp**2
lo, hi = 1.0, 6.0
for _ in range(60):
    mid = 0.5 * (lo + hi)
    f = BS.bootstrap_fraction_wilson(mid, ALPHAN + ALPHAT, ALPHAT, betpth, Q0, 5.6, R0, A)
    lo, hi = (mid, hi) if f > 0.63 else (lo, mid)
print(f"  alphaj = {lo:.3f} (base : 1,0)")
