"""Tables de l'analyse de la campagne 037 (A-05i). Lancer : python -I tables_analyse.py
Lit resultats.jsonl de 037 et des campagnes historiques à rr 0,6 (005, 007, 009, 014, 015)."""
import json, pathlib

ICI = pathlib.Path(__file__).resolve().parent
C = ICI.parent

def charge(dossier):
    return {d["nom"]: d for d in map(json.loads, (C / dossier / "resultats.jsonl").read_text().splitlines()) if d}

N = charge(ICI.name)
V = {"005": charge("005_champ_tf_r0_libre"), "007": charge("007_confinement_hfact"),
     "009": charge("009_hfact_bas_continuation"), "014": charge("014_densite_q95"),
     "015": charge("015_plafond_fusion")}

def bpk(d, plafond):
    m = {c["id"]: c["marge"] for c in d.get("contraintes", [])}
    return plafond * (1 - m["ineq_con025"]) if "ineq_con025" in m else float("nan")

def sol(d, k):
    s = d.get("solution") or {}
    return s.get(k, float("nan")) if isinstance(s, dict) else float("nan")

def pct(a, b):
    return 100 * (a / b - 1)

def ligne(nom, d, r, rv=None, vieux=None, plafond=14.0):
    if not d.get("faisable"):
        print(f"| {nom} | non faisable (ifail {d.get('ifail')}) R0 {d['R0_m']:.4f} | bornes : {', '.join(d['bornes_atteintes'])} |")
        return
    s = f"| {nom} | {d['R0_m']:.4f} | {pct(d['R0_m'], r['R0_m']):+.2f} | {d['coe_mUSD_kWh_1990']:.2f} | {pct(d['coe_mUSD_kWh_1990'], r['coe_mUSD_kWh_1990']):+.2f} | {d['Pinj_MW']:.1f} | {d['H']:.3f} | {sol(d,'q95'):.3f} | {bpk(d, plafond):.2f} |"
    if vieux is not None and vieux.get("faisable"):
        s += f" {pct(vieux['R0_m'], rv['R0_m']):+.2f} | {pct(vieux['coe_mUSD_kWh_1990'], rv['coe_mUSD_kWh_1990']):+.2f} |"
    else:
        s += " — | — |"
    print(s)

ENT = "| config | R0 (m) | ΔR0 % | coût | Δcoût % | Pinj (MW) | H | q95 | B_pk (T) | ΔR0 % rr0,6 | Δcoût % rr0,6 |\n|---|---|---|---|---|---|---|---|---|---|---|"

print("## Contrôles")
for n in ("ref", "ref_rr06", "ref_rr08", "ref_h"):
    d = N[n]
    print(f"{n}: R0 {d['R0_m']:.5f} coût {d['coe_mUSD_kWh_1990']:.3f} Pinj {d['Pinj_MW']:.2f} Pfus {d['Pfus_MW']:.2f} B_pk {bpk(d,14):.3f}")
print("ref de 005 :", V["005"]["ref"]["R0_m"], V["005"]["ref"]["coe_mUSD_kWh_1990"])

RH, RL, RV = N["ref_h"], N["ref"], V["007"]["ref"]
print("\n## Champ TF (005)\n" + ENT)
for et in ("10", "10_5", "11", "11_5", "12", "15", "16", "17", "18", "20"):
    p = float(et.replace("_", "."))
    ligne("h_b" + et, N["h_b" + et], RH, RV, V["005"].get("b" + et), p)
for et in ("15", "16", "17", "18", "20"):
    ligne("l_b" + et, N["l_b" + et], RL, plafond=float(et))
for et in ("10", "10_5", "11", "11_5", "12", "15"):
    p = float(et.replace("_", ".")); print(f"  005 b{et}: B_pk {bpk(V['005']['b'+et], p):.3f}")
print(f"  ref_h B_pk {bpk(RH,14):.3f} ; ref B_pk {bpk(RL,14):.3f}")

print("\n## hfact max (007)\n" + ENT)
for et in ("1_25", "1_3", "1_35", "1_4", "1_5"):
    ligne("h_hf" + et, N["h_hf" + et], RH, RV, V["007"].get("h" + et))
    ligne("l_hf" + et, N["l_hf" + et], RL)
print("\n## hfact bas (009)\n" + ENT)
for v in (118, 116, 114, 112, 110, 108, 106, 104, 102, 100, 95, 90, 85, 80, 75, 70, 65, 60):
    ligne(f"h_c{v:03d}", N[f"h_c{v:03d}"], RH, RV, V["009"].get(f"c{v:03d}"))
print("\n## q95 min et densité (014)\n" + ENT)
for et in ("2_75", "2_5", "2_25", "2_0"):
    ligne("h_q" + et, N["h_q" + et], RH, RV, V["014"].get("q" + et))
    ligne("l_q" + et, N["l_q" + et], RL)
for et in ("1_1", "1_2", "1_4", "1_6", "2_0"):
    ligne("h_dnh" + et, N["h_dnh" + et], RH, RV, V["014"].get("dnh" + et))
    ligne("l_dnh" + et, N["l_dnh" + et], RL)

print("\n## Puissance et q95 2,5 à 1000 MWe (015)")
for n in ("p500", "p600", "p700", "p800", "p900", "p925", "p950", "p975", "p1000", "p1000_q25"):
    d = N[n]
    print(f"{n}: R0 {d['R0_m']:.5f} coût {d['coe_mUSD_kWh_1990']:.3f} Pinj {d['Pinj_MW']:.2f} H {d['H']:.3f} q95 {sol(d,'q95'):.3f} Pfus {d['Pfus_MW']:.1f}")
a, b = N["p1000"], N["p1000_q25"]
print(f"037 q95 2,5 à 1000 MWe : ΔR0 {pct(b['R0_m'], a['R0_m']):+.2f} %, Δcoût {pct(b['coe_mUSD_kWh_1990'], a['coe_mUSD_kWh_1990']):+.2f} %")
a, b = V["015"]["g1000"], V["015"]["g1000_q25"]
print(f"015 q95 2,5 à 1000 MWe : ΔR0 {pct(b['R0_m'], a['R0_m']):+.2f} %, Δcoût {pct(b['coe_mUSD_kWh_1990'], a['coe_mUSD_kWh_1990']):+.2f} %")

print("\n## Contraintes actives : différences avec la référence de la même branche")
def diff(d, r):
    A, B = set(d["actives"]), set(r["actives"])
    return sorted(A - B), sorted(B - A)
for n, d in N.items():
    r = RL if n.startswith("l_") or n.startswith("p") or n == "ref" else RH
    if not d.get("faisable"): continue
    plus, moins = diff(d, r)
    if plus or moins:
        print(f"{n}: + {plus} ; − {moins}")
print("\nactives ref_h :", sorted(RH["actives"]))
print("actives ref   :", sorted(RL["actives"]))
print("\n## Échec h_c060")
d = N["h_c060"]; print("ifail", d["ifail"], "violées", d["violees"], "bornes", d["bornes_atteintes"])
