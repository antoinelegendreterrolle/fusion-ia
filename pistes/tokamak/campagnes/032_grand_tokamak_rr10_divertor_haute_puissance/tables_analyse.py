"""Tables de l'analyse de la campagne 032 (A-05f3), lues dans resultats.jsonl de 032, 030 et 022."""
import json, pathlib
H = pathlib.Path(__file__).resolve().parent
def charge(d):
    return {r["nom"]: r for r in map(json.loads, open(H.parent / d / "resultats.jsonl"))}
c32, c30, c22 = charge(H.name), charge("030_grand_tokamak_rr10_haute_puissance"), charge("022_prix_divertor")
def marge(r, nom):
    for c in r.get("contraintes", []):
        if c["nom"].startswith(nom):
            return c["marge"]
def ligne(r):
    return (f'{r["nom"]:12s} ifail {r.get("ifail")} R0 {r["R0_m"]:.4f} Pnet {r["Pnet_MW"]:.2f} coût {r["coe_mUSD_kWh_1990"]:.2f} '
            f'B0 {r["B0_T"]:.3f} H {r["H"]:.4f} Pinj {r["Pinj_MW"]:.2f} Ploss {r["Ploss_MW"]:.2f} '
            f'mPLH {marge(r,"Pₛₑₚ > Pₗₕ"):+.4f} mDiv {marge(r,"(PₛₑₚBₜ"):+.2e} mTauA {marge(r,"Alpha to energy"):+.2e} mPnet {marge(r,"Net electric"):+.2e}')
print("== contrôles 032 vs 030")
for n in ["p400", "p400_rr10", "r1100", "f1130", "r1100_pd12", "r1100_pd14"]:
    print(f'{n:12s} 032 R0 {c32[n]["R0_m"]:.5f} coût {c32[n]["coe_mUSD_kWh_1990"]:.3f} | 030 R0 {c30[n]["R0_m"]:.5f} coût {c30[n]["coe_mUSD_kWh_1990"]:.3f}')
for chaine in (["r1100","f1110","f1120","f1130","g1135","g1140"],
               ["r1100_pd12"]+[f"d12_{p}" for p in range(1125,1301,25)],
               ["r1100_pd14"]+[f"d14_{p}" for p in range(1125,1401,25)],
               ["f1130","f1130_pd12","f1130_pd14"]):
    print("==")
    for n in chaine: print(ligne(c32[n]))
print("== comparaison à 022 (rr 0,6)")
for p, n22, n32 in [(1200,"g1200","d12_1200"),(1200,"g1200_pd12","d12_1200"),(1200,"g1200_pd14","d14_1200"),
                    (1350,"h1350","d14_1350"),(1350,"h1350_pd12","d14_1350"),(1350,"h1350_pd14","d14_1350")]:
    a, b = c22[n22], c32[n32]
    print(f'{p} {n22:11s} R0 {a["R0_m"]:.4f} coût {a["coe_mUSD_kWh_1990"]:.2f} | {n32:9s} R0 {b["R0_m"]:.4f} coût {b["coe_mUSD_kWh_1990"]:.2f} '
          f'| ΔR0 {100*(b["R0_m"]/a["R0_m"]-1):+.2f} % Δcoût {100*(b["coe_mUSD_kWh_1990"]/a["coe_mUSD_kWh_1990"]-1):+.2f} %')
print("== violées des non faisables")
for n in ["g1140","d12_1300","d14_1400"]:
    r = c32[n]
    print(n, [(c["nom"][:30], round(c["marge"],5)) for c in r["contraintes"] if c["marge"] < -1e-6])
