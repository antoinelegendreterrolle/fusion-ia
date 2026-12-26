"""A-11m — compare les deux contrôles du lissage par défaut à leurs références (A-11h, A-11k)."""
import json, os
ICI = os.path.dirname(os.path.abspath(__file__))
PAIRES = [('m_c077_an1.00_defaut_scie_cf0.348_t100.json', '../a11h_coherence/m_c077_scie_cf0.348_t100.json', 'αn 1,0 (pas de lissage) contre A-11h'),
          ('m_c077_an0.50_defaut_scie_cf0.348_t100.json', '../a11k_lissage/m_c077_an0.50_ra0.75_scie_cf0.348_t100.json', 'αn 0,5 (lissé ρa 0,75 par défaut) contre A-11k')]
CLES = ['Pfus_MW_moy2', 'H98_moy2', 'Te_vol_keV_moy2', 'Te0_keV', 'q_min_moy2', 'amplitude_W_10pc_finaux']
for a, b, titre in PAIRES:
    A = json.load(open(os.path.join(ICI, a))); B = json.load(open(os.path.join(ICI, b)))
    print(f'## {titre}')
    print('n_e prescrit identique :', A['config']['profile_conditions']['n_e'] == B['config']['profile_conditions']['n_e'],
          '| densite_lissee_rho_a :', A['entrees_torax'].get('densite_lissee_rho_a'))
    for k in CLES:
        x, y = A['torax'].get(k), B['torax'].get(k)
        rel = (x - y) / y if isinstance(x, float) and y else None
        print(f'  {k:26s} {x!r:>24} {y!r:>24}  identique={x == y}  écart rel={rel}')
    pa, pb = A['torax']['profil_final'], B['torax']['profil_final']
    print('  profils finaux T_e, T_i, q identiques :', all(pa[v] == pb[v] for v in ('T_e', 'T_i', 'q')))
