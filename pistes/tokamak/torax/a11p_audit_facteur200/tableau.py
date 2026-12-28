"""A-11p — tableau des calculs (lit les JSON de ce dossier). Usage : python -I tableau.py > tableau.txt"""
import glob, json, os
import numpy as np

ICI = os.path.dirname(os.path.abspath(__file__))
J = lambda n: json.load(open(os.path.join(ICI, n)))  # noqa: E731
print('1) Facteur de diffusion du courant 200 (passerelle) contre 200 puis 1 après t = 50 s')
print('cas | réglage | fenêtre | Pfus moy [min-max] MW | H98 | Te0 keV | q0 | crashs / période s | ampl. W | témoin commité Pfus | écart au témoin')
for cas in ('gt_sansxe', 'gt_xe075', 'm_c077', 'm_c080', 'm_c082', 'm_c085'):
    for et in ('f200', 'bascule50', 'bascule50_t200'):
        f = os.path.join(ICI, f'p_{cas}_{et}.json')
        if not os.path.exists(f):
            continue
        d = json.load(open(f))
        tm = d['temoin'].get('Pfus_MW_moy2')
        ec = f"{100 * (d['Pfus_MW']['moy'] / tm - 1):+.2f} %" if tm else '—'
        per = f"{d['periode_mediane_s']:.3f}" if d['periode_mediane_s'] else '—'
        print(f"{cas} | {et} | {d['fenetre_debut_s']:.0f}-{d['t_final_atteint_s']:.0f} s | {d['Pfus_MW']['moy']:.1f} "
              f"[{d['Pfus_MW']['min']:.1f}-{d['Pfus_MW']['max']:.1f}] | {d['H98']['moy']:.4f} | {d['Te0_keV']['moy']:.2f} | "
              f"{d['q0']['moy']:.3f} | {d['n_crash_fenetre']} / {per} | {d['amplitude_W_fenetre']:.4f} | "
              f"{tm if tm is None else round(tm, 2)} | {ec}")
print()
print('2) Point de cohérence 0D/1,5D de la machine de 400 MWe (branche Pinj 75 MW, campagnes 042/043), facteur 200 → 1')
print('point | H PROCESS | R0 m | Pfus PROCESS MW | Pfus TORAX (facteur 1) MW | écart | Pfus TORAX facteur 200 (A-11h) | écart A-11h')
rows = []
for cas in ('m_c077', 'm_c080', 'm_c082', 'm_c085'):
    d = J(f'p_{cas}_bascule50.json')
    pr = d['process']
    tm = d['temoin'].get('Pfus_MW_moy2')
    e = d['Pfus_MW']['moy'] / pr['Pfus_MW'] - 1
    rows.append((pr['H'], pr['R0_m'], e))
    print(f"{cas} | {pr['H']:.4f} | {pr['R0_m']:.4f} | {pr['Pfus_MW']:.2f} | {d['Pfus_MW']['moy']:.2f} | {100 * e:+.2f} % | "
          f"{tm if tm is None else round(tm, 2)} | {'—' if tm is None else f'{100 * (tm / pr[chr(80) + "fus_MW"] - 1):+.2f} %'}")
H = np.array([r[0] for r in rows]); R = np.array([r[1] for r in rows]); E = np.array([r[2] for r in rows])
k = int(np.where((E[:-1] > 0) & (E[1:] <= 0))[0][0])
Hc = H[k] + (H[k + 1] - H[k]) * E[k] / (E[k] - E[k + 1])
Rc = R[k] + (R[k + 1] - R[k]) * (Hc - H[k]) / (H[k + 1] - H[k])
print(f'écart nul interpolé (linéaire entre {H[k]:.4f} et {H[k+1]:.4f}) : H = {Hc:.4f}, R0 = {Rc:.4f} m')
d1, d2 = J('p_m_c077_bascule50.json'), J('p_m_c077_bascule50_t200.json')
corr = d2['Pfus_MW']['moy'] / d1['Pfus_MW']['moy'] - 1
E2 = (1 + E) * (1 + corr) - 1
k2 = int(np.where((E2[:-1] > 0) & (E2[1:] <= 0))[0][0])
Hc2 = H[k2] + (H[k2 + 1] - H[k2]) * E2[k2] / (E2[k2] - E2[k2 + 1])
print(f'avec la correction de fenêtre longue de m_c077 ({100 * corr:+.2f} %, 150-200 s contre 75-100 s) : H = {Hc2:.4f}')
print()
print('3) SPARC à T_ped/2 (configuration n5 de A-11n : facteur 1 après 4 s, s_critical 0,05, fenêtre 8-14 s)')
ref = json.load(open(os.path.join(ICI, '..', 'a11n_scie', 'serie_n5_ttop12_f1_s005.json')))
ref4 = json.load(open(os.path.join(ICI, '..', 'a11n_scie', 'serie_n4_eped_f1_s005.json')))
print('calcul | changement | période s | Q moy [min-max] | Te0 moy [min-max] keV | rayon d\'inversion | ρ(q=1) max')
for nom, lab, d in [('n5_ttop12_f1_s005 (A-11n)', 'aucun', ref), ('n4_eped_f1_s005 (A-11n)', 'aucun (EPED)', ref4)] + [
        (n, l, J(f'serie_{n}.json')) for n, l in [('p_ttop12_chi01', 'patch central χ 1 → 0,1 m²/s'),
                                                   ('p_ttop12_flat1001', 'flattening_factor 1,01 → 1,001'),
                                                   ('p_eped_chi01', 'EPED, patch central χ 0,1 m²/s')]]:
    print(f"{nom} | {lab} | {d['periode_mediane_s']:.3f} | {d['Q_moy']:.4f} [{d['Q_min_max'][0]:.3f}-{d['Q_min_max'][1]:.3f}] | "
          f"{d['Te0_keV_moy']:.2f} [{d['Te0_keV_min_max'][0]:.2f}-{d['Te0_keV_min_max'][1]:.2f}] | "
          f"{d['rayon_inversion_median']:.3f} | {d['rho_q1_min_max'][1]:.3f}")
q12, qe = J('serie_p_ttop12_chi01.json')['Q_moy'], J('serie_p_eped_chi01.json')['Q_moy']
print(f'rapport Q(1/2)/Q(EPED) avec patch χ 0,1 : {q12 / qe:.4f} (A-11n : {ref["Q_moy"] / ref4["Q_moy"]:.4f} ; publié 0,339)')
