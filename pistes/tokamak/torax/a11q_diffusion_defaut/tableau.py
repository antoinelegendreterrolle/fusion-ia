"""A-11q — Tableau : contrôles, écarts TORAX/PROCESS et H de cohérence par αn avec la diffusion du courant par défaut.

Lit les `q_*.json` de ce dossier, `../a11p_audit_facteur200/p_m_c077_bascule50.json` (contrôle) et les
`resultats.csv` des campagnes 043, 062, 087 et 037 (R0, coût). H de cohérence : zéro de ln(Pfus TORAX / Pfus PROCESS),
linéaire en H entre les deux points qui l'encadrent, sinon extrapolé depuis les deux derniers (signalé).
Sortie : tableau.txt.
"""
import csv, json, math, os

ICI = os.path.dirname(os.path.abspath(__file__))
CAMP = os.path.join(ICI, '..', '..', 'campagnes')
L = []


def j(n):
    return json.load(open(os.path.join(ICI, n)))


def csvl(c):
    return {r['nom']: r for r in csv.DictReader(open(os.path.join(CAMP, c, 'resultats.csv')))}


ref = j('../a11p_audit_facteur200/p_m_c077_bascule50.json')['Pfus_MW']['moy']
q77 = j('q_m_c077_an1.00.json')['Pfus_MW']['moy']
L.append('## Contrôle du défaut (m_c077, αn 1,0, fenêtre 75-100 s)')
L.append(f'cas_q.py (défaut A-11q) : {q77!r} MW ; A-11p cas_p.py --t_bascule 50 : {ref!r} MW ; identique : {q77 == ref}')
L.append('')


def coherence(pts):
    """pts : liste (H, ecart). Renvoie (H0, mode)."""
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


c043, c062 = csvl('043_hfact_branche_basse'), csvl('062_piquage_coherence')
c087 = csvl('087_piquage_coherence_h082_085')
R0ref, COEref = float(c043['ref']['R0_m']), float(c043['ref']['coe_mUSD_kWh_1990'])
series = {
    '0,5': [('an05_c077', 0.77), ('an05_c080', 0.80), ('an05_c082', 0.82), ('an05_c085', 0.85)],
    '1,0': [('m_c077', 0.77), ('m_c080', 0.80), ('m_c082', 0.82), ('m_c085', 0.85)],
    '1,5': [('an15_c077', 0.77), ('an15_c080', 0.80), ('an15_c082', 0.82), ('an15_c085', 0.85)],
}
L.append('## Écart Pfus TORAX (moyenne 75-100 s) / PROCESS, machine de 400 MWe, branche Pinj 75 MW')
L.append('| αn | point | H | Pfus PROCESS (MW) | Pfus TORAX (MW) | écart | H98 TORAX | ⟨Te⟩ TORAX (keV) | période scie (s) | q0 moy |')
L.append('|---|---|---|---|---|---|---|---|---|---|')
res = {}
serie_pts = {}
for an, lst in series.items():
    pts = []
    for nom, h in lst:
        d = j(f'q_{nom}_an{an.replace(",", ".")}0.json')
        e = d['ecart_torax_process']
        pts.append((h, e))
        L.append(f'| {an} | {nom} | {h:.2f} | {d["process"]["Pfus_MW"]:.2f} | {d["Pfus_MW"]["moy"]:.2f} | {100*e:+.2f} % | '
                 f'{d["H98"]["moy"]:.3f} | {d["Te_vol_keV"]["moy"]:.2f} | {d["periode_mediane_s"]:.2f} | {d["q0"]["moy"]:.3f} |')
    res[an] = coherence(pts)
    serie_pts[an] = pts
L.append('')
L.append('## H de cohérence par αn (zéro de ln(1+écart), linéaire en H)')
L.append('| αn | H de cohérence | mode | Δ vs αn 1,0 | extrapolé depuis H 0,77-0,80 (2026-12-28) | avant A-11q (A-11l) | R0 (m) | coût (mUSD/kWh 1990) | R0 / ref | coût / ref |')
L.append('|---|---|---|---|---|---|---|---|---|---|')
avant = {'0,5': 0.7637, '1,0': 0.7690, '1,5': 0.7834}
for an, (h0, mode) in res.items():
    if an == '1,0':
        rows = [(float(c043[n]['H']), c043[n]) for n in ('m_c080', 'm_c082', 'm_c085')]
    else:
        p = 'an05' if an == '0,5' else 'an15'
        rows = [(float(c062[f'{p}_c{h}']['H']), c062[f'{p}_c{h}']) for h in ('077', '080')]
        rows += [(float(c087[f'{p}_c{h}']['H']), c087[f'{p}_c{h}']) for h in ('082', '085')]
    R0, coe = interp(h0, rows, 'R0_m'), interp(h0, rows, 'coe_mUSD_kWh_1990')
    mode_pc = mode
    hx = coherence([x for x in serie_pts[an] if x[0] <= 0.80])[0]
    L.append(f'| {an} | {h0:.4f} | {mode} | {h0 - res["1,0"][0]:+.4f} | {hx:.4f} | {avant[an]:.4f} | {R0:.3f} ({mode_pc}) | {coe:.1f} | '
             f'{100*(R0/R0ref-1):+.1f} % | {100*(coe/COEref-1):+.1f} % |')
h77 = [(0.77, j('q_m_c077_an1.00.json')['ecart_torax_process']), (0.80, j('q_m_c080_an1.00.json')['ecart_torax_process'])]
L.append('')
L.append(f'Test de l\'extrapolation sur αn 1,0 (depuis H 0,77-0,80 seulement) : {coherence(h77)[0]:.4f} contre {res["1,0"][0]:.4f} interpolé.')
L.append(f'ref (043) : R0 {R0ref} m, coût {COEref} mUSD/kWh.')

L.append('')
L.append('## Échelle de A-11g (campagne 037, branche haute, f_imp = fraction PROCESS − 0,283)')
c037 = csvl('037_relecture_rr10_verrous')
L.append('| point | H | Pinj (MW) | Pfus PROCESS | Pfus TORAX A-11q (75-100 s) | écart A-11q | écart A-11g (facteur 200, 50-100 s) |')
L.append('|---|---|---|---|---|---|---|')
pts = []
for nom, cf in [('h_c065', '0.259'), ('h_c070', '0.263'), ('h_c075', '0.424')]:
    d = j(f'q_{nom}_an1.00.json')
    g = json.load(open(os.path.join(ICI, '..', 'a11g_cartographie_h', f'{nom}_scie_cf{cf}_t100.json')))
    eg = g['torax']['Pfus_MW_moy2'] / g['process']['Pfus_MW'] - 1
    pts.append((d['process']['H'], d['ecart_torax_process']))
    L.append(f'| {nom} | {d["process"]["H"]:.2f} | {float(c037[nom]["Pinj_MW"]):.1f} | {d["process"]["Pfus_MW"]:.2f} | '
             f'{d["Pfus_MW"]["moy"]:.2f} | {100*d["ecart_torax_process"]:+.2f} % | {100*eg:+.2f} % |')
L.append(f'Zéro de l\'écart (branche haute) : H ≈ {coherence(pts)[0]:.4f} ({coherence(pts)[1]}), contre ≈ 0,735 dans A-11g.')
open(os.path.join(ICI, 'tableau.txt'), 'w').write('\n'.join(L) + '\n')
print('\n'.join(L))
