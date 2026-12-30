"""A-11 — Passerelle PROCESS (0D) -> TORAX 2.0.0 (1,5D).

Lit un point de fonctionnement PROCESS dans le `resultats.jsonl` d'une campagne (colonnes
versionnées : R0, A, B0, Ip, ne, Te, Zeff, Pinj, kappa95, delta95, solution) et dans le
fichier d'entrée de base (profils, piédestal, impuretés), construit une configuration TORAX,
la fait tourner jusqu'à l'état stationnaire et compare les grandeurs 0D et 1,5D.

Choix de traduction (tous discutés dans README.md) :
- Géométrie : équilibre CHEASE `iterhybrid.mat2cols` livré avec TORAX, remis à l'échelle
  (R0, a = R0/A, B0) ; la forme (kappa, delta) reste celle d'ITER hybride. Le volume TORAX
  est comparé au volume PROCESS (c'est la principale approximation géométrique).
- Densité : non évoluée. Profil PROCESS (parabolique, ou à piédestal si i_plasma_pedestal=1),
  remis à l'échelle sur la moyenne volumique PROCESS (`ne_m3`), puis prescrit dans TORAX.
  Défaut depuis A-11m (2026-12-26) : pour un piédestal et alphan < 1, la forme est lissée sur
  [rho_a, rho_ped], rho_a = 0,575 depuis A-11t (0,75 de A-11m à A-11s) (`../a11k_lissage/lissage.profil_lisse`, même moyenne volumique), parce
  que la marche de pente infinie en rho_ped⁻ fait basculer QLKNN dans un état TEM artificiel
  (A-11j, A-11k, A-11l). `lissage_rho_a=None` (option `--forme_brute`) rend l'ancienne forme.
- Températures : évoluées par QLKNN (modèle par défaut de TORAX 2.0.0) entre rho 0,15 et le
  haut du piédestal ; haut de piédestal T_top pris dans le profil PROCESS au même rayon
  (piédestal PROCESS si i_plasma_pedestal=1, sinon valeur du profil parabolique). Ti = Te
  au piédestal (tratio = 1 dans les deux bases).
- Courant : Ip de PROCESS, bootstrap Sauter, ohmique ; aucune source de courant externe.
- Chauffage : Pinj de PROCESS en gaussienne centrale (rho 0,12, largeur 0,2), 50 % électrons.
- Composition : D-T 50/50, impuretés en rapports n/ne de PROCESS (He, O ou Xe, W) ; Zeff
  calculé par TORAX (comparé au Zeff PROCESS).
- Pertes : rayonnement des impuretés (Mavrin), bremsstrahlung (Wesson), cyclotron
  (Albajar-Artaud, réflexion 0,6 = f_sync_reflect de PROCESS).
"""
import argparse, json, math, os, re, sys, time
import numpy as np

ICI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(ICI, '..', 'a11k_lissage'))
import lissage as LISSAGE  # noqa: E402

# Début du raccord lissé de la densité.
# A-11s (2026-12-29) : ρ_a 0,575 retenu pour la machine de 400 MWe (base large_tokamak_rr10, αn 0,5-0,9) par marge au
# seuil TEM (Ane QLKNN ≤ 9,195 − 0,2 au dernier point avant le piédestal ; `../a11s_choix_rho_a/README.md`).
# A-11t (2026-12-30) : défaut passé de 0,75 à 0,575 après audit (`../a11t_audit_lissage/README.md`) : le lissage ne
# s'applique qu'avec i_plasma_pedestal = 1 et alphan < 1, ce qui n'arrive qu'avec la base large_tokamak_rr10 et un
# alphan prescrit (A-11m, A-11q, A-11r, A-11s) ; les bases SPARC, ITER et ARC sont sans piédestal PROCESS, et les
# configurations SPARC publiées (A-11c, A-11d, A-11e, A-11n, A-12*) sont identiques au bit près.
LISSAGE_RHO_A = 0.575
LISSAGE_RHO_A_A11S = 0.575  # nom gardé pour les scripts qui l'importent
# Valeur historique (A-11k : 0,75 suffit, 0,85 non ; seuil entre 0,75 et 0,80, A-11l), défaut de A-11m à A-11s :
# les scripts de ces unités la passent explicitement pour rester reproductibles au bit près.
LISSAGE_RHO_A_A11M = 0.75
RACINE = os.path.abspath(os.path.join(ICI, '..', '..', '..', '..'))
PISTE = os.path.join(RACINE, 'pistes', 'tokamak')

