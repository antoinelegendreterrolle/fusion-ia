"""A-11l — Copie de `../a11k_lissage/cas_k.py` (seul changement : `lissage` importé depuis `../a11k_lissage`, sorties dans ce dossier).

A-11k — Copie de `../a11j_decrochage/cas_j.py` (passerelle A-11 + dents de scie + rayonnement piloté,
densité prescrite au piquage `--alphan`, option `--depart`), avec deux ajouts :
- `--rho_a` : la forme de densité PROCESS est lissée sur [rho_a, rho_ped] par `lissage.profil_lisse` (cubique
  d'Hermite, pente finie de la forme αn = 1 en rho_ped, même moyenne volumique) ;
- capture des sorties brutes de QLKNN par mode (qi/qe/pfe ITG, TEM, ETG, unités gyro-Bohm du réseau, avant règle
  de rotation et filtre de modes) et de ses entrées, au dernier appel du modèle de transport (état final), par
  `jax.debug.callback` posé sur `QLKNNModelWrapper.predict` (le code de TORAX n'est pas modifié).
"""
import argparse, json, os, sys
import numpy as np

ICI = os.path.dirname(os.path.abspath(__file__))
for d in ('a11f_rayonnement_pilote', 'a11b_grand_tokamak_scie', 'a11_passerelle'):
    sys.path.insert(0, os.path.join(ICI, '..', d))
sys.path.insert(0, os.path.join(ICI, '..', 'a11g_cartographie_h'))
sys.path.insert(0, os.path.join(ICI, '..', 'a11h_coherence'))
sys.path.insert(0, ICI)
sys.path.insert(0, os.path.join(ICI, '..', 'a11k_lissage'))
GRILLE_T = np.concatenate([[0.0], (np.arange(25) + 0.5) / 25, [1.0]])
import passerelle as P  # noqa: E402
import cas_scie as S  # noqa: E402
from cas_rad import moy_fen  # noqa: E402
import math  # noqa: E402
import jax  # noqa: E402
import lissage as L  # noqa: E402
from torax._src.transport_model import qlknn_model_wrapper as QW  # noqa: E402

CAPTURE = {}
_predict = QW.QLKNNModelWrapper.predict


def _predict_capture(self, inputs):
    out = _predict(self, inputs)
    noms = list(self.inputs_and_ranges.keys())

    def ranger(x, o):
        CAPTURE['entrees'] = {n: np.asarray(x)[:, i].tolist() for i, n in enumerate(noms)}
        CAPTURE['sorties'] = {k: np.asarray(v).squeeze().tolist() for k, v in o.items()}
        CAPTURE['n_appels'] = CAPTURE.get('n_appels', 0) + 1
    jax.debug.callback(ranger, inputs, out)
    return out


QW.QLKNNModelWrapper.predict = _predict_capture

