"""A-11c — SPARC dans la passerelle A-11, avec les entrées de Rodriguez-Fernandez et al. 2020.

Point de départ : `construire()` de la passerelle A-11 sur le point PROCESS `q3_44` (campagne
036, base `sparc_rr10_IN.DAT` : R0 1,85 m, B0 12,2 T, Ip 8,705 MA, mêmes valeurs que le
tableau 1 de l'article). On remplace ensuite les entrées que PROCESS ne fournit pas ou
fournit autrement, par celles de l'article (doi:10.1017/S0022377820001075) :
- densité : profil de la fig. 3(b) lu en vecteurs (`rf2020_courbes.json`), prescrit ;
- haut de piédestal : rho 0,94, Te = Ti et ne lus sur la fig. 3(b) au même rayon
  (cohérent avec la pression EPED de la fig. 6a, voir README) ; bords à rho = 1 de la fig. 3(b) ;
- chauffage : P_ICRF 11 MW (tableau 1), 78 % aux ions (§ 3.3), dépôt central ;
- composition (§ 3.1.3) : nDT/ne 0,85, 3He 5 %, W 1,5e-5, impureté légère « Z = 9 »
  représentée par O (Z = 8) à 0,00616 (même charge totale Z·c = 0,0493 que Z = 9 à 0,00548,
  calculée par quasi-neutralité avec Z_W ~ 45 [hypothèse de cette unité]) ;
- transport : QLKNN de rho_min à 0,94 ; au centre, patch prescrit (variantes ci-dessous).
Variantes (--variante) :
  base     : patch central chi 1,0 m2/s sous rho 0,15 (comme A-11) ;
  centre01 : QLKNN à partir de rho 0,2, chi 0,1 m2/s sous 0,2 (valeur de l'article sur l'axe) ;
  scie     : base + modèle de dents de scie de TORAX 2.0.0 (déclenchement simple, q = 1) ;
  ttop23   : base avec T_top à 2/3 (dégradation du piédestal de la fig. 6c-d) ;
  scie_ttop23, scie_ttop12 : scie avec T_top à 2/3 et 1/2 (points de la fig. 6c).
"""
import argparse, json, os, sys
import numpy as np

ICI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(ICI, '..', 'a11_passerelle'))
import passerelle as P  # noqa: E402

RHO_TOP = 0.94
# Valeurs publiées utilisées pour la comparaison (tableau 3, § 3.2-3.3).
PUBLIE = {'Q': 9.0, 'H98': 1.0, 'Te_vol_keV': 8.2, 'Ti_vol_keV': 7.8, 'nu_Te': 2.7, 'nu_Ti': 2.5,
          'nu_ne': 1.3, 'Prad_MW': 13.2, 'f_bootstrap': 0.12, 'q95': 3.4,
          # Déduit du § 3.3 : 16,6 MW = 77 % de la puissance alpha -> Palpha 21,56 MW ; Pfus = 5,03 Palpha.
          'Palpha_MW_deduit': 16.6 / 0.77, 'Pfus_MW_deduit': 16.6 / 0.77 * 17.59 / 3.52,
          'P_ICRF_MW': 11.0, 'Pohm_MW': 1.3}


def courbe(d, nom):
    c = [c for c in d['fig3b']['courbes'] if c['nom'] == nom][0]
    rho = np.array(c['rho']); y = np.array(c['y']); e = np.array(c['epaisseur'])
    ok = e < 0.5  # garde les points où le trait n'est pas vertical (hors chute du piédestal)
    return rho[ok], y[ok]


def construire(variante, t_final):
    pt = P.lire_point('036_base_rr10_sparc', 'q3_44')
    base = P.lire_in_dat(os.path.join(P.PISTE, 'references', 'sparc_rr10_IN.DAT'))
    cfg, entrees = P.construire(pt, base, t_final)
    d = json.load(open(os.path.join(ICI, 'rf2020_courbes.json')))
    rn, yn = courbe(d, 'ne'); rt, yt = courbe(d, 'Te'); ri, yi = courbe(d, 'Ti')
    grille = np.linspace(0, 1, 21)
    ne = np.interp(grille, rn, yn) * 1e20
    T_top_e = float(np.interp(RHO_TOP, rt, yt)); T_top_i = float(np.interp(RHO_TOP, ri, yi))
    n_top = float(np.interp(RHO_TOP, rn, yn)) * 1e20
    n_bord, T_bord = float(yn[-1]) * 1e20, float(yt[-1])
    frac = {'ttop23': 2 / 3, 'scie_ttop23': 2 / 3, 'scie_ttop12': 0.5}.get(variante, 1.0)
    T_top_e *= frac; T_top_i *= frac
    pc = cfg['profile_conditions']
    pc['n_e'] = {0.0: dict(zip(grille.tolist(), ne.tolist()))}
    pc['n_e_right_bc'] = n_bord
    Te0 = np.interp(grille, rt, yt); Ti0 = np.interp(grille, ri, yi)
    pc['T_e'] = {0.0: dict(zip(grille.tolist(), Te0.tolist()))}
    pc['T_i'] = {0.0: dict(zip(grille.tolist(), Ti0.tolist()))}
    pc['T_e_right_bc'] = T_bord; pc['T_i_right_bc'] = T_bord
    cfg['pedestal']['structure_model'].update(
        {'T_e_top': T_top_e, 'T_i_top': T_top_i, 'n_e_top': n_top, 'rho_norm_top': RHO_TOP})
    cfg['plasma_composition'] = {
        'main_ion': {'D': 0.5, 'T': 0.5},
        'impurity': {'impurity_mode': 'n_e_ratios',
                     'species': {'He3': 0.05, 'O': 0.00616, 'W': 1.5e-5}},
    }
    gh = cfg['sources']['generic_heat']
    gh.update({'P_total': 11.0e6, 'electron_heat_fraction': 0.22, 'gaussian_location': 0.0,
               'gaussian_width': 0.15})
    tr = cfg['transport']['core_transport_models']
    tr['qlknn']['rho_max'] = RHO_TOP
    if variante == 'centre01':
        tr['qlknn']['rho_min'] = 0.2
        tr['inner_patch'].update({'chi_i': 0.1, 'chi_e': 0.1, 'rho_max': 0.2})
    if variante.startswith('scie'):
        cfg['mhd'] = {'sawtooth': {'trigger_model': {'model_name': 'simple'},
                                   'redistribution_model': {'model_name': 'simple'}}}
    entrees.update({'variante': variante, 'rho_top': RHO_TOP, 'T_e_top_keV': T_top_e,
                    'T_i_top_keV': T_top_i, 'n_top_m3': n_top, 'n_bord_m3': n_bord, 'T_bord_keV': T_bord,
                    'P_ICRF_MW': 11.0, 'composition': cfg['plasma_composition']})
    return pt, cfg, entrees