# Indices PROCESS de f_nd_impurity_electrons -> symbole TORAX (He traité à part).
IMPURETES = {6: 'O', 13: 'Xe', 14: 'W'}

# Valeurs par défaut PROCESS v3.4.2 utilisées quand la base ne les donne pas.
# Vérifié (A-11b, 2026-12-15) : process/data_structure/physics_variables.py de PROCESS v3.4.2, l. 754.
DEFAUTS_PROCESS = {'f_nd_plasma_pedestal_greenwald': 0.85}


def lire_in_dat(chemin):
    d = {}
    for ligne in open(chemin):
        ligne = ligne.split('*')[0].strip()
        m = re.match(r'^([A-Za-z_][\w()]*)\s*=\s*([-+0-9.eEdD]+)', ligne)
        if m:
            d[m.group(1)] = float(m.group(2).replace('d', 'e').replace('D', 'e'))
    return d


def lire_point(campagne, nom):
    for l in open(os.path.join(PISTE, 'campagnes', campagne, 'resultats.jsonl')):
        d = json.loads(l)
        if d['nom'] == nom:
            return d
    raise KeyError(nom)


def profil_process(rho, moyenne, alpha, ped=None, beta=2.0):
    """Profil PROCESS (forme seule, remise à l'échelle ensuite).

    ped = None : parabolique (1 - rho^2)^alpha.
    ped = (rho_ped, x_ped, x_sep) en fraction du centre inconnu : on résout x0 tel que la
    moyenne volumique (cylindrique, 2 rho drho) vaille `moyenne`.
    """
    if ped is None:
        forme = (1 - rho**2) ** alpha
        moy = np.trapezoid(2 * rho * forme, rho)
        return moyenne * forme / moy
    rp, xped, xsep = ped

    def prof(x0):
        dedans = xped + (x0 - xped) * (1 - (rho / rp) ** beta) ** alpha
        dehors = xsep + (xped - xsep) * (1 - rho) / (1 - rp)
        return np.where(rho <= rp, dedans, dehors)

    lo, hi = xped, 20 * moyenne
    for _ in range(200):
        mid = 0.5 * (lo + hi)
        if np.trapezoid(2 * rho * prof(mid), rho) < moyenne:
            lo = mid
        else:
            hi = mid
    return prof(0.5 * (lo + hi))


