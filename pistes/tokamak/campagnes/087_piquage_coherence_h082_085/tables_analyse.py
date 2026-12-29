"""Tables de l'analyse de 087 (A-11q). Lancer : python -I tables_analyse.py > tables_analyse.txt"""
import csv, os
ICI = os.path.dirname(os.path.abspath(__file__))
lire = lambda p: {x['nom']: x for x in csv.DictReader(open(os.path.join(ICI, p)))}
r = lire('resultats.csv')
o = lire('../043_hfact_branche_basse/resultats.csv')
v = lire('../062_piquage_coherence/resultats.csv')

print('## Contrôle contre 043 (configurations communes)')
communs = [n for n in o if n in r]
for c in ('R0_m', 'coe_mUSD_kWh_1990', 'Pfus_MW'):
    e, n = max((abs(float(r[n][c]) / float(o[n][c]) - 1), n) for n in communs)
    print(f'{c} : écart relatif max {e:.2e} ({n}) sur {len(communs)} configurations')
for n in ('m_c082', 'm_c085'):
    print(f"{n} : R0 {r[n]['R0_m']} (043 : {o[n]['R0_m']}), coût {r[n]['coe_mUSD_kWh_1990']} (043 : {o[n]['coe_mUSD_kWh_1990']})")
print('faisables :', sum(x['faisable'] == 'True' for x in r.values()), '/', len(r))
print('Pinj max, chaînes an*_c082/c085 et m_c082/c085 :', max(float(x['Pinj_MW']) for k, x in r.items() if k.startswith(('an', 'm_c08')) and k.endswith(('c082', 'c085'))))

nom = lambda an, h: f'm_c{h:03d}' if an == 10 else f'an{an:02d}_c{h:03d}'
print('\n## Optimum PROCESS par αn (rapport à αn 1,0 au même H)')
print('| H | αn | R0 (m) | Pfus (MW) | coût (mUSD/kWh 1990) | ⟨Te⟩ (keV) | ⟨ne⟩ (1e19) | B0 (T) | Ip (MA) | R0/αn1 | Pfus/αn1 | coût/αn1 |')
print('|---|---|---|---|---|---|---|---|---|---|---|---|')
for h in (82, 85):
    b = r[nom(10, h)]
    for an in range(5, 16):
        x = r[nom(an, h)]
        f = lambda c: float(x[c]); g = lambda c: float(b[c])
        print(f"| {h/100:.2f} | {an/10:.1f} | {f('R0_m'):.4f} | {f('Pfus_MW'):.1f} | {f('coe_mUSD_kWh_1990'):.2f} | {f('Te_keV'):.3f} | "
              f"{f('ne_m3')/1e19:.4f} | {f('B0_T'):.4f} | {f('Ip_MA'):.3f} | {f('R0_m')/g('R0_m'):.5f} | {f('Pfus_MW')/g('Pfus_MW'):.5f} | "
              f"{f('coe_mUSD_kWh_1990')/g('coe_mUSD_kWh_1990'):.5f} |")

print('\n## Sensibilité au piquage (αn 1,5 / αn 0,5) par H, chaînes 062 (0,77, 0,80) et 087 (0,82, 0,85)')
print('| H | R0 1,5/0,5 | coût 1,5/0,5 |')
print('|---|---|---|')
for h, src in ((77, v), (80, v), (82, r), (85, r)):
    a, c = src[nom(5, h)], src[nom(15, h)]
    print(f"| {h/100:.2f} | {float(c['R0_m'])/float(a['R0_m']):.5f} | {float(c['coe_mUSD_kWh_1990'])/float(a['coe_mUSD_kWh_1990']):.5f} |")
