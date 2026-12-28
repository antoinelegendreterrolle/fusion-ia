"""Relecture A-11p (PR #8) — recalcul indépendant, à partir des JSON bruts et de 043/resultats.csv.

1. Recompte des crashs et des périodes depuis `serie` (pas < 1e-4 s), sans passer par les statistiques du JSON.
2. Moyenne de Pfus sur un nombre ENTIER de cycles (du premier au dernier crash de la fenêtre) : biais de phase
   de la fenêtre fixe 75-100 s.
3. H de cohérence par trois méthodes : linéaire 0,80-0,82 (comme la PR), moindres carrés linéaires sur les 4 points,
   polynôme de degré 2 ; et avec les moyennes « cycles entiers ».
4. R0 et coût (coe_mUSD_kWh_1990) interpolés directement dans 043/resultats.csv, contre `ref`.
5. Calculs de relecture `p_*_rel_*.json` (bascule 20 s / 50 s / 80 s, fenêtre longue) s'ils existent.
Usage : python -I relecture.py > relecture.txt
"""
import csv, glob, json, os
import numpy as np

ICI = os.path.dirname(os.path.abspath(__file__))
P = os.path.join(ICI, '..')
CSV = os.path.join(P, '..', '..', 'campagnes', '043_hfact_branche_basse', 'resultats.csv')
lig = {r['nom']: r for r in csv.DictReader(open(CSV))}


def analyse(f):
    d = json.load(open(f))
    s = d['serie']
    t, pf = np.array(s['t']), np.array(s['Pfus_MW'])
    sous = d['n_pas'] > len(t)
    t0 = d['fenetre_debut_s']
    cr = np.where(np.r_[False, np.diff(t) < 1e-4])[0]
    crf = cr[t[cr] >= t0]
    out = {'n_crash': len(crf), 'sous_echant': sous}
    out['periode'] = float(np.median(np.diff(t[crf]))) if len(crf) > 1 else None
    i = np.searchsorted(t, t0)
    w = np.diff(t[i - 1:])
    out['moy_fen'] = float(np.sum(pf[i:] * w) / np.sum(w))
    if len(crf) >= 2:
        a, b = crf[0], crf[-1]
        w2 = np.diff(t[a:b + 1])
        out['moy_cycles'] = float(np.sum(pf[a + 1:b + 1] * w2) / np.sum(w2))
        out['cycles'] = len(crf) - 1
    else:
        out['moy_cycles'] = None
    return d, out


print('1-2) Recompte depuis `serie` ; moyenne sur fenêtre fixe et sur cycles entiers')
print('fichier | crashs (JSON / recompte) | période JSON / recompte s | Pfus fenêtre JSON / recalculée | Pfus cycles entiers (nb) | écart cycles/fenêtre')
R = {}
for f in sorted(glob.glob(os.path.join(P, 'p_*.json')) + glob.glob(os.path.join(ICI, 'p_*.json'))):
    d, o = analyse(f)
    n = os.path.basename(f)
    R[n] = (d, o)
    pj = d['periode_mediane_s']
    mc = o['moy_cycles']
    print(f"{n} | {d['n_crash_fenetre']} / {o['n_crash']}{' (série sous-échantillonnée)' if o['sous_echant'] else ''} | "
          f"{pj if pj is None else round(pj, 3)} / {o['periode'] if o['periode'] is None else round(o['periode'], 3)} | "
          f"{d['Pfus_MW']['moy']:.1f} / {o['moy_fen']:.1f} | {'—' if mc is None else f'{mc:.1f} ({o['cycles']})'} | "
          f"{'—' if mc is None else f'{100*(mc/o['moy_fen']-1):+.2f} %'}")

print()
print('3) H de cohérence (écart TORAX/PROCESS nul), Pfus PROCESS lue dans 043/resultats.csv')
H, e_fen, e_cyc = [], [], []
for c in ('m_c077', 'm_c080', 'm_c082', 'm_c085'):
    d, o = R[f'p_{c}_bascule50.json']
    pp = float(lig[c]['Pfus_MW'])
    H.append(float(lig[c]['H']))
    e_fen.append(o['moy_fen'] / pp - 1)
    e_cyc.append(o['moy_cycles'] / pp - 1)
    print(f"{c} | H {H[-1]:.4f} | Pfus PROCESS {pp:.2f} | écart fenêtre {100*e_fen[-1]:+.2f} % | écart cycles entiers {100*e_cyc[-1]:+.2f} %")
H = np.array(H)


