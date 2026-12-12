"""Tables de l'analyse de la campagne 033 (A-05f4), lues dans resultats.jsonl de 033 et 032."""
import json, pathlib
H = pathlib.Path(__file__).resolve().parent
def charge(d):
    return {r["nom"]: r for r in map(json.loads, open(H.parent / d / "resultats.jsonl"))}
c33, c32 = charge(H.name), charge("032_grand_tokamak_rr10_divertor_haute_puissance")
def marge(r, nom):
    for c in r.get("contraintes", []):
        if c["nom"].startswith(nom):
            return c["marge"]
    return float("nan")
def ligne(r):
    return (f'{r["nom"]:10s} faisable {r.get("faisable")!s:5s} ifail {r.get("ifail")} R0 {r["R0_m"]:.4f} Pnet {r["Pnet_MW"]:.2f} coût {r["coe_mUSD_kWh_1990"]:.2f} '
            f'B0 {r["B0_T"]:.3f} H {r["H"]:.4f} Pinj {r["Pinj_MW"]:.2f} '
            f'mPLH {marge(r,"Pₛₑₚ > Pₗₕ"):+.4f} mDiv {marge(r,"(PₛₑₚBₜ"):+.2e} mTauA {marge(r,"Alpha to energy"):+.2e} mPnet {marge(r,"Net electric"):+.2e}')
print("== contrôles 033 vs 032")
for n in ["p400", "p400_rr10", "r1100", "f1130", "g1135", "r1100_pd12", "d12_1275", "r1100_pd14", "d14_1375"]:
    print(f'{n:12s} 033 R0 {c33[n]["R0_m"]:.5f} coût {c33[n]["coe_mUSD_kWh_1990"]:.3f} | 032 R0 {c32[n]["R0_m"]:.5f} coût {c32[n]["coe_mUSD_kWh_1990"]:.3f}')
for chaine in (["g1135"] + [f"h{p}" for p in range(1136, 1141)],
               ["d12_1275"] + [f"e12_{p}" for p in range(1280, 1326, 5)],
               ["d14_1375"] + [f"e14_{p}" for p in range(1380, 1501, 5)]):
    print("==")
    for n in chaine: print(ligne(c33[n]))
print("== violées des non faisables")
for n, r in c33.items():
    if not r.get("faisable"):
        print(n, [(c["nom"][:30], round(c["marge"], 5)) for c in r.get("contraintes", []) if c["marge"] < -1e-6])
