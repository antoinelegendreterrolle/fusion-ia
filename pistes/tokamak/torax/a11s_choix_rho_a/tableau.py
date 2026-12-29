"""A-11s — Tableau : contrôle, calculs à ρ_a 0,575 (αn 0,5-0,9, H 0,80 / 0,82 / 0,85), hystérésis, H de cohérence par αn.

Lit les `s_*.json` de ce dossier, `../a11r_seuil_decrochage/r_*.json` (contrôle, ρ_a 0,75), `../a11q_diffusion_defaut/q_*.json`
(αn 1,0 et 1,5, non lissés) et les `resultats.csv` des campagnes 062, 087 (R0, coût), 043 (ref).
H de cohérence : zéro de ln(1 + écart), linéaire en H entre les deux points qui l'encadrent (fonction de `../a11q_diffusion_defaut/tableau.py`).
État bas = écart < −20 % (A-11r). Sortie : tableau.txt.
"""
import csv, json, math, os

ICI = os.path.dirname(os.path.abspath(__file__))
CAMP = os.path.join(ICI, '..', '..', 'campagnes')
L = []


def j(n):
    return json.load(open(os.path.join(ICI, n)))


def csvl(c):
    return {r['nom']: r for r in csv.DictReader(open(os.path.join(CAMP, c, 'resultats.csv')))}


def coherence(pts):
    pts = sorted(pts)
    y = [(h, math.log(1 + e)) for h, e in pts]
    for (h1, y1), (h2, y2) in zip(y, y[1:]):
        if y1 >= 0 >= y2:
            return h1 + (h2 - h1) * y1 / (y1 - y2), 'interpolé'
    (h1, y1), (h2, y2) = y[-2:]
    return h1 + (h2 - h1) * y1 / (y1 - y2), 'EXTRAPOLÉ'


def interp(h0, rows, cle):
    rows = sorted(rows)
    for (h1, r1), (h2, r2) in zip(rows, rows[1:]):
        if h1 <= h0 <= h2:
            a, b = float(r1[cle]), float(r2[cle])
            return a + (b - a) * (h0 - h1) / (h2 - h1)
    (h1, r1), (h2, r2) = rows[-2:]
    a, b = float(r1[cle]), float(r2[cle])
    return a + (b - a) * (h0 - h1) / (h2 - h1)


def ligne(nom, d):
    e = d['qlknn_final']['entrees'] if 'qlknn_final' in d else None
    etat = 'BAS' if d['ecart_torax_process'] < -0.20 else 'haut'
    ane = f"{e['Ane'][-3]:.3f}" if e else '—'
    ati = f"{e['Ati'][-3]:.2f}" if e else '—'
    return (f"| {nom} | {d['process']['H']:.3f} | {d['process']['alphan']:.1f} | {d['reglages'].get('rho_a', '—')} | "
            f"{d['process']['Pfus_MW']:.2f} | {d['Pfus_MW']['moy']:.2f} | {100 * d['ecart_torax_process']:+.2f} % | {etat} | "
            f"{d['H98']['moy']:.3f} | {d['Te_vol_keV']['moy']:.2f} | {ane} | {ati} | {100 * d['amplitude_W_fenetre']:.2f} % | "
            f"{d['periode_mediane_s']:.2f} |")


c = j('s_an05_c085_an0.50_ra0.7500.json')['Pfus_MW']['moy']
r = j('../a11r_seuil_decrochage/r_an05_c085_an0.50_ra0.7500.json')['Pfus_MW']['moy']
L.append('## Contrôle (an05_c085, ρ_a 0,75)')
L.append(f'cas_s.py : {c!r} MW ; A-11r cas_r.py : {r!r} MW ; identique : {c == r}')
L.append('')
ENTETE = ('| point | H | αn | ρ_a | Pfus PROCESS (MW) | Pfus TORAX (MW) | écart | état | H98 | ⟨Te⟩ keV | Ane x 0,912 | Ati x 0,912 | '
          'amplitude W 75-100 s | période scie (s) |')