def construire(point, base, t_final, rho_top_sans_ped=0.9, lissage_rho_a=LISSAGE_RHO_A):
    R0, A, B0 = point['R0_m'], point['A'], point['B0_T']
    a = R0 / A
    Ip = point['Ip_MA'] * 1e6
    ne, Te = point['ne_m3'], point['Te_keV']
    sol = point.get('solution') or {}
    nGW = Ip / 1e6 / (math.pi * a**2) * 1e20
    rho = np.linspace(0, 1, 401)
    pedestal = int(base.get('i_plasma_pedestal', 0)) == 1
    if pedestal:
        rp_n = base['radius_plasma_pedestal_density_norm']
        rp_t = base['radius_plasma_pedestal_temp_norm']
        fgw_ped = base.get('f_nd_plasma_pedestal_greenwald', DEFAUTS_PROCESS['f_nd_plasma_pedestal_greenwald'])
        nped = fgw_ped * nGW
        nsep = base['f_nd_plasma_separatrix_greenwald'] * nGW
        tped, tsep = base['temp_plasma_pedestal_kev'], base['temp_plasma_separatrix_kev']
        if lissage_rho_a is not None and base['alphan'] < 1:
            n_prof = LISSAGE.profil_lisse(rho, ne, base['alphan'], (rp_n, nped, nsep), lissage_rho_a)
            lisse = lissage_rho_a
        else:
            n_prof = profil_process(rho, ne, base['alphan'], (rp_n, nped, nsep), 2.0)
            lisse = None
        t_prof = profil_process(rho, Te, base['alphat'], (rp_t, tped, tsep), base.get('tbeta', 2.0))
        rho_top = rp_t
    else:
        n_prof = profil_process(rho, ne, base['alphan'])
        t_prof = profil_process(rho, Te, base['alphat'])
        rho_top = rho_top_sans_ped
        lisse = None
    T_top = float(np.interp(rho_top, rho, t_prof))
    n_top = float(np.interp(rho_top, rho, n_prof))
    n_bord = max(float(n_prof[-1]), 0.1 * ne)
    T_bord = max(float(t_prof[-1]), 0.1)
    n_prof = np.maximum(n_prof, n_bord)
    t_prof = np.maximum(t_prof, T_bord)

    # Composition : rapports n_imp / n_e de PROCESS.
    f = {i: base.get(f'f_nd_impurity_electrons({i})', 0.0) for i in range(1, 15)}
    for k, v in sol.items():
        m = re.match(r'f_nd_impurity_electrons\((\d+)\)', k)
        if m:
            f[int(m.group(1))] = v
    f_he = sol.get('f_nd_alpha_thermal_electron', f[2])
    especes = {'He4': f_he}
    for i, s in IMPURETES.items():
        if f[i] > 0:
            especes[s] = f[i]
    autres = {i: v for i, v in f.items() if v > 0 and i not in (1, 2) and i not in IMPURETES}
    if autres:
        raise ValueError(f'impuretés PROCESS non traduites : {autres}')

    pas = rho[::20]
    cfg = {
        'plasma_composition': {
            'main_ion': {'D': 0.5, 'T': 0.5},
            'impurity': {'impurity_mode': 'n_e_ratios', 'species': especes},
        },
        'profile_conditions': {
            'I_p': Ip,
            'psi_source': 'geometry',
            'T_i': {0.0: dict(zip(pas.tolist(), t_prof[::20].tolist()))},
            'T_e': {0.0: dict(zip(pas.tolist(), t_prof[::20].tolist()))},
            'T_i_right_bc': T_bord,
            'T_e_right_bc': T_bord,
            'n_e': {0.0: dict(zip(pas.tolist(), n_prof[::20].tolist()))},
            'normalize_n_e': False,
            'n_e_bar_is_f_GW': False,
            'n_e_right_bc': n_bord,
        } ,
        'numerics': {
            'current_diffusion_time_reduction_factor': 200,
            'evolve_ion_heat': True,
            'evolve_electron_heat': True,
            'evolve_current': True,
            'evolve_density': False,
        },
        'geometry': {
            'model_name': 'chease',
            'geometry_file': 'iterhybrid.mat2cols',
            'R_major': R0,
            'a_minor': a,
            'B_0': B0,
        },
        'sources': {
            'generic_heat': {
                'gaussian_location': 0.12,
                'gaussian_width': 0.2,
                'P_total': point['Pinj_MW'] * 1e6,
                'electron_heat_fraction': 0.5,
            },
            'ohmic': {},
            'fusion': {},
            'ei_exchange': {},
            'impurity_radiation': {'model_name': 'mavrin_fit'},
            'bremsstrahlung': {},
            'cyclotron_radiation': {'wall_reflection_coeff': base.get('f_sync_reflect', 0.6)},
        },
        'neoclassical': {'bootstrap_current': {'model_name': 'sauter'}},
        'pedestal': {
            'structure_model': {
                'model_name': 'set_T_top_n_top',
                'T_i_top': T_top,
                'T_e_top': T_top,
                'n_e_top': n_top,
                'rho_norm_top': rho_top,
            },
        },
        'transport': {
            'core_transport_models': {
                'qlknn': {
                    'model_name': 'qlknn',
                    'DV_effective': True,
                    'include_ITG': True, 'include_TEM': True, 'include_ETG': True,
                    'avoid_big_negative_s': True,
                    'An_min': 0.05,
                    'ITG_flux_ratio_correction': 1,
                    'rho_min': 0.15,
                    'rho_max': rho_top,
                },
                'inner_patch': {
                    'model_name': 'prescribed',
                    'chi_i': 1.0, 'chi_e': 1.0, 'D_e': 0.25, 'V_e': 0.0,
                    'rho_max': 0.15,
                },
            },
            'chi_min': 0.05, 'chi_max': 100, 'D_e_min': 0.05,
            'smoothing_width': 0.1,
        },
        'solver': {
            'solver_type': 'linear', 'use_fixed_point': True, 'n_fixed_point_iterations': 1,
            'chi_pereverzev': 30, 'D_pereverzev': 15, 'use_pereverzev': True,
        },
        'time_step_calculator': {
            'calculator_type': 'chi', 'max_dt': 0.5, 'chi_timestep_prefactor': 50,
            'dt_backtracking_factor': 3, 't_final': t_final, 'max_steps': 20000,
        },
    }
    entrees = {'rho_top': rho_top, 'T_top_keV': T_top, 'n_top_m3': n_top, 'n_bord_m3': n_bord,
               'T_bord_keV': T_bord, 'nGW_m3': nGW, 'especes_ne': especes, 'piedestal_process': pedestal,
               'T0_process_keV': float(t_prof[0]), 'n0_process_m3': float(n_prof[0]),
               'densite_lissee_rho_a': lisse}
    return cfg, entrees