if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('--campagne', default='043_hfact_branche_basse')
    ap.add_argument('--depart', default=None, help='json dont profil_final sert de T initial')
    ap.add_argument('--suffixe', default='')
    ap.add_argument('--alphan', type=float, default=None, help='piquage de densité prescrit (sinon celui de la base)')
    ap.add_argument('--rho_a', type=float, default=None, help='début du raccord lissé (sinon forme PROCESS brute)')
    ap.add_argument('--nom', required=True)
    ap.add_argument('--t_final', type=float, default=100.0)
    ap.add_argument('--fraction', type=float, default=None, help='f_imp imposée (sinon calculée)')
    args = ap.parse_args()
    pt = P.lire_point(args.campagne, args.nom)
    base = P.lire_in_dat(os.path.join(P.PISTE, 'references', 'large_tokamak_rr10_IN.DAT'))
    if args.alphan is not None:
        base['alphan'] = args.alphan
    cfg, entrees = P.construire(pt, base, args.t_final, lissage_rho_a=None)  # forme brute (historique, avant A-11m)
    if args.rho_a is not None:
        a = pt['R0_m'] / pt['A']
        nGW = pt['Ip_MA'] / (math.pi * a**2) * 1e20
        fgw = base.get('f_nd_plasma_pedestal_greenwald', P.DEFAUTS_PROCESS['f_nd_plasma_pedestal_greenwald'])
        ped = (base['radius_plasma_pedestal_density_norm'], fgw * nGW, base['f_nd_plasma_separatrix_greenwald'] * nGW)
        rho = np.linspace(0, 1, 401)
        n_prof = L.profil_lisse(rho, pt['ne_m3'], base['alphan'], ped, args.rho_a)
        n_bord = cfg['profile_conditions']['n_e_right_bc']
        n_prof = np.maximum(n_prof, n_bord)
        cfg['profile_conditions']['n_e'] = {0.0: dict(zip(rho[::20].tolist(), n_prof[::20].tolist()))}
        entrees['lissage'] = {'rho_a': args.rho_a, 'n0_m3': float(n_prof[0]),
                              'R_sur_Ln_noeuds': L.rln_noeuds(n_prof[::20], R0=pt['R0_m'], a=a)[1].tolist()}
    if args.depart:
        pf = json.load(open(os.path.join(ICI, args.depart)))['torax']['profil_final']
        for v in ('T_e', 'T_i'):
            cfg['profile_conditions'][v] = {0.0: {float(r): float(x) for r, x in zip(GRILLE_T, pf[v])}}
        entrees['depart'] = args.depart
    cfg['mhd'] = {'sawtooth': {'trigger_model': {'model_name': 'simple'},
                               'redistribution_model': {'model_name': 'simple'}}}
    chauff = pt['Palpha_MW'] + pt['Pinj_MW'] + pt['Pohm_MW']
    frac_process = pt['Prad_MW'] / chauff
    f = args.fraction if args.fraction is not None else max(frac_process - 0.203, 0.0)
    cfg['sources']['impurity_radiation'] = {'model_name': 'P_in_scaled_flat_profile', 'fraction_P_heating': f}
    entrees.update(variante='scie', rayonnement={'model_name': 'P_in_scaled_flat_profile', 'fraction_P_heating': f})
    dt, duree, erreur = P.lancer(cfg, diffusion_physique=False)  # comportement avant A-11q
    res = P.bilan(dt, pt)
    s = dt['scalars'].dataset
    t = np.asarray(s['time'])
    res['fenetre_2e_moitie'] = S.stats_fenetre(s, t, 0.5 * t[-1])
    res['fenetre_10pc_finaux'] = S.stats_fenetre(s, t, 0.9 * t[-1])
    w10 = res['fenetre_10pc_finaux']['W_J']
    res['amplitude_W_10pc_finaux'] = (w10['max'] - w10['min']) / w10['moy']
    d = 0.5 * t[-1]
    b = {k: moy_fen(s, t, n, d) for k, n in [('Palpha_MW', 'P_alpha_total'), ('Paux_MW', 'P_aux_total'),
                                             ('Pohm_MW', 'P_ohmic_e'), ('Prad_imp_MW', 'P_impurity_radiation_e'),
                                             ('Pbrems_MW', 'P_bremsstrahlung_e'),
                                             ('Pcyclo_MW', 'P_cyclotron_radiation_e')]}
    b['Pin_MW'] = b['Palpha_MW'] + b['Paux_MW'] + b['Pohm_MW']
    b['Prad_tot_MW'] = b['Prad_imp_MW'] + b['Pbrems_MW'] + b['Pcyclo_MW']
    b['frac_rad_tot'] = b['Prad_tot_MW'] / b['Pin_MW']
    res['bilan_rad_2e_moitie'] = b
    if 'sawtooth_crash' in s:
        res['n_dents_de_scie'] = int(np.asarray(s['sawtooth_crash']).astype(bool).sum())
    res['profil_final'] = {v: np.asarray(dt['profiles'].dataset[v].isel(time=-1)).tolist() for v in ('T_e', 'T_i', 'q')}
    pr = dt['profiles'].dataset
    res['transport_final'] = {}
    for v in pr.data_vars:
        if any(c in v for c in ('chi_', 'D_turb', 'V_turb', 'n_e', 'n_i', 'lref_over', 'p_alpha', 'P_alpha', 'fusion')):
            x = pr[v]
            if 'time' in x.dims:
                x = x.isel(time=-1)
            if x.ndim == 1:
                res['transport_final'][v] = {'dims': list(x.dims), 'val': np.asarray(x).tolist()}
    res['qlknn_final'] = CAPTURE
    res['coords'] = {c: np.asarray(pr[c]).tolist() for c in pr.coords if c != 'time' and pr[c].ndim == 1}
    lis = f'_ra{args.rho_a:.2f}' if args.rho_a is not None else ''
    nom = f'{args.nom}_an{base["alphan"]:.2f}{lis}{args.suffixe}_scie_cf{f:.3f}_t{int(args.t_final)}.json'
    out = {'source': {'campagne': args.campagne, 'nom': args.nom, 'base': 'large_tokamak_rr10_IN.DAT', 'alphan_prescrit': base['alphan'], 'rho_a': args.rho_a},
           'process': {'H': pt['H'], 'Pfus_MW': pt['Pfus_MW'], 'chauffage_MW': chauff, 'frac_rad_tot': frac_process,
                       'Te_vol_keV': pt['Te_keV'], 'R0_m': pt['R0_m']},
           'entrees_torax': entrees, 'torax': res, 'erreur_torax': erreur, 'duree_calcul_s': duree, 'config': cfg}
    json.dump(out, open(os.path.join(ICI, nom), 'w'), indent=1, ensure_ascii=False)
    cles = ['Pfus_MW_moy2', 'Pfus_MW_min2', 'Pfus_MW_max2', 'H98_moy2', 'Te_vol_keV_moy2', 'q_min_moy2',
            'variation_W_dernier_10pc', 'amplitude_W_10pc_finaux', 'Te0_keV', 'n_dents_de_scie', 't_final_s', 'V_m3']
    print(json.dumps({'process': out['process'], 'f_imp': f} | {c: res.get(c) for c in cles}
                     | {'bilan': b, 'erreur': erreur, 'duree': duree}, indent=1))
