"""A-11b — Grand tokamak dans la passerelle A-11, avec le modèle de dents de scie de TORAX 2.0.0.

Même configuration que `../a11_passerelle/grand_tokamak_ref.json` (point `ref` de la campagne
035, base `large_tokamak_rr10_IN.DAT`, `construire()` inchangé), plus seulement :
  cfg['mhd'] = {'sawtooth': {'trigger_model': simple, 'redistribution_model': simple}}
(même bloc que la variante `scie` de A-11c, valeurs par défaut de TORAX 2.0.0).
Variantes (--variante) :
  sans : la passerelle A-11 telle quelle (contrôle : doit retrouver grand_tokamak_ref.json) ;
  scie : avec dents de scie.
Options de diagnostic : --facteur_T0 (profil initial de T réduit sous le piédestal),
--sans_xe, --facteur_xe (fraction de xénon).
Sorties : `grand_tokamak_<variante>_t<t_final>.json` ; statistiques sur la seconde moitié et sur
les 10 % finaux ; détection de la période d'oscillation de W (passages par la moyenne).
"""
import argparse, json, os, sys
import numpy as np

ICI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(ICI, '..', 'a11_passerelle'))
import passerelle as P  # noqa: E402


def construire(variante, t_final):
    pt = P.lire_point('035_base_rr10_grand_tokamak', 'ref')
    base = P.lire_in_dat(os.path.join(P.PISTE, 'references', 'large_tokamak_rr10_IN.DAT'))
    cfg, entrees = P.construire(pt, base, t_final)
    if variante == 'scie':
        cfg['mhd'] = {'sawtooth': {'trigger_model': {'model_name': 'simple'},
                                   'redistribution_model': {'model_name': 'simple'}}}
    entrees['variante'] = variante
    return pt, cfg, entrees


def stats_fenetre(s, t, debut):
    i = int(np.searchsorted(t, debut))
    poids = np.diff(t[i - 1:]) if i > 0 else np.diff(np.r_[t[0], t])
    out = {}
    for nom, cle, ech in [('P_fusion', 'Pfus_MW', 1e-6), ('W_thermal_total', 'W_J', 1), ('H98', 'H98', 1),
                          ('T_e_volume_avg', 'Te_vol_keV', 1), ('T_i_volume_avg', 'Ti_vol_keV', 1),
                          ('q_min', 'q_min', 1), ('P_ohmic_e', 'Pohm_MW', 1e-6), ('tau_E', 'tauE_s', 1),
                          ('f_bootstrap', 'f_bootstrap', 1), ('q95', 'q95', 1)]:
        if nom not in s:
            continue
        x = np.asarray(s[nom])[i:] * ech
        out[cle] = {'moy': float(np.sum(x * poids) / np.sum(poids)), 'min': float(x.min()), 'max': float(x.max())}
    return out


def periode(t, x, debut):
    """Période moyenne estimée par les passages montants par la moyenne (fenêtre t >= debut)."""
    i = int(np.searchsorted(t, debut))
    tt, xx = t[i:], x[i:] - np.mean(x[i:])
    up = [tt[k] for k in range(1, len(xx)) if xx[k - 1] < 0 <= xx[k]]
    return (float(np.mean(np.diff(up))) if len(up) > 2 else None), len(up)


