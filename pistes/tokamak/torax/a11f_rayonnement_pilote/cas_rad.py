"""A-11f — Grand tokamak `ref` avec dents de scie et rayonnement « piloté » (TORAX 2.0.0).

Problème (A-11b) : avec la fraction de xénon de PROCESS fixée (n_Xe/n_e = 6,30e-4) et le
rayonnement de Mavrin, le point s'effondre (Xe ×1, ×0,9) ou oscille (×0,75, ×0,5).
TORAX 2.0.0 n'a pas de rétroaction sur une impureté (seulement sur la densité :
`generic_particle` feedback). Le seul modèle de rayonnement qui suit le chauffage est
`impurity_radiation: P_in_scaled_flat_profile` (classe ConstantFraction…) : P_rad = f × (somme des sources de chauffage :
alpha + auxiliaire + ohmique), réparti uniformément en densité de puissance sur le volume.
C'est l'équivalent d'une rétroaction parfaite sur la fraction rayonnée.

Ce script reprend `construire()` de A-11b (variante `scie`, passerelle A-11 inchangée), garde le
xénon dans la composition (dilution, Zeff, bremsstrahlung inchangés) et remplace seulement le
modèle de rayonnement des impuretés par `constant_fraction` avec --fraction f.
Le bremsstrahlung et le cyclotron restent calculés à part, comme dans A-11.
Sortie : `grand_tokamak_cf<f>_t<t_final>.json` (même format que A-11b + bilan de rayonnement).
"""
import argparse, json, os, sys
import numpy as np

ICI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(ICI, '..', 'a11b_grand_tokamak_scie'))
sys.path.insert(0, os.path.join(ICI, '..', 'a11_passerelle'))
import passerelle as P  # noqa: E402
import cas_scie as S  # noqa: E402


def moy_fen(s, t, nom, debut, ech=1e-6):
    i = int(np.searchsorted(t, debut))
    poids = np.diff(t[i - 1:]) if i > 0 else np.diff(np.r_[t[0], t])
    x = np.abs(np.asarray(s[nom])[i:]) * ech
    return float(np.sum(x * poids) / np.sum(poids))


if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('--fraction', type=float, required=True,
                    help='fraction_P_heating du modèle constant_fraction (rayonnement des impuretés)')
    ap.add_argument('--t_final', type=float, default=100.0)
    ap.add_argument('--variante', default='scie', choices=['sans', 'scie'])
    args = ap.parse_args()
    pt, cfg, entrees = S.construire(args.variante, args.t_final)
    cfg['sources']['impurity_radiation'] = {'model_name': 'P_in_scaled_flat_profile',
                                            'fraction_P_heating': args.fraction}
    entrees['rayonnement'] = {'model_name': 'P_in_scaled_flat_profile', 'fraction_P_heating': args.fraction}
    dt, duree, erreur = P.lancer(cfg, diffusion_physique=False)  # comportement avant A-11q
    res = P.bilan(dt, pt)
    s = dt['scalars'].dataset
    t = np.asarray(s['time'])
    res['fenetre_2e_moitie'] = S.stats_fenetre(s, t, 0.5 * t[-1])
    res['fenetre_10pc_finaux'] = S.stats_fenetre(s, t, 0.9 * t[-1])
    W = np.asarray(s['W_thermal_total'])
    w10 = res['fenetre_10pc_finaux']['W_J']
    res['amplitude_W_10pc_finaux'] = (w10['max'] - w10['min']) / w10['moy']
    res['periode_W_s'], res['n_passages_W'] = S.periode(t, W, 0.5 * t[-1])
    # Bilan de rayonnement, moyenné sur la seconde moitié.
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
    nom = f'grand_tokamak_{args.variante}_cf{args.fraction:.3f}_t{int(args.t_final)}.json'
    out = {'source': {'campagne': '035_base_rr10_grand_tokamak', 'nom': 'ref', 'base': 'large_tokamak_rr10_IN.DAT'},
           'entrees_torax': entrees, 'torax': res, 'erreur_torax': erreur, 'duree_calcul_s': duree, 'config': cfg}
    json.dump(out, open(os.path.join(ICI, nom), 'w'), indent=1, ensure_ascii=False)
    cles = ['Pfus_MW_moy2', 'Pfus_MW_min2', 'Pfus_MW_max2', 'H98_moy2', 'Te_vol_keV_moy2', 'q_min_moy2',
            'variation_W_dernier_10pc', 'amplitude_W_10pc_finaux', 'periode_W_s', 'Te0_keV', 'n_dents_de_scie', 't_final_s']
    print(json.dumps({c: res.get(c) for c in cles} | {'bilan': b, 'erreur': erreur, 'duree': duree}, indent=1))
