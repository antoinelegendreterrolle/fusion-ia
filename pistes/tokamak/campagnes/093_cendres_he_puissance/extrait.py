"""A-06d : extrait les chiffres de la campagne 093 (resultats.csv/jsonl) et écrit extrait.txt.
Usage : python -I extrait.py (depuis n'importe quel dossier)."""
import csv, json, pathlib
ici = pathlib.Path(__file__).resolve().parent
R = {r["nom"]: r for r in csv.DictReader(open(ici / "resultats.csv"))}
J = {r["nom"]: r for r in map(json.loads, open(ici / "resultats.jsonl"))}
C = {r["nom"]: r for r in csv.DictReader(open(ici.parent / "086_plafond_div14_pas1" / "resultats.csv"))}
out = []; p = out.append
def f(n, k): return float(R[n][k])
def g(n, b, k): return 100 * (f(n, k) / f(b, k) - 1)
def fhe(n): return J[n]["solution"].get("f_nd_alpha_thermal_electron", float("nan"))
def bornes(n): return R[n]["bornes_atteintes"].replace("|", ",")
def ok(n): return R[n]["faisable"] == "True"

p("== 1. Contrôle : chaîne de 086 ==")
chaine = ["p400", "r500", "r600", "r700", "r800", "r900", "r1000", "r1100"]
for n in chaine:
    same = (R[n]["R0_m"] == C[n]["R0_m"] and R[n]["coe_mUSD_kWh_1990"] == C[n]["coe_mUSD_kWh_1990"]) if n in C else None
    p(f"{n:6s} R0 {R[n]['R0_m']} coe {R[n]['coe_mUSD_kWh_1990']} identique_086 {same}")

p("\n== 2. Chaîne en puissance : H, f_He, bornes ==")
pts = ["p400", "r500", "r600", "t625", "t650", "t675", "r700", "r800", "r900", "r1000", "r1100"]
p(f"{'pt':6s} {'Pnet':>6s} {'R0':>8s} {'coe':>8s} {'H':>6s} {'f_He':>7s} {'tauE':>6s} {'ne':>8s}  bornes")
for n in pts:
    if not ok(n): p(f"{n:6s} NON FAISABLE {R[n]['statut']}"); continue
    p(f"{n:6s} {f(n,'Pnet_MW'):6.1f} {f(n,'R0_m'):8.4f} {f(n,'coe_mUSD_kWh_1990'):8.2f} {f(n,'H'):6.4f} {fhe(n):7.4f} {f(n,'tauE_s'):6.3f} {f(n,'ne_m3'):8.3e}  {bornes(n)}")

p("\n== 3. Prix des relâchements (gain % depuis le point) ==")
p(f"{'pt':6s} | {'tau45 dR0':>9s} {'dcoe':>7s} | {'fhe011 dR0':>10s} {'dcoe':>7s} | {'h132 dR0':>9s} {'dcoe':>7s}")
for n in pts:
    row = f"{n:6s} |"
    for s in ("tau45", "fhe011", "h132"):
        x = f"x_{n}_{s}"
        if x in R and ok(x) and ok(n):
            row += f" {g(x,n,'R0_m'):+9.2f} {g(x,n,'coe_mUSD_kWh_1990'):+7.2f} |"
        else:
            row += f" {'échec ' + (R[x]['statut'] if x in R else '?'):>17s} |"
    p(row)
p("H après relâchement (tau45 / fhe011 / h132) :")
for n in pts:
    p(f"  {n:6s} " + " / ".join(f"{f(x,'H'):.4f}" if ok(x) else "—" for x in (f"x_{n}_tau45", f"x_{n}_fhe011", f"x_{n}_h132")))

p("\n== 4. Grilles f_He max x tau_alpha/tau_E min ==")
for b, base in (("400", "p400"), ("700", "r700")):
    p(f"-- {b} MWe (base {base}) : R0 (m) / H / bornes hfact,f_He ; gain R0 % vs base")
    for v in (500, 625, 750, 875, 1000, 1250, 1500):
        for t in ("", "_t045", "_t060", "_t070", "_t085", "_t100"):
            n = base if (v == 1000 and t == "") else f"g{b}_f{v:04d}{t}"
            if n not in R: continue
            if ok(n):
                bb = bornes(n); tags = ("H" if "hfact" in bb else "-") + ("F" if "f_nd_alpha" in bb else "-")
                p(f"  {n:16s} dep {R[n]['depart_de'] or '—':16s} R0 {f(n,'R0_m'):8.4f} ({g(n,base,'R0_m'):+6.2f} %) coe {f(n,'coe_mUSD_kWh_1990'):8.2f} ({g(n,base,'coe_mUSD_kWh_1990'):+6.2f} %) H {f(n,'H'):6.4f} fHe {fhe(n):.4f} [{tags}]")
            else:
                jv = J[n]; viol = [c["nom"][:40] + f" {c['marge']:+.3f}" for c in jv.get("contraintes", []) if c.get("marge") is not None and c["marge"] < -1e-3][:3]
                p(f"  {n:16s} dep {R[n]['depart_de'] or '—':16s} ÉCHEC {R[n]['statut']} ifail {jv.get('ifail')} {R[n]['duree_s']} s R0 {jv.get('R0_m')} erreur {str(jv.get('erreur'))[:80]} viol {viol}")
n = "g700_f1500_h132"
p(f"\n{n}: faisable {ok(n)} " + (f"R0 {f(n,'R0_m'):.4f} ({g(n,'g700_f1500','R0_m'):+.2f} % vs g700_f1500) H {f(n,'H'):.4f} fHe {fhe(n):.4f} bornes {bornes(n)}" if ok(n) else R[n]["statut"]))
(ici / "extrait.txt").write_text("\n".join(out) + "\n")
print("\n".join(out))

# 5. Vérification indépendante : f_He requis = (tau_alpha/tau_E min) x tau_E x S_alpha / n_e,
#    S_alpha = Pfus / (17,59 MeV) / V (une alpha par réaction D-T). Comparé à f_He de la solution.
E_DT = 17.59e6 * 1.602176634e-19
out2 = ["\n== 5. Recalcul indépendant de f_He requis (ratio x tauE x S_alpha / n_e) =="]
for n in R:
    if not ok(n): continue
    ratio = float(J[n]["params"].get("f_t_alpha_energy_confinement_min", 5.0))
    s = f(n, "Pfus_MW") * 1e6 / E_DT / f(n, "V_m3")
    req = ratio * f(n, "tauE_s") * s / f(n, "ne_m3")
    out2.append(f"{n:18s} ratio {ratio:4.1f} f_He requis {req:.4f} solution {fhe(n):.4f} écart {100*(req/fhe(n)-1):+6.2f} %")
(ici / "extrait.txt").write_text("\n".join(out + out2) + "\n")
print("\n".join(out2))