if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('--variante', default='scie', choices=['sans', 'scie'])
    ap.add_argument('--t_final', type=float, default=100.0)
    ap.add_argument('--facteur_T0', type=float, default=1.0,
                    help='diagnostic : multiplie le profil initial de T (sous le haut du piédestal) par ce facteur')
    ap.add_argument('--sans_xe', action='store_true', help='diagnostic : retire le xénon (rayonnement de cœur)')
    ap.add_argument('--facteur_xe', type=float, default=1.0, help='diagnostic : multiplie n_Xe/n_e par ce facteur')
    ap.add_argument('--suffixe', default='')
    args = ap.parse_args()
    pt, cfg, entrees = construire(args.variante, args.t_final)
    if args.facteur_T0 != 1.0:
        rt = entrees['rho_top']
        for k in ('T_e', 'T_i'):
            prof = cfg['profile_conditions'][k][0.0]
            cfg['profile_conditions'][k][0.0] = {r: (v * args.facteur_T0 if r < rt else v) for r, v in prof.items()}
        entrees['facteur_T0'] = args.facteur_T0
    if args.facteur_xe != 1.0:
        sp = cfg['plasma_composition']['impurity']['species']
        sp['Xe'] *= args.facteur_xe
        entrees['facteur_xe'] = args.facteur_xe
    if args.sans_xe:
        cfg['plasma_composition']['impurity']['species'].pop('Xe', None)
        entrees['sans_xe'] = True
    dt, duree, erreur = P.lancer(cfg, diffusion_physique=False)  # comportement avant A-11q
    res = P.bilan(dt, pt)
    s = dt['scalars'].dataset
    t = np.asarray(s['time'])
    res['fenetre_2e_moitie'] = stats_fenetre(s, t, 0.5 * t[-1])
    res['fenetre_10pc_finaux'] = stats_fenetre(s, t, 0.9 * t[-1])
    p = dt['profiles'].dataset
    W = np.asarray(s['W_thermal_total'])
    w10 = res['fenetre_10pc_finaux']['W_J']
    res['amplitude_W_10pc_finaux'] = (w10['max'] - w10['min']) / w10['moy']
    res['periode_W_s'], res['n_passages_W'] = periode(t, W, 0.5 * t[-1])
    res['periode_Pfus_s'], _ = periode(t, np.asarray(s['P_fusion']), 0.5 * t[-1])
    if 'sawtooth_crash' in s:
        c = np.asarray(s['sawtooth_crash']).astype(bool)
        tc = t[c]
        res['n_dents_de_scie'] = int(c.sum())
        res['periode_dents_s'] = float(np.mean(np.diff(tc[tc >= 0.5 * t[-1]]))) if (tc >= 0.5 * t[-1]).sum() > 2 else None
    # Trace fine pour les figures : un point sur ~200.
    k = max(1, len(t) // 200)
    res['trace_fine'] = {'t_s': t[::k].tolist(), 'Pfus_MW': (np.asarray(s['P_fusion'])[::k] / 1e6).tolist(),
                         'W_MJ': (W[::k] / 1e6).tolist(), 'q_min': np.asarray(s['q_min'])[::k].tolist(),
                         'Palpha_MW': (np.asarray(s['P_alpha_total'])[::k] / 1e6).tolist(),
                         'Prad_imp_MW': (np.abs(np.asarray(s['P_impurity_radiation_e']))[::k] / 1e6).tolist(),
                         'Te0_keV': np.asarray(p['T_e'])[::k, 0].tolist(),
                         'Te_vol_keV': np.asarray(s['T_e_volume_avg'])[::k].tolist()}
    res['profil_final'] = {v: np.asarray(p[v].isel(time=-1)).tolist() for v in ('T_e', 'T_i', 'q') if v in p}
    nom = f'grand_tokamak_{args.variante}{args.suffixe}_t{int(args.t_final)}.json'
    out = {'source': {'campagne': '035_base_rr10_grand_tokamak', 'nom': 'ref', 'base': 'large_tokamak_rr10_IN.DAT'},
           'entrees_torax': entrees, 'torax': res, 'erreur_torax': erreur, 'duree_calcul_s': duree, 'config': cfg}
    json.dump(out, open(os.path.join(ICI, nom), 'w'), indent=1, ensure_ascii=False)
    cles = ['Pfus_MW', 'Pfus_MW_moy2', 'Pfus_MW_min2', 'Pfus_MW_max2', 'H98_moy2', 'Te_vol_keV_moy2', 'q_min_moy2',
            'variation_W_dernier_10pc', 'amplitude_W_10pc_finaux', 'periode_W_s', 'n_passages_W', 'periode_Pfus_s',
            'n_dents_de_scie', 'periode_dents_s', 'Te0_keV', 'f_bootstrap', 'q95', 'n_pas', 't_final_s']
    print(json.dumps({c: res.get(c) for c in cles} | {'erreur': erreur, 'duree': duree}, indent=1))