def comparer(dt, d):
    """NRMSD des profils finaux TORAX face à la fig. 3(b), sur rho 0 - 0,94."""
    p = dt['profiles'].dataset
    rho_t = np.asarray(p['rho_cell_norm']) if 'rho_cell_norm' in p else np.asarray(p['rho_norm'])
    out = {}
    for nom, var in (('Te', 'T_e'), ('Ti', 'T_i'), ('ne', 'n_e')):
        prof = np.asarray(p[var].isel(time=-1))
        r = np.asarray(p[var].coords[[c for c in p[var].coords if c.startswith('rho')][0]])
        rr, yy = courbe(d, nom)
        m = rr <= RHO_TOP
        mod = np.interp(rr[m], r, prof) / (1e20 if nom == 'ne' else 1)
        out[f'NRMSD_{nom}_pc'] = float(100 * np.sqrt(np.mean((mod - yy[m]) ** 2)) / np.mean(yy[m]))
        out[f'{nom}0_torax'] = float(prof[0] / (1e20 if nom == 'ne' else 1))
        out[f'{nom}0_publie'] = float(yy[0])
    return out


if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('--variante', default='base', choices=['base', 'centre01', 'scie', 'ttop23', 'scie_ttop23', 'scie_ttop12'])
    ap.add_argument('--t_final', type=float, default=8.0)
    args = ap.parse_args()
    pt, cfg, entrees = construire(args.variante, args.t_final)
    dt, duree, erreur = P.lancer(cfg, diffusion_physique=False)  # comportement avant A-11q
    res = P.bilan(dt, pt)
    res['Q_ICRF_seul'] = res['Pfus_MW'] / 11.0
    res['nu_Te'] = res['Te0_keV'] / res['Te_vol_keV']; res['nu_Ti'] = res['Ti0_keV'] / res['Ti_vol_keV']
    res['nu_ne'] = res.get('n_e0', 0)
    d = json.load(open(os.path.join(ICI, 'rf2020_courbes.json')))
    res['profils'] = comparer(dt, d)
    res['nu_ne'] = res['profils']['ne0_torax'] * 1e20 / res['ne_vol_m3']
    s = dt['scalars'].dataset; t = np.asarray(s['time']); i50 = int(np.searchsorted(t, 0.5 * t[-1]))
    res['Q_PROCESS_def_moy2'] = res['Pfus_MW_moy2'] / (res['Paux_MW'] + res['Pohm_MW_moy2'])
    res['Te_vol_keV_min2'], res['Te_vol_keV_max2'] = float(np.min(s['T_e_volume_avg'][i50:])), float(np.max(s['T_e_volume_avg'][i50:]))
    res['Ti_vol_keV_moy2'] = float(np.mean(s['T_i_volume_avg'][i50:]))
    out = {'variante': args.variante, 'publie': PUBLIE, 'entrees_torax': entrees, 'torax': res,
           'erreur_torax': erreur, 'duree_calcul_s': duree, 'config': cfg}
    json.dump(out, open(os.path.join(ICI, f'sparc_rf2020_{args.variante}.json'), 'w'), indent=1, ensure_ascii=False)
    cles = ['Pfus_MW', 'Pfus_MW_moy2', 'Pfus_MW_min2', 'Pfus_MW_max2', 'Q_PROCESS_def_moy2', 'Te_vol_keV_moy2', 'Ti_vol_keV_moy2', 'q_min_moy2', 'Q_PROCESS_def', 'Q_ICRF_seul', 'H98', 'H98_moy2', 'Te_vol_keV', 'Ti_vol_keV',
            'nu_Te', 'nu_Ti', 'nu_ne', 'Pohm_MW', 'Prad_imp_MW', 'Pbrems_MW', 'Pcyclo_MW', 'f_bootstrap', 'q95',
            'q_min', 'Z_eff_volume_avg', 'V_m3', 't_final_s', 'variation_W_dernier_10pc', 'n_pas']
    print(json.dumps({k: res.get(k) for k in cles} | {'profils': res['profils'], 'erreur': erreur, 'duree': duree}, indent=1))
