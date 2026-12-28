"""A-11p — Audit du facteur 200 de diffusion du courant dans les résultats à dents de scie de la passerelle.

La passerelle (`../a11_passerelle/passerelle.py`) fixe `current_diffusion_time_reduction_factor` = 200.
A-11n a montré que, sur SPARC, ce facteur fait partir le déclencheur de dents de scie à chaque pas.
Ce script reprend SANS CHANGEMENT les configurations de :
  gt_sansxe : A-11b `scie_sansxe` (grand tokamak 035 `ref`, sans xénon) — `../a11b_grand_tokamak_scie/cas_scie.py` ;
  gt_xe075  : A-11b `scie_xe075` (même point, 0,75 × le xénon de PROCESS) ;
  m_c0NN    : A-11h / A-11m `m_c073` … `m_c080` (campagne 043, αn 1,0, rayonnement piloté f = frac_PROCESS − 0,203),
              point qui fixe le H de cohérence ≈ 0,769 — `../a11m_lissage_defaut/cas_m.py` ;
et rend seulement le facteur dépendant du temps : 200 jusqu'à `--t_bascule`, puis `--facteur_apres` (1).
Sans `--t_bascule` : contrôle (doit redonner le JSON commité de A-11b / A-11m).

Sorties : `p_<cas>_<etiquette>.json` (statistiques sur la fenêtre [--fenetre, t_final], crashs comptés par les
pas de durée < 1e-4 s, comme dans `../a11n_scie/cas_n.py`).
Usage : python -I cas_p.py --cas gt_sansxe|gt_xe075|m_c077 [--t_bascule 50] [--t_final 100] [--fenetre 75]
"""
import argparse, json, os, sys
import numpy as np

ICI = os.path.dirname(os.path.abspath(__file__))
for d in ('a11_passerelle', 'a11b_grand_tokamak_scie'):
    sys.path.insert(0, os.path.join(ICI, '..', d))
import passerelle as P  # noqa: E402
import cas_scie as S  # noqa: E402

ap = argparse.ArgumentParser()
ap.add_argument('--cas', required=True, choices=['gt_sansxe', 'gt_xe075', 'm_c073', 'm_c075', 'm_c077', 'm_c078', 'm_c080', 'm_c082', 'm_c085'])
ap.add_argument('--t_final', type=float, default=100.0)
ap.add_argument('--t_bascule', type=float, default=None)
ap.add_argument('--facteur_apres', type=float, default=1.0)
ap.add_argument('--fenetre', type=float, default=None, help='début de la fenêtre (défaut : moitié)')
ap.add_argument('--max_steps', type=int, default=20000)
ap.add_argument('--etiquette', default=None)
args = ap.parse_args()

if args.cas.startswith('gt_'):
    pt, cfg, entrees = S.construire('scie', args.t_final)
    sp = cfg['plasma_composition']['impurity']['species']
    if args.cas == 'gt_sansxe':
        sp.pop('Xe', None)
    else:
        sp['Xe'] *= 0.75
    temoin = os.path.join(ICI, '..', 'a11b_grand_tokamak_scie',
                          'grand_tokamak_scie_sansxe_t100.json' if args.cas == 'gt_sansxe' else 'grand_tokamak_scie_xe075_t100.json')
else:
    camp = '042_hfact_coherence_torax' if args.cas in ('m_c073', 'm_c075') else '043_hfact_branche_basse'
    pt = P.lire_point(camp, args.cas)
    base = P.lire_in_dat(os.path.join(P.PISTE, 'references', 'large_tokamak_rr10_IN.DAT'))
    base['alphan'] = 1.0
    cfg, entrees = P.construire(pt, base, args.t_final)
    cfg['mhd'] = {'sawtooth': {'trigger_model': {'model_name': 'simple'},
                               'redistribution_model': {'model_name': 'simple'}}}
    chauff = pt['Palpha_MW'] + pt['Pinj_MW'] + pt['Pohm_MW']
    f = max(pt['Prad_MW'] / chauff - 0.203, 0.0)
    cfg['sources']['impurity_radiation'] = {'model_name': 'P_in_scaled_flat_profile', 'fraction_P_heating': f}
    temoin = os.path.join(ICI, '..', 'a11h_coherence', f'{args.cas}_scie_cf{f:.3f}_t100.json')
    res_process = {'campagne': camp, 'H': pt['H'], 'Pfus_MW': pt['Pfus_MW'], 'R0_m': pt['R0_m'], 'f_imp': f}