T_BASCULE_COURANT = 50.0  # A-11q : fin de la mise à l'équilibre rapide du courant (s)


def diffusion_physique_si_scie(cfg, t_bascule=T_BASCULE_COURANT):
    """A-11q : avec dents de scie, facteur de diffusion du courant 200 jusqu'à t_bascule puis 1 (diffusion physique).

    A-11n / A-11p : un facteur 200 permanent fait partir le déclencheur de dents de scie presque à chaque pas et
    sous-estime la fusion de 11 à 21 %. Même calendrier que `../a11p_audit_facteur200/cas_p.py --t_bascule 50`.
    Ne touche pas un calcul sans dents de scie, ni un facteur déjà réglé (dict ou 1). Pour t_final < 2 t_bascule,
    la bascule a lieu à mi-parcours. Renvoie le temps de bascule appliqué (None si rien n'est changé).
    """
    num = cfg.get('numerics', {})
    f0 = num.get('current_diffusion_time_reduction_factor', 1.0)
    if 'sawtooth' not in cfg.get('mhd', {}) or isinstance(f0, dict) or f0 == 1:
        return None
    tb = min(t_bascule, 0.5 * cfg['time_step_calculator']['t_final'])
    num['current_diffusion_time_reduction_factor'] = {0.0: f0, tb: f0, tb + 1e-3: 1.0, 1e4: 1.0}
    return tb


def lancer(cfg, diffusion_physique=True):
    """Lance TORAX. diffusion_physique=False : comportement avant A-11q (facteur 200 permanent même avec scie)."""
    import torax
    if diffusion_physique:
        diffusion_physique_si_scie(cfg)
    t0 = time.time()
    hist = torax.run_simulation(torax.ToraxConfig.from_dict(cfg))
    duree = time.time() - t0
    dt = hist.simulation_output_to_xr()
    erreur = str(getattr(hist, 'sim_error', ''))
    return dt, duree, erreur


