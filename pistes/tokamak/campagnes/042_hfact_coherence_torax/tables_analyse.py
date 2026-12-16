"""042 — tableaux de analyse.md, depuis resultats.csv (python -I tables_analyse.py)."""
import csv, os
ICI = os.path.dirname(os.path.abspath(__file__))
R = {r['nom']: r for r in csv.DictReader(open(os.path.join(ICI, 'resultats.csv')))}
f = lambda k, n: f'{float(k):.{n}f}'.replace('.', ',')
print('| H | config | départ | R0 (m) | coût | Pinj (MW) | Pfus (MW) | ⟨Te⟩ (keV) | B0 (T) |\n|---|---|---|---|---|---|---|---|---|')
for h in range(70, 76):
    for p in ('h_c', 'm_c', 'd_c'):
        r = R.get(f'{p}{h:03d}')
        if r:
            print(f"| {f(r['H'],2)} | `{r['nom']}` | `{r['depart_de']}` | {f(r['R0_m'],5)} | {f(r['coe_mUSD_kWh_1990'],2)} | {f(r['Pinj_MW'],2)} | {f(r['Pfus_MW'],1)} | {f(r['Te_keV'],3)} | {f(r['B0_T'],3)} |")
print()
for a, b in [('d_c070', 'h_c070'), ('d_c071', 'm_c071'), ('d_c072', 'm_c072'), ('d_c073', 'm_c073'), ('d_c074', 'm_c074'), ('m_c075', 'h_c075')]:
    ra, rb = R[a], R[b]
    print(f"{a} vs {b} : ΔR0 {100*(float(ra['R0_m'])/float(rb['R0_m'])-1):+.3f} %, Δcoût {100*(float(ra['coe_mUSD_kWh_1990'])/float(rb['coe_mUSD_kWh_1990'])-1):+.3f} %")
ref = R['ref']
for n in ('h_c070', 'm_c073', 'm_c075', 'h_c075'):
    print(f"{n} vs ref : ΔR0 {100*(float(R[n]['R0_m'])/float(ref['R0_m'])-1):+.2f} %, Δcoût {100*(float(R[n]['coe_mUSD_kWh_1990'])/float(ref['coe_mUSD_kWh_1990'])-1):+.2f} %")