L.append('## Calculs à ρ_a 0,575 (fenêtre 75-100 s)')
L.append(ENTETE)
L.append('|' + '---|' * 14)
c062, c087 = csvl('062_piquage_coherence'), csvl('087_piquage_coherence_h082_085')
c043 = csvl('043_hfact_branche_basse')
R0ref, COEref = float(c043['ref']['R0_m']), float(c043['ref']['coe_mUSD_kWh_1990'])
res, anes = {}, []
for a in (5, 6, 7, 8, 9):
    pts = []
    for h in ('080', '082', '085'):
        nom = f'an0{a}_c{h}'
        d = j(f's_{nom}_an0.{a}0_ra0.5750.json')
        anes.append(d['qlknn_final']['entrees']['Ane'][-3])
        pts.append((d['process']['H'], d['ecart_torax_process']))
        L.append(ligne(nom, d))
    rows = [(float(c062[f'an0{a}_c080']['H']), c062[f'an0{a}_c080'])]
    rows += [(float(c087[f'an0{a}_c{h}']['H']), c087[f'an0{a}_c{h}']) for h in ('082', '085')]
    h0, mode = coherence(pts)
    res[f'0,{a}'] = (h0, mode, interp(h0, rows, 'R0_m'), interp(h0, rows, 'coe_mUSD_kWh_1990'))
L.append('')
L.append(f'Ane relevé par QLKNN (x 0,912) : max {max(anes):.3f} (critère ≤ 8,995) ; min {min(anes):.3f}')
L.append('')
# αn 1,0 et 1,5 : A-11q (non lissés), pour comparaison
for an, p, src in (('1,0', 'm', c043), ('1,5', 'an15', None)):
    pts, rows = [], []
    for h in ('080', '082', '085'):
        nom = f'{p}_c{h}'
        d = j(f'../a11q_diffusion_defaut/q_{nom}_an{an.replace(",", ".")}0.json')
        pts.append((d['process']['H'], d['ecart_torax_process']))
        cc = c043 if p == 'm' else (c062 if h == '080' else c087)
        rows.append((float(cc[nom]['H']), cc[nom]))
    h0, mode = coherence(pts)
    res[an] = (h0, mode, interp(h0, rows, 'R0_m'), interp(h0, rows, 'coe_mUSD_kWh_1990'))
L.append('## Hystérésis (T_e, T_i initiaux = profil final d\'un état bas de A-11r)')
L.append(ENTETE)
L.append('|' + '---|' * 14)
for f, ref in (('s_an05_c085_an0.50_ra0.5750_depr_an05_c085_an0.50_ra0.7500.json', 's_an05_c085_an0.50_ra0.5750.json'),
               ('s_an05_c082_an0.50_ra0.7500_depr_an05_c082_an0.50_ra0.7625.json', '../a11r_seuil_decrochage/r_an05_c082_an0.50_ra0.7500.json')):
    d, d0 = j(f), j(ref)
    L.append(ligne(f.replace('.json', ''), d))
    L.append(ligne('  même point, départ PROCESS (' + os.path.basename(ref).replace('.json', '') + ')', d0))
L.append('')
L.append('## H de cohérence par αn (ρ_a 0,575 pour αn < 1 ; αn 1,0 et 1,5 non lissés, A-11q)')
L.append('| αn | H de cohérence | mode | Δ vs αn 1,0 | avec ρ_a 0,75 (A-11q/A-11r) | R0 (m) | coût (mUSD/kWh 1990) | R0 / ref | coût / ref |')
L.append('|---|---|---|---|---|---|---|---|---|')
avant = {'0,5': '0,8020', '1,0': '0,8171 (non lissé)', '1,5': '0,8384 (non lissé)'}
for an in ('0,5', '0,6', '0,7', '0,8', '0,9', '1,0', '1,5'):
    h0, mode, R0, coe = res[an]
    L.append(f'| {an} | {h0:.4f} | {mode} | {h0 - res["1,0"][0]:+.4f} | {avant.get(an, "—")} | {R0:.3f} | {coe:.1f} | '
             f'{100 * (R0 / R0ref - 1):+.1f} % | {100 * (coe / COEref - 1):+.1f} % |')
hs = [res[a][0] for a in res]
L.append('')
L.append(f'Étendue du H de cohérence sur αn 0,5-1,5 : {min(hs):.4f} à {max(hs):.4f} ; autour de αn 1,0 : '
         f'{min(hs) - res["1,0"][0]:+.4f} / {max(hs) - res["1,0"][0]:+.4f}.')
L.append(f'ref (043) : R0 {R0ref} m, coût {COEref} mUSD/kWh 1990.')
open(os.path.join(ICI, 'tableau.txt'), 'w').write('\n'.join(L) + '\n')
print('\n'.join(L))
