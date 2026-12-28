"""A-11h — Copie de `../a11g_cartographie_h/cas_h.py` (passerelle A-11 + dents de scie + rayonnement
piloté), appliquée aux points de la campagne 042 ; seuls changent la campagne par défaut et le
décalage de f_imp (0,203 au lieu de 0,283 : bremsstrahlung + cyclotron TORAX rapportés au chauffage
sur `h_c065` et `h_c070` dans A-11g, 0,461 − 0,259 et 0,466 − 0,263), pour que la fraction rayonnée
TORAX égale celle de PROCESS. Docstring d'origine :

Question : sur le point de 400 MWe que PROCESS calcule avec H = 0,70 ou 0,75 (H98 trouvé par TORAX
sur `ref` dans A-11f : 0,73-0,75), TORAX redonne-t-il le H98 et la fusion supposés par PROCESS ?
Si oui, la taille de machine lue à ce `hfact` est cohérente entre les deux couches.

Fraction du modèle `P_in_scaled_flat_profile` : f_imp = fraction rayonnée totale PROCESS (Prad /
(Palpha + Pinj + Pohm)) - 0,283 (bremsstrahlung + cyclotron TORAX rapportés au chauffage dans
A-11f, `scie_cf0.297` : (43,1 + 4,8) / 169,3). La fraction obtenue est relue dans la sortie.
"""
import argparse, json, os, sys
import numpy as np

ICI = os.path.dirname(os.path.abspath(__file__))
for d in ('a11f_rayonnement_pilote', 'a11b_grand_tokamak_scie', 'a11_passerelle'):
    sys.path.insert(0, os.path.join(ICI, '..', d))
sys.path.insert(0, os.path.join(ICI, '..', 'a11g_cartographie_h'))
import passerelle as P  # noqa: E402
import cas_scie as S  # noqa: E402
from cas_rad import moy_fen  # noqa: E402

if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('--campagne', default='042_hfact_coherence_torax')
    ap.add_argument('--nom', required=True)
    ap.add_argument('--t_final', type=float, default=100.0)
    ap.add_argument('--fraction', type=float, default=None, help='f_imp imposée (sinon calculée)')
    args = ap.parse_args()
    pt = P.lire_point(args.campagne, args.nom)
    base = P.lire_in_dat(os.path.join(P.PISTE, 'references', 'large_tokamak_rr10_IN.DAT'))
    cfg, entrees = P.construire(pt, base, args.t_final)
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
    nom = f'{args.nom}_scie_cf{f:.3f}_t{int(args.t_final)}.json'
    out = {'source': {'campagne': args.campagne, 'nom': args.nom, 'base': 'large_tokamak_rr10_IN.DAT'},
           'process': {'H': pt['H'], 'Pfus_MW': pt['Pfus_MW'], 'chauffage_MW': chauff, 'frac_rad_tot': frac_process,
                       'Te_vol_keV': pt['Te_keV'], 'R0_m': pt['R0_m']},
           'entrees_torax': entrees, 'torax': res, 'erreur_torax': erreur, 'duree_calcul_s': duree, 'config': cfg}
    json.dump(out, open(os.path.join(ICI, nom), 'w'), indent=1, ensure_ascii=False)
    cles = ['Pfus_MW_moy2', 'Pfus_MW_min2', 'Pfus_MW_max2', 'H98_moy2', 'Te_vol_keV_moy2', 'q_min_moy2',
            'variation_W_dernier_10pc', 'amplitude_W_10pc_finaux', 'Te0_keV', 'n_dents_de_scie', 't_final_s', 'V_m3']
    print(json.dumps({'process': out['process'], 'f_imp': f} | {c: res.get(c) for c in cles}
                     | {'bilan': b, 'erreur': erreur, 'duree': duree}, indent=1))
