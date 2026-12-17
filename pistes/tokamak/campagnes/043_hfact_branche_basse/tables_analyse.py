"""043 — tableaux de analyse.md, depuis resultats.csv (python -I tables_analyse.py).
Sorties TORAX lues dans ../../torax/a11h_coherence/*_scie_*.json."""
import csv, glob, json, os
ICI = os.path.dirname(os.path.abspath(__file__))
R = {r['nom']: r for r in csv.DictReader(open(os.path.join(ICI, 'resultats.csv')))}
R42 = {r['nom']: r for r in csv.DictReader(open(os.path.join(ICI, '..', '042_hfact_coherence_torax', 'resultats.csv')))}
g = lambda r, k: float(r[k])
f = lambda x, n: f'{x:.{n}f}'.replace('.', ',')
# 0. contrôles au bit près avec 042
communs = sorted(set(R) & set(R42))
diff = [n for n in communs if R[n]['R0_m'] != R42[n]['R0_m'] or R[n]['coe_mUSD_kWh_1990'] != R42[n]['coe_mUSD_kWh_1990']]
print(f'Contrôle 042 : {len(communs)} configurations communes, {len(diff)} différentes (R0 ou coût) : {diff}')
print(f"faisables : {sum(r['faisable'] == 'True' for r in R.values())}/{len(R)}\n")
# 1. branche basse vs branche Pinj 200 MW
print('| H | `m_c` R0 (m) | `m_c` coût | `m_c` Pinj (MW) | `m_c` Pfus (MW) | `h_c` R0 (m) | `h_c` coût | `h_c` Pinj (MW) | ΔR0 | Δcoût |\n|---|---|---|---|---|---|---|---|---|---|')
for h in range(75, 86):
    m = R[f'm_c{h:03d}']; hh = R.get(f'h_c{h:03d}')
    lig = f"| {f(g(m,'H'),2)} | {f(g(m,'R0_m'),5)} | {f(g(m,'coe_mUSD_kWh_1990'),2)} | {f(g(m,'Pinj_MW'),2)} | {f(g(m,'Pfus_MW'),1)} |"
    if hh:
        lig += (f" {f(g(hh,'R0_m'),5)} | {f(g(hh,'coe_mUSD_kWh_1990'),2)} | {f(g(hh,'Pinj_MW'),2)} |"
                f" {100*(g(m,'R0_m')/g(hh,'R0_m')-1):+.2f} % | {100*(g(m,'coe_mUSD_kWh_1990')/g(hh,'coe_mUSD_kWh_1990')-1):+.2f} % |")
    else:
        lig += ' – | – | – | – | – |'
    print(lig)
ref, ref_h = R['ref'], R['ref_h']
print(f"\nH = 1,2 : ref (Pinj {f(g(ref,'Pinj_MW'),2)}) R0 {f(g(ref,'R0_m'),5)}, coût {f(g(ref,'coe_mUSD_kWh_1990'),2)} ; "
      f"ref_h (Pinj {f(g(ref_h,'Pinj_MW'),2)}) R0 {f(g(ref_h,'R0_m'),5)}, coût {f(g(ref_h,'coe_mUSD_kWh_1990'),2)} ; "
      f"Δcoût ref/ref_h {100*(g(ref,'coe_mUSD_kWh_1990')/g(ref_h,'coe_mUSD_kWh_1990')-1):+.2f} %")
# 2. écart TORAX/PROCESS et point d'écart nul
TX = {}
for fi in glob.glob(os.path.join(ICI, '..', '..', 'torax', 'a11h_coherence', 'm_c*_scie_*.json')):
    d = json.load(open(fi)); TX[d['source']['nom']] = 100 * (d['torax']['Pfus_MW_moy2'] / d['process']['Pfus_MW'] - 1)
pts = sorted((g(R[n], 'H'), e, n) for n, e in TX.items())
print('\nÉcarts TORAX/PROCESS (branche basse) :', ', '.join(f'{n} {e:+.2f} %' for _, e, n in pts))
for (h1, e1, n1), (h2, e2, n2) in zip(pts, pts[1:]):
    if e1 > 0 >= e2:
        h0 = h1 + (h2 - h1) * e1 / (e1 - e2)
        k = int(round(100 * h0 - 0.5)); a, b = R[f'm_c{k:03d}'], R[f'm_c{k+1:03d}']
        t = (h0 - g(a, 'H')) / (g(b, 'H') - g(a, 'H'))
        r0 = g(a, 'R0_m') + t * (g(b, 'R0_m') - g(a, 'R0_m')); c = g(a, 'coe_mUSD_kWh_1990') + t * (g(b, 'coe_mUSD_kWh_1990') - g(a, 'coe_mUSD_kWh_1990'))
        print(f'Écart nul entre {n1} et {n2} : H ≈ {h0:.4f} ; R0 ≈ {r0:.3f} m ({100*(r0/g(ref,"R0_m")-1):+.1f} % contre ref), '
              f'coût ≈ {c:.1f} ({100*(c/g(ref,"coe_mUSD_kWh_1990")-1):+.1f} % contre ref)')
