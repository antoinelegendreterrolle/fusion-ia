"""A-11r — Tableau des calculs `r_*.json` (cas_r.py) → tableau.txt.

Par calcul : point PROCESS, ρ_a, écart de fusion TORAX/PROCESS (moyenne 75-100 s), H98, ⟨Te⟩, état (bas si écart
< −20 %), et, au dernier appel de QLKNN, entrées (Ane = R/L_ne, Ati) et flux par mode aux 3 derniers points de la grille
QLKNN (x ≈ 0,912 / 0,937 / 0,962 ; étiquettes corrigées par A-11s, avant : 0,886 / 0,912 / 0,937) et en x ≈ 0,80. Puis H de cohérence à αn 0,5 (zéro de ln(1 + écart), linéaire en H)
pour ρ_a 0,70 (ce dossier) et ρ_a 0,75 (../a11q_diffusion_defaut/q_*.json).
Usage : python -I tableau.py
"""
import glob, json, math, os

ICI = os.path.dirname(os.path.abspath(__file__))
L = []
L.append('nom | αn | H | ρ_a | écart | H98 | <Te> keV | état | Ane(x .912/.937/.962) | Ati(idem) | qi_tem | qi_itg | qe_tem (x .962) | qi_itg x .80')
rows = []
for f in sorted(glob.glob(os.path.join(ICI, 'r_*.json'))):
    r = json.load(open(f))
    pr, q = r['process'], r['qlknn_final']
    e, s = q['entrees'], q['sorties']
    x = e['x']
    i80 = min(range(len(x)), key=lambda k: abs(x[k] - 0.80))
    etat = 'BAS' if r['ecart_torax_process'] < -0.20 else 'haut'
    rows.append((pr['nom'], pr['alphan'], pr['H'], r['reglages']['rho_a'], r['ecart_torax_process'], r))
    L.append(f"{pr['nom']} | {pr['alphan']:.1f} | {pr['H']:.3f} | {r['reglages']['rho_a']:.4f} | "
             f"{100 * r['ecart_torax_process']:+.2f} % | {r['H98']['moy']:.3f} | {r['Te_vol_keV']['moy']:.2f} | {etat} | "
             + '/'.join(f"{v:.2f}" for v in e['Ane'][-3:]) + ' | ' + '/'.join(f"{v:.2f}" for v in e['Ati'][-3:]) + ' | '
             + f"{s['qi_tem'][-1]:.1f} | {s['qi_itg'][-1]:.1f} | {s['qe_tem'][-1]:.1f} | {s['qi_itg'][i80]:.2f} (x {x[i80]:.3f})")


def coherence(points):
    points = sorted(points)
    for (h1, e1), (h2, e2) in zip(points, points[1:]):
        y1, y2 = math.log(1 + e1), math.log(1 + e2)
        if y1 >= 0 > y2:
            return h1 + (h2 - h1) * y1 / (y1 - y2)
    return None


L.append('')
p70 = [(h, e) for n, a, h, ra, e, _ in rows if a == 0.5 and abs(ra - 0.70) < 1e-9]
p75 = []
for f in glob.glob(os.path.join(ICI, '..', 'a11q_diffusion_defaut', 'q_an05_c0*_an0.50.json')):
    r = json.load(open(f))
    p75.append((r['process']['H'], r['ecart_torax_process']))
L.append('H de cohérence αn 0,5, ρ_a 0,70 : points ' + ', '.join(f'H {h:.3f} {100 * e:+.2f} %' for h, e in sorted(p70))
         + f' → {coherence(p70):.4f}')
L.append('H de cohérence αn 0,5, ρ_a 0,75 (A-11q) : points ' + ', '.join(f'H {h:.3f} {100 * e:+.2f} %' for h, e in sorted(p75))
         + f' → {coherence(p75):.4f}')

# Balayage en H à αn 0,5, ρ_a 0,75 : A-11q (H 0,77-0,85) + campagne 088 (H 0,825-0,845, ce dossier).
L.append('')
L.append('Balayage en H, αn 0,5, ρ_a 0,75 (A-11q q_*.json + r_*.json de la campagne 088) :')
L.append('H | source | écart | H98 | <Te> keV | état | Ane x .912 | Ati x .912 | amplitude W 75-100 s | période dents de scie s')
bal = []
for f in glob.glob(os.path.join(ICI, '..', 'a11q_diffusion_defaut', 'q_an05_c0*_an0.50.json')):
    r = json.load(open(f))
    bal.append((r['process']['H'], 'A-11q ' + r['process']['nom'], r))
for f in glob.glob(os.path.join(ICI, 'r_an05_c0*_an0.50_ra0.7500.json')):
    r = json.load(open(f))
    if r['process']['campagne'].startswith('088'):
        bal.append((r['process']['H'], '088 ' + r['process']['nom'], r))
for h, src, r in sorted(bal, key=lambda t: t[0]):
    e = r.get('qlknn_final', {}).get('entrees')
    ane = f"{e['Ane'][-3]:.2f}" if e else '—'
    ati = f"{e['Ati'][-3]:.2f}" if e else '—'
    etat = 'BAS' if r['ecart_torax_process'] < -0.20 else 'haut'
    L.append(f"{h:.3f} | {src} | {100 * r['ecart_torax_process']:+.2f} % | {r['H98']['moy']:.3f} | {r['Te_vol_keV']['moy']:.2f} | "
             f"{etat} | {ane} | {ati} | {100 * r['amplitude_W_fenetre']:.2f} % | {r['periode_mediane_s']:.2f}")
hs = sorted(bal, key=lambda t: t[0])
for (h1, s1, r1), (h2, s2, r2) in zip(hs, hs[1:]):
    if (r1['ecart_torax_process'] < -0.20) != (r2['ecart_torax_process'] < -0.20):
        L.append(f'→ seuil en H (ρ_a 0,75, αn 0,5) entre {h1:.3f} ({100 * r1["ecart_torax_process"]:+.2f} %) et {h2:.3f} ({100 * r2["ecart_torax_process"]:+.2f} %)')
open(os.path.join(ICI, 'tableau.txt'), 'w').write('\n'.join(L) + '\n')
print('\n'.join(L))