def zero(e, meth):
    e = np.array(e)
    if meth == 'lin_080_082':
        return H[1] + (H[2] - H[1]) * e[1] / (e[1] - e[2])
    if meth == 'mc_lin_4pts':
        a, b = np.polyfit(H, e, 1)
        return -b / a
    c = np.polyfit(H, e, 2)
    r = [x.real for x in np.roots(c) if abs(x.imag) < 1e-12 and 0.77 <= x.real <= 0.85]
    return r[0]


Hs = {}
for lab, e in (('fenêtre', e_fen), ('cycles entiers', e_cyc)):
    for m in ('lin_080_082', 'mc_lin_4pts', 'quad_4pts'):
        Hs[(lab, m)] = zero(e, m)
        print(f"H0 {lab:15s} {m:12s} : {Hs[(lab, m)]:.4f}")

print()
print('4) R0 et coût interpolés dans 043/resultats.csv (linéaire en H entre les points m_c voisins)')
mc = sorted([(float(r['H']), float(r['R0_m']), float(r['coe_mUSD_kWh_1990'])) for n, r in lig.items()
             if n.startswith('m_c') and r['faisable'] == 'True'])
hh, rr, cc = map(np.array, zip(*mc))
ref = lig['ref']
R0r, Cr = float(ref['R0_m']), float(ref['coe_mUSD_kWh_1990'])
print(f"ref : R0 {R0r:.5f} m, coût {Cr:.2f}")
for h in sorted({round(v, 4) for v in Hs.values()} | {0.769}):
    r0, c0 = np.interp(h, hh, rr), np.interp(h, hh, cc)
    print(f"H {h:.4f} : R0 {r0:.3f} m ({100*(r0/R0r-1):+.1f} %), coût {c0:.1f} ({100*(c0/Cr-1):+.1f} %)")

print()
print('5) Calculs de relecture (exécution différente) : sensibilité à l\'instant de bascule et à la fenêtre')
for n in sorted(R):
    if '_rel_' not in n:
        continue
    d, o = R[n]
    pp = d['process']['Pfus_MW']
    rg = d['reglages']
    print(f"{n} | bascule {rg['t_bascule']} s | fenêtre {d['fenetre_debut_s']:.0f}-{d['t_final_atteint_s']:.0f} s | "
          f"Pfus {d['Pfus_MW']['moy']:.1f} (cycles entiers {o['moy_cycles']:.1f}) | écart PROCESS {100*(d['Pfus_MW']['moy']/pp-1):+.2f} % | "
          f"q0 {d['q0']['moy']:.3f} | Te0 {d['Te0_keV']['moy']:.2f} | {o['n_crash']} crashs, période {o['periode']:.2f} s | {d['erreur_torax']}")

print()
print('6) Invariance par translation (bascule 80 s contre 50 s) et H de cohérence avec la correction de fenêtre longue de m_c080')
a = json.load(open(os.path.join(ICI, 'p_m_c082_rel_bascule50.json')))['serie']
b = json.load(open(os.path.join(ICI, 'p_m_c082_rel_bascule80.json')))['serie']
ta, pa, tb, pb = map(np.array, (a['t'], a['Pfus_MW'], b['t'], b['Pfus_MW']))
m = ta > 50.01
print(f"max |Pfus_80(t+30) - Pfus_50(t)| / Pfus_50 : {100*np.max(np.abs(np.interp(ta[m] + 30, tb, pb) - pa[m]) / pa[m]):.2f} %")
m = (ta > 40) & (ta < 50)
print(f"plateau facteur 200 (40-50 s) : Pfus {pa[m].min():.1f}-{pa[m].max():.1f} MW")
corr = R['p_m_c080_rel_bascule50_t200.json'][0]['Pfus_MW']['moy'] / R['p_m_c080_bascule50.json'][0]['Pfus_MW']['moy']
e80 = R['p_m_c080_rel_bascule50_t200.json'][0]['Pfus_MW']['moy'] / float(lig['m_c080']['Pfus_MW']) - 1
e82 = R['p_m_c082_bascule50.json'][0]['Pfus_MW']['moy'] * corr / float(lig['m_c082']['Pfus_MW']) - 1
h0 = H[1] + (H[2] - H[1]) * e80 / (e80 - e82)
print(f"correction fenêtre longue m_c080 : {100*(corr-1):+.2f} % ; écarts {100*e80:+.2f} / {100*e82:+.2f} % → H0 {h0:.4f}, "
      f"R0 {np.interp(h0, hh, rr):.3f} m ({100*(np.interp(h0, hh, rr)/R0r-1):+.1f} %), coût {np.interp(h0, hh, cc):.1f} ({100*(np.interp(h0, hh, cc)/Cr-1):+.1f} %)")
