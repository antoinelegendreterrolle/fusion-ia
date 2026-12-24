"""A-11k — Tableau : fusion des cas lissés contre A-11i/A-11j, et sorties QLKNN par mode à l'état final
(faces ρ 0,72-0,92 ; flux en unités gyro-Bohm du réseau, avant règle de rotation et filtre). Sortie : tableau.md."""
import json, os
ICI = os.path.dirname(os.path.abspath(__file__))
T = os.path.join(ICI, '..')
CAS = [('A-11i αn 1,0 brut', 'a11i_piquage/m_c077_an1.00_scie_cf0.348_t100.json'),
       ('A-11j αn 0,75 brut', 'a11j_decrochage/m_c077_an0.75_scie_cf0.348_t100.json'),
       ('A-11i αn 0,5 brut', 'a11i_piquage/m_c077_an0.50_scie_cf0.348_t100.json'),
       ('A-11k αn 0,75 lissé ρa 0,75', 'a11k_lissage/m_c077_an0.75_ra0.75_scie_cf0.348_t100.json'),
       ('A-11k αn 0,5 lissé ρa 0,75', 'a11k_lissage/m_c077_an0.50_ra0.75_scie_cf0.348_t100.json'),
       ('A-11k αn 0,5 lissé ρa 0,85', 'a11k_lissage/m_c077_an0.50_ra0.85_scie_cf0.348_t100.json')]
D = {n: json.load(open(os.path.join(T, f))) for n, f in CAS}
ref = D['A-11i αn 1,0 brut']['torax']['Pfus_MW_moy2']
L = ['# A-11k — tableau (généré par `tableau.py`)', '',
     'Fusion : moyenne sur la 2e moitié des 100 s simulées. Rapport à αn 1,0 brut (1700,9 MW, A-11i). '
     'Effet de forme seul attendu à αn 0,5 : ×0,952 (A-11i). R/L_n : entre les nœuds ρ 0,90 et 0,95 du profil prescrit.', '',
     '| cas | Pfus (MW) | /αn 1,0 | H98 | ⟨Te⟩ (keV) | Te0 (keV) | ΔW/W 10 % finaux | R/L_n 0,90-0,95 | χ_i ρ 0,80 | χ_i ρ 0,92 |',
     '|---|---|---|---|---|---|---|---|---|---|']
def chi(t, r):
    if 'transport_final' not in t:
        return float('nan')
    tf, c = t['transport_final'], t['coords']
    for k in ('chi_turb_i',):
        if k in tf:
            v = tf[k]; g = c[v['dims'][0]]
            i = min(range(len(g)), key=lambda j: abs(g[j] - r))
            return v['val'][i]
    return float('nan')
RLN = {'A-11i αn 1,0 brut': 5.75, 'A-11j αn 0,75 brut': 6.66, 'A-11i αn 0,5 brut': 8.05}  # A-11j, tableau.md
for n, d in D.items():
    t = d['torax']
    rln = d['entrees_torax'].get('lissage', {}).get('R_sur_Ln_noeuds')
    rln = rln[18] if rln else RLN[n]
    L.append(f"| {n} | {t['Pfus_MW_moy2']:.1f} | {t['Pfus_MW_moy2']/ref:.3f} | {t['H98_moy2']:.3f} | {t['Te_vol_keV_moy2']:.2f} | "
             f"{t['Te0_keV']:.2f} | {t['variation_W_dernier_10pc']:.1e} | {rln:.2f} | {chi(t,0.80):.2f} | {chi(t,0.92):.2f} |")
L += ['', '## Sorties QLKNN par mode à l\'état final (cas A-11k)', '',
      'qi/qe : flux de chaleur ions/électrons ; pfe : flux de particules électrons ; unités gyro-Bohm du réseau. '
      'Entrées : Ati = R/L_Ti, Ate = R/L_Te, Ane = R/L_ne (gradients normalisés du réseau).', '']
for n in ('A-11k αn 0,75 lissé ρa 0,75', 'A-11k αn 0,5 lissé ρa 0,75', 'A-11k αn 0,5 lissé ρa 0,85'):
    q = D[n]['torax']['qlknn_final']; rf = D[n]['torax']['coords']['rho_face_norm']
    e, s = q['entrees'], q['sorties']
    L += [f'### {n}', '', '| ρ face | Ati | Ate | Ane | qi_itg | qi_tem | qe_itg | qe_tem | qe_etg | pfe_itg | pfe_tem |',
          '|---|---|---|---|---|---|---|---|---|---|---|']
    for i, r in enumerate(rf):
        if 0.70 < r < 0.93:
            L.append(f"| {r:.2f} | {e['Ati'][i]:.2f} | {e['Ate'][i]:.2f} | {e['Ane'][i]:.2f} | " +
                     ' | '.join(f"{s[k][i]:.3g}" for k in ('qi_itg', 'qi_tem', 'qe_itg', 'qe_tem', 'qe_etg', 'pfe_itg', 'pfe_tem')) + ' |')
    L.append('')
open(os.path.join(ICI, 'tableau.md'), 'w').write('\n'.join(L) + '\n')
print('\n'.join(L))
