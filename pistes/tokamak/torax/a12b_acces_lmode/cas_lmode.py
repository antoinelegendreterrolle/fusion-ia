"""A-12b — Accès à la H-mode de SPARC depuis la L-mode (passerelle TORAX, provisoire).

Question : à ⟨n⟩_vol ≈ 1,9-2,2e20 (n_th,min de Hughes 2025 ≈ 1,9e20), P_ICRF 15-25 MW suffisent-ils
à franchir le seuil L–H avant que l'alpha ne prenne le relais ?
Cas : `a11c_sparc_rf2020/cas_rf2020.construire('scie')` (entrées de Rodriguez-Fernandez 2020, dents de scie),
modifié pour une L-mode :
  - piédestal supprimé (TORAX 2.0.0 : structure `no_pedestal`, formation prescrite inactive) ;
  - transport : QLKNN de rho 0,15 à `rho_qlknn_max` ; au-delà, χ prescrit (`chi_bord`, choix de cette unité,
    pas une valeur publiée : variante `--rho_qlknn_max 1.0` sans patch de bord) ;
  - densité : profil de la fig. 3(b) de l'article multiplié pour atteindre ⟨n⟩_vol visée
    (piquage TORAX ν_ne = 1,33, A-12c : ⟨n⟩_vol nominale 3,188e20), condition au bord multipliée pareil ;
  - P_ICRF au choix (dépôt et partage ions/électrons de A-11c).
Critère (Hughes 2025, relu en A-12c) : P_net = P_ICRF + P_ohm + P_alpha − P_rad face à
Martin 2008 × 2/2,5 (DT) évalué à ⟨n⟩_vol, S = g0 TORAX à la séparatrice ; et face à P_min EPFL (A-12).
Usage : python -I cas_lmode.py --n_vol 2.0 --p_icrf 25 [--rho_qlknn_max 0.9 --chi_bord 1.0] [--t_final 6]
"""
import argparse, json, os, sys
import numpy as np

ICI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(ICI, '..', 'a11c_sparc_rf2020'))
sys.path.insert(0, os.path.join(ICI, '..', 'a12_marge_lh'))
import cas_rf2020 as C  # noqa: E402
import cas_marge as M  # noqa: E402
import seuils_epfl as E  # noqa: E402

P = C.P
N_VOL_NOMINAL = 3.188e20  # A-12c, relecture.json (n0 / 1,33)


def martin_dt(n20, S, B0=12.2):
    return 0.0488 * n20 ** 0.717 * B0 ** 0.803 * S ** 0.941 * (2 / 2.5)


def construire_lmode(n_vol, p_icrf, rho_qlknn_max, chi_bord, t_final):
    pt, cfg, entrees = C.construire('scie', t_final)
    f = n_vol * 1e20 / N_VOL_NOMINAL
    pc = cfg['profile_conditions']
    pc['n_e'] = {0.0: {k: v * f for k, v in pc['n_e'][0.0].items()}}
    pc['n_e_right_bc'] = pc['n_e_right_bc'] * f
    cfg['pedestal'] = {'structure_model': {'model_name': 'no_pedestal'},
                       'formation_model': {'model_name': 'prescribed', 'pedestal_active': False}}
    tr = cfg['transport']['core_transport_models']
    tr['qlknn']['rho_max'] = rho_qlknn_max
    if rho_qlknn_max < 1.0:
        tr['outer_patch'] = {'model_name': 'prescribed', 'chi_i': chi_bord, 'chi_e': chi_bord,
                             'D_e': 0.25, 'V_e': 0.0, 'rho_min': rho_qlknn_max}
    cfg['sources']['generic_heat']['P_total'] = p_icrf * 1e6
    entrees.update({'mode': 'L', 'facteur_densite': f, 'n_vol_vise_m3': n_vol * 1e20, 'P_ICRF_MW': p_icrf,
                    'rho_qlknn_max': rho_qlknn_max, 'chi_bord_m2s': chi_bord if rho_qlknn_max < 1.0 else None})
    return pt, cfg, entrees


def calculer(n_vol, p_icrf, rho_qlknn_max, chi_bord, t_final):
    pt, cfg, entrees = construire_lmode(n_vol, p_icrf, rho_qlknn_max, chi_bord, t_final)
    dt, duree, erreur = P.lancer(cfg, diffusion_physique=False)  # comportement avant A-11q
    res = P.bilan(dt, pt)
    S, nomS = M.surface_sep(dt)
    Prad = res['Prad_imp_MW'] + res['Pbrems_MW'] + res['Pcyclo_MW']
    Ploss = p_icrf + res['Pohm_MW'] + res['Palpha_MW']
    Pnet = Ploss - Prad
    nv = res['ne_vol_m3'] / 1e20
    Pm = martin_dt(nv, S)
    s = E.MACHINES['SPARC']
    Pmin = E.p_min(s['Ip'], s['B'], s['a'], s['R']) / 1e6
    out = {'entrees': entrees, 'erreur_torax': erreur, 'duree_calcul_s': duree,
           'Pfus_MW': res['Pfus_MW'], 'Palpha_MW': res['Palpha_MW'], 'Pohm_MW': res['Pohm_MW'],
           'Prad_total_MW': Prad, 'P_loss_MW': Ploss, 'P_net_MW': Pnet,
           'ne_vol_m3': res['ne_vol_m3'], 'ne_ligne_m3': res['ne_ligne_m3'], 'S_sep_m2': S, 'S_source': nomS,
           'Te_vol_keV': res['Te_vol_keV'], 'Ti_vol_keV': res['Ti_vol_keV'], 'Te0_keV': res['Te0_keV'],
           'H98': res['H98'], 'tauE_s': res['tauE_s'], 'W_J': res['W_J'], 'q95': res['q95'],
           'variation_W_dernier_10pc': res['variation_W_dernier_10pc'], 't_final_s': res['t_final_s'],
           'P_LH_Martin_DT_nvol_MW': Pm, 'P_net_sur_Martin_DT': Pnet / Pm,
           'P_net_sur_Martin_DT_paroi_metal': Pnet / (0.84 * Pm),
           'P_min_EPFL_MW': Pmin, 'P_net_sur_P_min_EPFL': Pnet / Pmin}
    return out


if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('--n_vol', type=float, default=2.0, help='densité volumique visée, 1e20 m-3')
    ap.add_argument('--p_icrf', type=float, default=25.0)
    ap.add_argument('--rho_qlknn_max', type=float, default=0.9)
    ap.add_argument('--chi_bord', type=float, default=1.0)
    ap.add_argument('--t_final', type=float, default=6.0)
    a = ap.parse_args()
    out = calculer(a.n_vol, a.p_icrf, a.rho_qlknn_max, a.chi_bord, a.t_final)
    nom = f'l_n{a.n_vol:g}_p{a.p_icrf:g}_q{a.rho_qlknn_max:g}' + (f'_chi{a.chi_bord:g}' if a.rho_qlknn_max < 1 else '')
    json.dump(out, open(os.path.join(ICI, nom + '.json'), 'w'), indent=1, ensure_ascii=False)
    print(nom, json.dumps({k: v for k, v in out.items() if k != 'entrees'}, indent=1))
