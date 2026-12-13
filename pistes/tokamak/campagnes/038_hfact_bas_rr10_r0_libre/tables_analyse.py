"""Tables de l'analyse de la campagne 038 (A-05i2). Lancer : python -I tables_analyse.py
Lit resultats.jsonl de 038, 037 (contrôles) et 009 (même chaîne à rr 0,6)."""
import json, pathlib

ICI = pathlib.Path(__file__).resolve().parent
C = ICI.parent

def charge(dossier):
    return {d["nom"]: d for d in map(json.loads, (C / dossier / "resultats.jsonl").read_text().splitlines()) if d}

N = charge(ICI.name)
A = charge("037_relecture_rr10_verrous")
V = charge("009_hfact_bas_continuation")
REF = N["ref_h"]

def pct(a, b):
    return 100 * (a / b - 1)

print("## Contrôles (038 vs 037)")
for nom in ("ref_rr06", "ref_rr08", "ref_h", "h_c070", "h_c065"):
    d, a = N[nom], A[nom]
    print(f"| {nom} | {d['R0_m']:.5f} | {a['R0_m']:.5f} | {pct(d['R0_m'], a['R0_m']):+.4f} % | {d['coe_mUSD_kWh_1990']:.3f} | {a['coe_mUSD_kWh_1990']:.3f} |")
print("037 h_c060 :", A["h_c060"]["faisable"], A["h_c060"]["ifail"], round(A["h_c060"]["R0_m"], 5))

print("\n## Chaîne vers le bas (R0 ≤ 25 m), vs ref_h et vs 009 (rr 0,6)")
print("| config | hfact | R0 (m) | ΔR0 vs ref_h | coût | Δcoût | Pinj (MW) | Pfus (MW) | Q | 009 R0 | ΔR0 vs 009 |")
for nom in ("h_c065", "r_c065", "r_c064", "r_c063", "r_c062", "r_c061", "r_c060", "s_c060", "r_c058", "r_c055", "r_c050"):
    d = N[nom]
    v = V.get("c" + nom[-3:])
    vv = f"{v['R0_m']:.4f} | {pct(d['R0_m'], v['R0_m']):+.2f} %" if v else "— | —"
    etat = "" if d["faisable"] else f" (ifail {d['ifail']:.0f})"
    print(f"| {nom}{etat} | {d['H']:.3f} | {d['R0_m']:.4f} | {pct(d['R0_m'], REF['R0_m']):+.2f} % | {d['coe_mUSD_kWh_1990']:.2f} | "
          f"{pct(d['coe_mUSD_kWh_1990'], REF['coe_mUSD_kWh_1990']):+.2f} % | {d['Pinj_MW']:.2f} | {d['Pfus_MW']:.1f} | {d['Q']:.2f} | {vv} |")

print("\n## Pas direct vs petits pas à 0,60")
r, s = N["r_c060"], N["s_c060"]
for k in ("R0_m", "coe_mUSD_kWh_1990", "Pfus_MW", "Pinj_MW"):
    print(f"| {k} | {r[k]:.6f} | {s[k]:.6f} | {pct(s[k], r[k]):+.5f} % |")

print("\n## Échec r_c050")
d = N["r_c050"]
print("ifail", d["ifail"], "R0", round(d["R0_m"], 4), "Pnet", round(d["Pnet_MW"], 1))
for c in d["contraintes"]:
    if c["marge"] < 0:
        print(f"  violée : {c['nom']} marge {c['marge']:.4f}")
print("  bornes :", ", ".join(d["bornes_atteintes"]))
print("  r_c055 bornes :", ", ".join(N["r_c055"]["bornes_atteintes"]))
print("  r_c055 actives :", len(N["r_c055"]["actives"]), "; r_c060 actives :", len(N["r_c060"]["actives"]))
