"""A-10c — Cas dynamique ITER L-mode de Citrin et al. (arXiv 2406.06718v4, § V, fig. 7, p. 12-13).

La configuration n'est pas publiée. Ce qui est publié (texte p. 12) : 300 s ; montée de
courant 3 -> 15 MA en 100 s, plateau 100 s, descente à 3 MA en 100 s ; 20 MW de chauffage
électronique pur, en rampe pendant les rampes de courant, modulé pendant 60 s au plateau ;
densité prescrite plate à f_GW 0,5 ; coefficients de transport constants ; transport de
chaleur et diffusion du courant. Ip(t) et Pext(t) sont relus dans la figure (vecteurs,
fig7_courbes.json) : Ip linéaire par morceaux (0, 3), (100, 15), (200, 15), (300, 3) MA ;
Pext (0, 0), (100, 20), puis créneaux 20/10 MW de 10 s avec fronts de 1 s entre 110 et
161 s, (200, 20), (300, 0) MW.

Choix de reconstruction (agent, réversibles, [provisoire]) : tout le reste comme le cas de la
fig. 6 (tableau II, ../a10_iter_lmode/config_iter_lmode.py) — géométrie CHEASE ITER hybrid,
D-T 50/50, Z_eff 2 (néon), chi_i 2, chi_e 1 m²/s, bord T 0,2 keV, dépôt gaussien 0,11/0,2,
bootstrap de Sauter, ohmique, échange e-i, fusion ; densité non évoluée, profil plat
(bord = moyenne) ; T initiales linéaires 0,8 -> 0,2 keV (moyenne arithmétique 0,5 keV sur
les mailles = valeur de départ des deux courbes de la fig. 7) ; psi initial depuis
l'équilibre, remis à 3 MA ; dt fixe 0,2 s (fronts de 1 s).
VARIANTES sert aux tests de sensibilité.
"""
import copy

IP = {0.0: 3.0e6, 100.0: 15.0e6, 200.0: 15.0e6, 300.0: 3.0e6}
PEXT_MW = {0.0: 0.0, 100.0: 20.0, 110.0: 20.0, 111.0: 10.0, 120.0: 10.0, 121.0: 20.0,
           130.0: 20.0, 131.0: 10.0, 140.0: 10.0, 141.0: 20.0, 150.0: 20.0, 151.0: 10.0,
           160.0: 10.0, 161.0: 20.0, 200.0: 20.0, 300.0: 0.0}

CONFIG = {
    'plasma_composition': {
        'main_ion': {'D': 0.5, 'T': 0.5},
        'impurity': {'impurity_mode': 'fractions', 'species': 'Ne'},
        'Z_eff': 2.0,
    },
    'profile_conditions': {
        'I_p': IP,
        'psi_source': 'geometry',
        'T_i': {0.0: {0.0: 0.8, 1.0: 0.2}},
        'T_i_right_bc': 0.2,
        'T_e': {0.0: {0.0: 0.8, 1.0: 0.2}},
        'T_e_right_bc': 0.2,
        'n_e_bar_is_f_GW': True,
        'normalize_n_e': True,
        'n_e_bar': 0.5,
        'n_e': {0.0: {0.0: 1.0, 1.0: 1.0}},
        'n_e_right_bc_is_f_GW': True,
        'n_e_right_bc': 0.5,
    },
    'numerics': {
        'evolve_ion_heat': True,
        'evolve_electron_heat': True,
        'evolve_current': True,
        'evolve_density': False,
    },
    'geometry': {
        'model_name': 'chease',
        'geometry_file': 'iterhybrid.mat2cols',
        'n_rho': 50,
        'R_major': 6.2,
        'a_minor': 2.0,
        'B_0': 5.3,
    },
    'sources': {
        'generic_heat': {
            'gaussian_location': 0.11,
            'gaussian_width': 0.2,
            'P_total': {t: p * 1e6 for t, p in PEXT_MW.items()},
            'electron_heat_fraction': 1.0,
        },
        'ohmic': {},
        'fusion': {},
        'ei_exchange': {},
    },
    'neoclassical': {'bootstrap_current': {'model_name': 'sauter'}},
    'pedestal': {},
    'transport': {
        'core_transport_models': {
            'constant': {'model_name': 'prescribed', 'chi_i': 2.0, 'chi_e': 1.0,
                         'D_e': 1.0, 'V_e': 0.0},
        },
    },
    'solver': {'solver_type': 'newton_raphson'},
    'time_step_calculator': {'calculator_type': 'fixed', 'dt': 0.2, 't_final': 300.0,
                             'exact_t_final': True},
}


def variante(nom):
    c = copy.deepcopy(CONFIG)
    if nom == 'base':
        pass
    elif nom == 'sans_fusion':
        del c['sources']['fusion']
    elif nom == 'T0_plat':          # T initiales plates 0,5 keV (bord 0,2)
        for k in ('T_i', 'T_e'):
            c['profile_conditions'][k] = {0.0: {0.0: 0.5, 0.98: 0.5, 1.0: 0.2}}
    elif nom == 'dt05':
        c['time_step_calculator']['dt'] = 0.5
    elif nom == 'psi_parametres':   # psi initial depuis le profil de courant paramétré de TORAX (psi_source 'j')
        c['profile_conditions']['psi_source'] = 'j'
    else:
        raise ValueError(nom)
    return c


VARIANTES = ['base', 'sans_fusion', 'T0_plat', 'dt05', 'psi_parametres']
