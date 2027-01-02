"""A-06d : extrait les chiffres de la campagne 094 (resultats.csv/jsonl) et écrit extrait.txt.
Usage : python -I extrait.py (depuis n'importe quel dossier)."""
import csv, json, pathlib
ici = pathlib.Path(__file__).resolve().parent
R = {r["nom"]: r for r in csv.DictReader(open(ici / "resultats.csv"))}
J = {r["nom"]: r for r in map(json.loads, open(ici / "resultats.jsonl"))}
P = {r["nom"]: r for r in csv.DictReader(open(ici.parent / "093_cendres_he_puissance" / "resultats.csv"))}
out = []; p = out.append
def f(n, k): return float(R[n][k])
def g(n, b, k): return 100 * (f(n, k) / f(b, k) - 1)
def fhe(n): return J[n]["solution"].get("f_nd_alpha_thermal_electron", float("nan"))
def bornes(n): return R[n]["bornes_atteintes"].replace(" | ", ",")
def ok(n): return R[n]["faisable"] == "True"
def tag(n):
    b = bornes(n); return ("H" if "hfact" in b else "-") + ("F" if "f_nd_alpha" in b else "-")
def ligne(n, base):
    if ok(n):
        return (f"{n:18s} dep {R[n]['depart_de'] or '—':16s} Pnet {f(n,'Pnet_MW'):6.1f} R0 {f(n,'R0_m'):8.4f} ({g(n,base,'R0_m'):+7.2f} %) "
                f"coe {f(n,'coe_mUSD_kWh_1990'):8.2f} ({g(n,base,'coe_mUSD_kWh_1990'):+7.2f} %) H {f(n,'H'):6.4f} fHe {fhe(n):.4f} [{tag(n)}] Pfus {f(n,'Pfus_MW'):7.1f}")
    jv = J[n]; viol = [c["nom"][:45] + f" {c['marge']:+.3f}" for c in jv.get("contraintes", []) if c.get("marge") is not None and c["marge"] < -1e-3][:4]
    return f"{n:18s} dep {R[n]['depart_de'] or '—':16s} ÉCHEC {R[n]['statut']} ifail {jv.get('ifail')} {R[n]['duree_s']} s erreur {str(jv.get('erreur'))[:90]} viol {viol}"

p("== 1. Contrôle contre 093 ==")
for n in ("p400", "r500", "r600", "r700", "g400_f0875", "g400_f0750", "g700_f0875", "g700_f0750"):
    if n in P and P[n]["faisable"] == "True" and ok(n):
        p(f"{n:12s} R0 094 {R[n]['R0_m']} 093 {P[n]['R0_m']} écart rel {float(R[n]['R0_m'])/float(P[n]['R0_m'])-1:+.2e} coe 094 {f(n,'coe_mUSD_kWh_1990'):.4f} 093 {float(P[n]['coe_mUSD_kWh_1990']):.4f}")
    else:
        p(f"{n:12s} 094 faisable {ok(n)} ; 093 : {P[n]['faisable'] if n in P else 'absent'}")

p("\n== 2. Descente de f_He max (τα/τE 5) ==")
for b, base in (("400", "p400"), ("700", "r700")):
    p(f"-- {b} MWe (écarts vs {base})")
    for n in ["p400" if b == "400" else "r700"] + sorted([k for k in R if k.startswith(f"g{b}_f") and "_t" not in k], reverse=True):
        p("  " + ligne(n, base))

p("\n== 3. Montée de τα/τE min ==")
for b, base in (("400", "p400"), ("700", "r700")):
    for fv in ("0750", "1000"):
        p(f"-- {b} MWe, f_He max {int(fv)/10000:.3f} (écarts vs {base})")
        for n in sorted([k for k in R if k.startswith(f"g{b}_f{fv}_t")]):
            p("  " + ligne(n, base))

p("\n== 4. Chaîne en puissance à f_He max 0,075 (τα/τE 5) ==")
for n in ("c300_f0750", "c350_f0750", "g400_f0750", "c450_f0750", "c500_f0750", "c550_f0750", "c600_f0750", "c650_f0750", "g700_f0750"):
    p("  " + ligne(n, "g400_f0750"))
p("Référence f_He max 0,10 (même base) :")
for n in ("p400", "r500", "r600", "r700"):
    p("  " + ligne(n, "p400"))

p("\n== 5. Recalcul indépendant de f_He requis (ratio x tauE x S_alpha / n_e) ==")
E_DT = 17.59e6 * 1.602176634e-19
ec = []
for n in R:
    if not ok(n): continue
    ratio = float(J[n]["params"].get("f_t_alpha_energy_confinement_min", 5.0))
    s = f(n, "Pfus_MW") * 1e6 / E_DT / f(n, "V_m3")
    req = ratio * f(n, "tauE_s") * s / f(n, "ne_m3")
    e = 100 * (req / fhe(n) - 1); ec.append(e)
    p(f"{n:18s} ratio {ratio:4.1f} f_He requis {req:.4f} solution {fhe(n):.4f} écart {e:+6.2f} %")
p(f"écart min {min(ec):+.2f} % max {max(ec):+.2f} % sur {len(ec)} faisables")

p("\n== 6. Même exigence f_He max / (τα/τE min), tolérance d'hélium différente (effet de dilution) ==")
for a, b in (("g400_f0625", "g400_f0750_t060"), ("g400_f0575", "g400_f1000_t085"), ("g700_f0675", "g700_f0750_t055"), ("g700_f0700", "g700_f1000_t070")):
    qa = J[a]["params"]["boundu(109)"] / float(J[a]["params"].get("f_t_alpha_energy_confinement_min", 5.0))
    qb = J[b]["params"].get("boundu(109)", 0.10) / float(J[b]["params"].get("f_t_alpha_energy_confinement_min", 5.0))
    p(f"{a:12s} quotient {qa:.5f} R0 {f(a,'R0_m'):.4f} | {b:16s} quotient {qb:.5f} R0 {f(b,'R0_m'):.4f} ({g(b,a,'R0_m'):+.2f} %)")
(ici / "extrait.txt").write_text("\n".join(out) + "\n")
print("\n".join(out))
