"""A-11h — tableau.md à partir des sorties de cas_h.py (points de la campagne 042) et de A-11g pour comparaison."""
import glob, json, os
ICI = os.path.dirname(os.path.abspath(__file__))
v = lambda x, n=1: f'{x:.{n}f}'.replace('.', ',')
pts = {json.loads(l)['nom']: json.loads(l) for l in open(os.path.join(ICI, '..', '..', 'campagnes', '042_hfact_coherence_torax', 'resultats.jsonl'))}
L = ['# A-11h — passerelle TORAX sur les deux branches de la campagne 042 (f_imp recalé)', '',
     'Moyennes sur 50-100 s simulées. f_imp = fraction rayonnée PROCESS − 0,203. R0, coût, Pinj, Pfus PROCESS : `../../campagnes/042_hfact_coherence_torax/resultats.csv`.', '',
     '| Point | Branche | H | R0 (m) | Coût (m$/kWh 1990) | Pinj (MW) | Pfus PROCESS (MW) | Pfus TORAX (MW) | écart | H98 TORAX | fraction rayonnée P / T | ΔW/W 10 % finaux | Fichier |',
     '|---|---|---|---|---|---|---|---|---|---|---|---|---|']
for f in sorted(glob.glob(os.path.join(ICI, '*_scie_*.json')), key=lambda f: (json.load(open(f))['process']['H'])):
    d = json.load(open(f)); t = d['torax']; nom = d['source']['nom']; p = pts[nom]
    br = 'Pinj 200 MW' if p['Pinj_MW'] > 150 else 'Pinj 75 MW'
    L.append(f"| `{nom}` | {br} | {v(p['H'],2)} | {v(p['R0_m'],4)} | {v(p['coe_mUSD_kWh_1990'],2)} | {v(p['Pinj_MW'])} | {v(p['Pfus_MW'])} | "
             f"{v(t['Pfus_MW_moy2'])} | {v(100*(t['Pfus_MW_moy2']/p['Pfus_MW']-1))} % | {v(t['H98_moy2'],3)} | "
             f"{v(d['process']['frac_rad_tot'],3)} / {v(t['bilan_rad_2e_moitie']['frac_rad_tot'],3)} | {t['variation_W_dernier_10pc']:.1e} | `{os.path.basename(f)}` |")
open(os.path.join(ICI, 'tableau.md'), 'w').write('\n'.join(L) + '\n')
print('\n'.join(L))