def bilan(dt, point):
    s = dt['scalars'].dataset
    p = dt['profiles'].dataset
    t = np.asarray(s['time'])
    def v(nom, i=-1):
        return float(np.asarray(s[nom])[i])
    i90 = int(np.searchsorted(t, 0.9 * t[-1]))
    W = np.asarray(s['W_thermal_total'])
    sortie = {
        't_final_s': float(t[-1]),
        'variation_W_dernier_10pc': float(abs(W[-1] - W[i90]) / W[-1]),
        'n_pas': int(len(t)),
        'derniers_dt_s': [float(x) for x in np.diff(t)[-5:]],
        'trace_t_s': [float(x) for x in t[::max(1, len(t) // 20)]],
        'trace_Pfus_MW': [float(x) / 1e6 for x in np.asarray(s['P_fusion'])[::max(1, len(t) // 20)]],
        'Pfus_MW': v('P_fusion') / 1e6,
        'Palpha_MW': v('P_alpha_total') / 1e6,
        'Pohm_MW': v('P_ohmic_e') / 1e6,
        'Paux_MW': v('P_aux_total') / 1e6,
        'Prad_imp_MW': -v('P_impurity_radiation_e') / 1e6 if v('P_impurity_radiation_e') < 0 else v('P_impurity_radiation_e') / 1e6,
        'Pbrems_MW': abs(v('P_bremsstrahlung_e')) / 1e6,
        'Pcyclo_MW': abs(v('P_cyclotron_radiation_e')) / 1e6,
        'Q_torax': v('Q_fusion'),
        'tauE_s': v('tau_E'),
        'W_J': v('W_thermal_total'),
        'H98': v('H98'),
        'Te_vol_keV': v('T_e_volume_avg'),
        'Ti_vol_keV': v('T_i_volume_avg'),
        'ne_vol_m3': v('n_e_volume_avg'),
        'ne_ligne_m3': v('n_e_line_avg'),
        'q95': v('q95'),
        'beta_N': v('beta_N'),
    }
    # Fenêtre de la seconde moitié du calcul : moyenne, min, max (détecte les oscillations).
    i50 = int(np.searchsorted(t, 0.5 * t[-1]))
    for nom, cle, ech in [('P_fusion', 'Pfus_MW', 1e-6), ('H98', 'H98', 1), ('tau_E', 'tauE_s', 1),
                          ('T_e_volume_avg', 'Te_vol_keV', 1), ('W_thermal_total', 'W_J', 1),
                          ('q_min', 'q_min', 1), ('P_ohmic_e', 'Pohm_MW', 1e-6)]:
        x = np.asarray(s[nom])[i50:] * ech
        poids = np.diff(t[i50 - 1:]) if i50 > 0 else np.diff(np.r_[t[0], t])
        sortie[cle + '_moy2'] = float(np.sum(x * poids) / np.sum(poids))
        sortie[cle + '_min2'] = float(x.min())
        sortie[cle + '_max2'] = float(x.max())
    for nom in ['f_bootstrap', 'I_bootstrap', 'Z_eff_volume_avg', 'li3', 'q_min']:
        if nom in s:
            sortie[nom] = v(nom)
    if 'volume' in p:
        sortie['V_m3'] = float(np.asarray(p['volume'].isel(time=-1))[-1])
    sortie['Te0_keV'] = float(np.asarray(p['T_e'].isel(time=-1))[0])
    sortie['Ti0_keV'] = float(np.asarray(p['T_i'].isel(time=-1))[0])
    sortie['Q_PROCESS_def'] = sortie['Pfus_MW'] / (sortie['Paux_MW'] + sortie['Pohm_MW'])
    return sortie


if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('--campagne', required=True)
    ap.add_argument('--nom', required=True)
    ap.add_argument('--base', required=True, help='fichier de pistes/tokamak/references')
    ap.add_argument('--t_final', type=float, default=10.0)
    ap.add_argument('--sortie', required=True)
    ap.add_argument('--T_top', type=float, default=None,
                    help='sensibilité : impose T au haut du piédestal (keV) au lieu de la valeur PROCESS')
    ap.add_argument('--forme_brute', action='store_true',
                    help='densité : forme PROCESS sans lissage même si alphan < 1 (comportement avant A-11m)')
    args = ap.parse_args()
    point = lire_point(args.campagne, args.nom)
    base = lire_in_dat(os.path.join(PISTE, 'references', args.base))
    cfg, entrees = construire(point, base, args.t_final,
                              lissage_rho_a=None if args.forme_brute else LISSAGE_RHO_A)
    if args.T_top is not None:
        cfg['pedestal']['structure_model']['T_i_top'] = args.T_top
        cfg['pedestal']['structure_model']['T_e_top'] = args.T_top
        entrees['T_top_keV'] = args.T_top
        entrees['T_top_impose'] = True
    dt, duree, erreur = lancer(cfg)
    res = bilan(dt, point)
    cols = ['R0_m', 'A', 'B0_T', 'Ip_MA', 'ne_m3', 'Te_keV', 'Zeff', 'Pinj_MW', 'Pohm_MW', 'Pfus_MW',
            'Palpha_MW', 'Q', 'H', 'tauE_s', 'W_J', 'Prad_MW', 'Ploss_MW', 'V_m3', 'kappa95', 'triang95', 'betaN']
    out = {'source': {'campagne': args.campagne, 'nom': args.nom, 'base': args.base},
           'process': {c: point.get(c) for c in cols}, 'entrees_torax': entrees,
           'torax': res, 'erreur_torax': erreur, 'duree_calcul_s': duree, 'config': cfg}
    json.dump(out, open(os.path.join(ICI, args.sortie), 'w'), indent=1, ensure_ascii=False)
    print(json.dumps({'torax': res, 'erreur': erreur, 'duree': duree, 'entrees': entrees}, indent=1))
