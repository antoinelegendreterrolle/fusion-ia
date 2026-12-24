"""Tables de l'analyse de 062 (A-11i). Lancer : python -I tables_analyse.py > tables_analyse.txt"""
import csv, math, os
ICI = os.path.dirname(os.path.abspath(__file__))
lire = lambda p: {x['nom']: x for x in csv.DictReader(open(os.path.join(ICI, p)))}
r = lire('resultats.csv')
o = lire('../043_hfact_branche_basse/resultats.csv')

print('## Contrôle contre 043 (configurations communes)')
communs = [n for n in o if n in r]
for c in ('R0_m', 'coe_mUSD_kWh_1990', 'Pfus_MW'):
    e, n = max((abs(float(r[n][c]) / float(o[n][c]) - 1), n) for n in communs)
    print(f'{c} : écart relatif max {e:.2e} ({n}) sur {len(communs)} configurations')
print('faisables :', sum(x['faisable'] == 'True' for x in r.values()), '/', len(r))

def nom(an, h):
    return f'm_c{h:03d}' if an == 10 else f'an{an:02d}_c{h:03d}'

print('\n## Optimum PROCESS par αn (rapport à αn 1,0)')
print('| H | αn | R0 (m) | Pfus (MW) | coût (mUSD/kWh 1990) | ⟨Te⟩ (keV) | ⟨ne⟩ (1e19) | B0 (T) | Ip (MA) | R0/αn1 | Pfus/αn1 | coût/αn1 |')
print('|---|---|---|---|---|---|---|---|---|---|---|---|')
for h in (75, 77, 80):
    b = r[nom(10, h)]
    for an in (5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15):
        x = r[nom(an, h)]
        f = lambda c: float(x[c]); g = lambda c: float(b[c])
        print(f"| {h/100:.2f} | {an/10:.1f} | {f('R0_m'):.4f} | {f('Pfus_MW'):.1f} | {f('coe_mUSD_kWh_1990'):.2f} | {f('Te_keV'):.3f} | "
              f"{f('ne_m3')/1e19:.4f} | {f('B0_T'):.4f} | {f('Ip_MA'):.3f} | {f('R0_m')/g('R0_m'):.5f} | {f('Pfus_MW')/g('Pfus_MW'):.5f} | "
              f"{f('coe_mUSD_kWh_1990')/g('coe_mUSD_kWh_1990'):.5f} |")

# TORAX sur la géométrie m_c077 (A-11i, A-11k) ; αn 1,0 brut = 1700,9 MW (A-11h)
TORAX = {  # cas : (αn, Pfus MW, source)
    'αn 1,0 brut': (1.0, 1700.910972, '../../torax/a11i_piquage/tableau.md'),
    'αn 1,5 brut': (1.5, 1833.8, '../../torax/a11i_piquage/tableau.md'),
    'αn 0,5 brut': (0.5, 826.0, '../../torax/a11i_piquage/tableau.md'),
    'αn 0,75 brut': (0.75, 848.3, '../../torax/a11k_lissage/tableau.md (A-11j)'),
    'αn 0,75 lissé ρa 0,75': (0.75, 1669.4, '../../torax/a11k_lissage/tableau.md'),
    'αn 0,5 lissé ρa 0,75': (0.5, 1634.6, '../../torax/a11k_lissage/tableau.md'),
}
PENTE, H0 = -2.330, 0.7690  # A-11h, torax/a11i_piquage/tableau.md
def pfus_process(an):  # interpolation linéaire en αn sur la chaîne c077
    a = an * 10; lo = int(math.floor(a + 1e-9)); hi = min(lo + 1, 15)
    p = lambda k: float(r[nom(k, 77)]['Pfus_MW'])
    return p(lo) + (a - lo) * (p(hi) - p(lo))
p1t, p1p = TORAX['αn 1,0 brut'][1], pfus_process(1.0)
print('\n## Écart TORAX(αn, géométrie m_c077) / PROCESS(αn, réoptimisé) et H de cohérence')
print('| cas | Pfus TORAX (MW) | Pfus PROCESS(αn) (MW) | écart | Δ ln écart / αn 1,0 | H de cohérence | décalage |')
print('|---|---|---|---|---|---|---|')
for cas, (an, pt, src) in TORAX.items():
    pp = pfus_process(an)
    d = math.log(pt / pp) - math.log(p1t / p1p)
    hc = H0 - d / PENTE
    print(f'| {cas} | {pt:.1f} | {pp:.1f} | {pt/pp-1:+.2%} | {d:+.4f} | {hc:.4f} | {hc-H0:+.4f} |')

# Ordre de grandeur de l'erreur de géométrie : TORAX tourné sur m_c077 et non sur l'optimum anXX_c077.
# Sensibilité à R0 le long de la branche (A-11h) : d ln(écart) / d R0 = PENTE * dH/dR0
dH = 0.80 - 0.75; dR = float(r['m_c080']['R0_m']) - float(r['m_c075']['R0_m'])
s = PENTE * dH / dR
print(f'\nd ln(écart)/dR0 le long de la branche (H 0,75→0,80) : {s:+.4f} par m')
for an in (5, 15):
    dr = float(r[nom(an, 77)]['R0_m']) - float(r['m_c077']['R0_m'])
    print(f'αn {an/10:.1f} : ΔR0 {dr:+.4f} m → Δ ln écart ≈ {s*dr:+.4f}, ΔH ≈ {-s*dr/PENTE:+.4f} (ordre de grandeur)')

# Coût et R0 au point de cohérence par αn (interpolation linéaire en H entre les chaînes c075, c077, c080 ; extrapolation au-delà de 0,80)
def interp(an, hc, c):
    hs = (0.75, 0.77, 0.80); v = [float(r[nom(an, int(round(h * 100)))][c]) for h in hs]
    i = 0 if hc < 0.77 else 1
    return v[i] + (hc - hs[i]) * (v[i + 1] - v[i]) / (hs[i + 1] - hs[i])
print('\n## Machine au point de cohérence (interpolation en H ; αn 0,75 : chaînes αn 0,7 et 0,8 moyennées)')
print('| cas | H de cohérence | R0 (m) | coût (mUSD/kWh 1990) |')
print('|---|---|---|---|')
for cas in ('αn 1,0 brut', 'αn 1,5 brut', 'αn 0,75 lissé ρa 0,75', 'αn 0,5 lissé ρa 0,75'):
    an, pt, _ = TORAX[cas]; pp = pfus_process(an)
    hc = H0 - (math.log(pt / pp) - math.log(p1t / p1p)) / PENTE
    if an == 0.75:
        R = (interp(7, hc, 'R0_m') + interp(8, hc, 'R0_m')) / 2; C = (interp(7, hc, 'coe_mUSD_kWh_1990') + interp(8, hc, 'coe_mUSD_kWh_1990')) / 2
    else:
        k = int(round(an * 10)); R = interp(k, hc, 'R0_m'); C = interp(k, hc, 'coe_mUSD_kWh_1990')
    print(f'| {cas} | {hc:.4f} | {R:.3f} | {C:.1f} |')
