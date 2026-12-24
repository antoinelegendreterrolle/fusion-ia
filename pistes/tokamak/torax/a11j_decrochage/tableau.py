"""A-11j — Tableau des calculs TORAX de `m_c077` à αn 0,5-1,5 (A-11i et A-11j) → `tableau.md`.

Lit `*.json` de ce dossier (sortie de `cas_j.py`, avec profils de transport) et `../a11i_piquage/m_c077_an*.json`.
Pour chaque cas : Pfus, H98, Ti au centre et à ρ 0,80, χ_i turbulent (QLKNN) aux faces ρ 0,80 et 0,92,
R/L_n du profil prescrit entre les nœuds ρ 0,90 et 0,95 (grille de 21 nœuds envoyée à TORAX) et
pente analytique du profil PROCESS juste sous ρ_ped (n ∝ n_ped + (n0 − n_ped)(1 − (ρ/ρ_ped)²)^αn : infinie si αn < 1).
"""
import glob, json, os
import numpy as np
ICI = os.path.dirname(os.path.abspath(__file__))
fich = sorted(glob.glob(os.path.join(ICI, 'm_c077_*.json'))) + sorted(glob.glob(os.path.join(ICI, '..', 'a11i_piquage', 'm_c077_an*.json')))
L = ['# A-11j — décrochage de TORAX + QLKNN à densité plate sur `m_c077` (provisoire)', '',
     'Sortie de `tableau.py`. Moyennes sur 50-100 s simulées ; profils à 100 s. « départ » : profils T initiaux (PROCESS, ou état final',
     "d'un autre calcul). R/L_n prescrit = −(R0/a)·Δn/Δρ/n entre les nœuds ρ 0,90 et 0,95 du profil envoyé à TORAX.", '',
     '| αn | départ | Pfus (MW) | H98 | Ti0 (keV) | Ti ρ 0,80 (keV) | χ_i ρ 0,80 | χ_i ρ 0,92 | χ_e ρ 0,92 | R/L_n ρ 0,90-0,95 | q_min | ΔW/W 10 % finaux | Fichier |',
     '|---|---|---|---|---|---|---|---|---|---|---|---|---|']
rows = []
for f in fich:
    d = json.load(open(f)); t = d['torax']; g = d['config']['geometry']
    an = d['source']['alphan_prescrit']
    dep = d['entrees_torax'].get('depart', 'PROCESS')
    dep = 'PROCESS' if dep == 'PROCESS' else 'αn ' + ('0,5' if 'an0.50' in dep else '1,0') + ' final'
    nd = d['config']['profile_conditions']['n_e']['0.0']
    r = np.array([float(k) for k in nd]); n = np.array(list(nd.values()))
    i90, i95 = np.argmin(abs(r - 0.90)), np.argmin(abs(r - 0.95))
    rln = -(g['R_major'] / g['a_minor']) * (n[i95] - n[i90]) / (r[i95] - r[i90]) / (0.5 * (n[i95] + n[i90]))
    rg = np.concatenate([[0.0], (np.arange(25) + 0.5) / 25, [1.0]])
    ti = np.array(t['profil_final']['T_i'])
    tf = t.get('transport_final')
    if tf:
        rf = np.array(t['coords']['rho_face_norm'])
        chi = lambda v, x: f"{np.interp(x, rf, tf[v]['val']):.2f}"
        c80, c92, ce92 = chi('chi_turb_i', 0.80), chi('chi_turb_i', 0.92), chi('chi_turb_e', 0.92)
    else:
        c80 = c92 = ce92 = 'n.e.'
    rows.append((an, dep != 'PROCESS', f"| {an:.2f} | {dep} | {t['Pfus_MW_moy2']:.1f} | {t['H98_moy2']:.3f} | {ti[0]:.2f} | {np.interp(0.80, rg, ti):.2f} | "
                f"{c80} | {c92} | {ce92} | {rln:.2f} | {t['q_min_moy2']:.3f} | {t['amplitude_W_10pc_finaux']:.1e} | `{os.path.relpath(f, ICI)}` |"))
seen = set()
for an, dep, l in sorted(rows):
    L.append(l)
L += ['', 'n.e. : non enregistré (calculs de A-11i, sans les profils de transport). Pente analytique du profil PROCESS en ρ → ρ_ped⁻ :',
      'αn (n0 − n_ped)·(1 − (ρ/ρ_ped)²)^(αn − 1)·2ρ/ρ_ped², finie pour αn ≥ 1 (nulle si αn > 1), infinie pour αn < 1.']
open(os.path.join(ICI, 'tableau.md'), 'w').write('\n'.join(L) + '\n')
print('\n'.join(L))