cfg['time_step_calculator']['max_steps'] = args.max_steps
if args.t_bascule is not None:
    f0 = cfg['numerics']['current_diffusion_time_reduction_factor']
    cfg['numerics']['current_diffusion_time_reduction_factor'] = {
        0.0: f0, args.t_bascule: f0, args.t_bascule + 1e-3: args.facteur_apres, 1e4: args.facteur_apres}

dt_, duree, erreur = P.lancer(cfg, diffusion_physique=False)  # comportement avant A-11q
s = dt_['scalars'].dataset
p = dt_['profiles'].dataset
t = np.asarray(s['time'])
crash = np.r_[False, np.diff(t) < 1e-4]
t0 = args.fenetre if args.fenetre is not None else 0.5 * t[-1]
i = int(np.searchsorted(t, t0))
poids = np.diff(t[i - 1:]) if i > 0 else np.diff(np.r_[t[0], t])


def st(x):
    x = np.asarray(x)[i:]
    return {'moy': float(np.sum(x * poids) / np.sum(poids)), 'min': float(x.min()), 'max': float(x.max())}


Te = np.asarray(p['T_e'])
q = np.asarray(p['q'])
ic = np.where(crash)[0]
icf = ic[t[ic] >= t0]
per = np.diff(t[icf])
W = np.asarray(s['W_thermal_total'])
res = {
    'process': globals().get('res_process'),
    'cas': args.cas, 'reglages': vars(args), 'erreur_torax': erreur, 'duree_calcul_s': duree,
    't_final_atteint_s': float(t[-1]), 'n_pas': int(len(t)), 'fenetre_debut_s': float(t0),
    'n_crash_fenetre': int(len(icf)), 'n_pas_fenetre': int(len(t) - i),
    'periode_mediane_s': float(np.median(per)) if len(per) else None,
    'periode_min_max_s': [float(per.min()), float(per.max())] if len(per) else None,
    'Pfus_MW': st(np.asarray(s['P_fusion']) / 1e6), 'H98': st(s['H98']), 'Te_vol_keV': st(s['T_e_volume_avg']),
    'Te0_keV': st(Te[:, 0]), 'q_min': st(s['q_min']), 'q0': st(q[:, 0]), 'Pohm_MW': st(np.asarray(s['P_ohmic_e']) / 1e6),
    'W_MJ': st(W / 1e6), 'f_bootstrap': st(s['f_bootstrap']) if 'f_bootstrap' in s else None,
    'amplitude_W_fenetre': float((W[i:].max() - W[i:].min()) / np.mean(W[i:])),
    'serie': {'t': t[::max(1, len(t) // 3000)].tolist(),
              'Pfus_MW': (np.asarray(s['P_fusion'])[::max(1, len(t) // 3000)] / 1e6).tolist(),
              'q0': q[::max(1, len(t) // 3000), 0].tolist(), 'Te0_keV': Te[::max(1, len(t) // 3000), 0].tolist()},
}
try:
    tm = json.load(open(temoin))
    tt = tm['torax'] if 'torax' in tm else tm
    if 'process' in tm:
        res.setdefault('process_temoin', tm['process'])
    res['temoin'] = {'fichier': os.path.relpath(temoin, ICI),
                     'Pfus_MW_moy2': tt.get('Pfus_MW_moy2'), 'H98_moy2': tt.get('H98_moy2'),
                     'q_min_moy2': tt.get('q_min_moy2'), 'Te0_keV': tt.get('Te0_keV')}
except Exception as e:  # noqa: BLE001
    res['temoin'] = {'erreur': repr(e)}
et = args.etiquette or ('f200' if args.t_bascule is None else f'bascule{args.t_bascule:g}')
json.dump(res, open(os.path.join(ICI, f'p_{args.cas}_{et}.json'), 'w'), indent=1, ensure_ascii=False)
print(json.dumps({k: v for k, v in res.items() if k != 'serie'}, indent=1, ensure_ascii=False))
