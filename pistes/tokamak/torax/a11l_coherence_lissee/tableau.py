"""A-11l — H de cohérence 0D/1,5D par piquage αn, TORAX sur les optima PROCESS réoptimisés de la campagne 062.
Sortie : tableau.md. Lancer : python -I tableau.py"""
import csv, json, math, os
ICI = os.path.dirname(os.path.abspath(__file__))
T = os.path.join(ICI, '..')
C = {x['nom']: x for x in csv.DictReader(open(os.path.join(T, '..', 'campagnes', '062_piquage_coherence', 'resultats.csv')))}
PENTE, H0 = -2.330, 0.7690  # A-11h (a11i_piquage/tableau.md)
CAS = [  # (libellé, point PROCESS, αn, fichier TORAX)
    ('αn 1,0 brut (A-11h)', 'm_c077', 1.0, 'a11i_piquage/m_c077_an1.00_scie_cf0.348_t100.json'),
    ('αn 1,5 brut, géométrie m_c077 (A-11i)', 'm_c077', 1.5, 'a11i_piquage/m_c077_an1.50_scie_cf0.348_t100.json'),
    ('αn 1,5 brut, optimum an15_c077', 'an15_c077', 1.5, 'a11l_coherence_lissee/an15_c077_an1.50_scie_cf0.348_t100.json'),
    ('αn 0,5 lissé ρa 0,75, géométrie m_c077 (A-11k)', 'm_c077', 0.5, 'a11k_lissage/m_c077_an0.50_ra0.75_scie_cf0.348_t100.json'),
    ('αn 0,5 lissé ρa 0,75, optimum an05_c077', 'an05_c077', 0.5, 'a11l_coherence_lissee/an05_c077_an0.50_ra0.75_scie_cf0.349_t100.json'),
    ('αn 0,5 lissé ρa 0,80, optimum an05_c077', 'an05_c077', 0.5, 'a11l_coherence_lissee/an05_c077_an0.50_ra0.80_scie_cf0.349_t100.json'),
]
PROC_AN = {1.0: 'm_c077', 1.5: 'an15_c077', 0.5: 'an05_c077'}
L = ['# A-11l — H de cohérence par αn sur les optima réoptimisés de 062 (provisoire)', '',
     'Sortie de `tableau.py`. Pfus TORAX : moyenne sur la 2e moitié des 100 s. PROCESS(αn) : optimum de 062 au même αn '
     '(chaîne c077, H 0,77). H de cohérence = 0,7690 − Δ/(−2,330), Δ = ln(écart) − ln(écart à αn 1,0) (pente de A-11h).', '',
     '| cas | point TORAX | R0 PROCESS (m) | ⟨ne⟩ PROCESS (1e19) | f_imp | Pfus TORAX (MW) | Pfus PROCESS(αn) (MW) | écart | H98 TORAX | ⟨Te⟩ TORAX (keV) | ΔW/W 10 % finaux | H de cohérence | décalage |',
     '|---|---|---|---|---|---|---|---|---|---|---|---|---|']
D = {lib: json.load(open(os.path.join(T, f))) for lib, _, _, f in CAS}
e1 = D[CAS[0][0]]['torax']['Pfus_MW_moy2'] / float(C['m_c077']['Pfus_MW'])
for lib, pt, an, f in CAS:
    t = D[lib]['torax']; pp = float(C[PROC_AN[an]]['Pfus_MW'])
    e = t['Pfus_MW_moy2'] / pp
    hc = H0 - (math.log(e) - math.log(e1)) / PENTE
    fi = D[lib]['entrees_torax'].get('rayonnement', {}).get('fraction_P_heating', float('nan'))
    L.append(f"| {lib} | {pt} | {float(C[pt]['R0_m']):.4f} | {float(C[pt]['ne_m3'])/1e19:.4f} | {fi:.3f} | {t['Pfus_MW_moy2']:.1f} | {pp:.1f} | "
             f"{e-1:+.2%} | {t['H98_moy2']:.3f} | {t['Te_vol_keV_moy2']:.2f} | {t['variation_W_dernier_10pc']:.1e} | {hc:.4f} | {hc-H0:+.4f} |")
# Machine au point de cohérence : interpolation linéaire en H entre les chaînes c075, c077, c080 de 062 au même αn
def interp(an, hc, c):
    nm = lambda h: (f'm_c{h:03d}' if an == 10 else f'an{an:02d}_c{h:03d}')
    hs = (0.75, 0.77, 0.80); v = [float(C[nm(int(round(h * 100)))][c]) for h in hs]
    i = 0 if hc < 0.77 else 1
    return v[i] + (hc - hs[i]) * (v[i + 1] - v[i]) / (hs[i + 1] - hs[i])
L += ['', '## Machine cohérente (optima réoptimisés)', '', '| αn | H de cohérence | R0 (m) | coût (mUSD/kWh 1990) |', '|---|---|---|---|']
for lib, an in (('αn 0,5 lissé ρa 0,75, optimum an05_c077', 5), ('αn 1,0 brut (A-11h)', 10), ('αn 1,5 brut, optimum an15_c077', 15)):
    t = D[lib]['torax']; pp = float(C[PROC_AN[an / 10]]['Pfus_MW'])
    hc = H0 - (math.log(t['Pfus_MW_moy2'] / pp) - math.log(e1)) / PENTE
    L.append(f"| {an/10:.1f} | {hc:.4f} | {interp(an, hc, 'R0_m'):.3f} | {interp(an, hc, 'coe_mUSD_kWh_1990'):.1f} |")
L += ['', 'Le cas ρa 0,80 est dans l\'état bas (décrochage de bord de A-11j/A-11k) : il ne définit pas de H de cohérence ; '
      'il place le seuil en ρ_a entre 0,75 et 0,80 sur ce point.']
open(os.path.join(ICI, 'tableau.md'), 'w').write('\n'.join(L) + '\n')
print('\n'.join(L))
