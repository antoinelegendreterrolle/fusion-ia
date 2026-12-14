"""A-10 — Cas de vérification TORAX/RAPTOR de Citrin et al. (arXiv 2406.06718, fig. 6).

Traduction, vers l'API de TORAX 2.0.0, de la configuration publiée au tableau II de
l'article (écrite pour TORAX v0.x, 2024). Correspondances et choix :
- Ai 2,5 -> main_ion D 50 % / T 50 % ; Zeff 2,0, Zimp 10 -> impureté Ne (Z = 10).
- Ip 11,5 MA, Ip_from_parameters -> I_p fixé dans profile_conditions, psi initial pris
  dans l'équilibre CHEASE (iterhybrid.mat2cols, le fichier « ITER_hybrid_citrin_equil »).
- Ti, Te initiaux linéaires 8 -> 0,2 keV, bord 0,2 keV.
- ne : bord 0,5e20, nbar 0,8e20 absolu (nbar_is_fGW False), npeak 1,0 (profil initial plat).
- set_pedestal False -> pas de modèle de piédestal.
- 50 mailles radiales ; 10 s ; dt fixe 0,05 s ; 4 équations évoluées.
- nbi_particle_source -> generic_particle (3e21 /s, centre 0,2, largeur 0,25).
- generic_ion_el_heat_source -> generic_heat (rsource 0,11, w 0,2, 50 MW, 50 % électrons).
- j_bootstrap, ohmic, fusion, qei : activés avec leurs paramètres par défaut.
- transport constant : chi_i 2, chi_e 1, D_e 1, V_e -0,15.
- Newton-Raphson (le prédicteur-correcteur de v0.x n'existe plus pour ce solveur en 2.0.0 ;
  il ne sert qu'à initialiser l'itération, la solution convergée est la même).
- transport « constant » de v0.x -> modèle « prescribed » (coefficients uniformes) ;
  bornes chi_min 0,05, D_e_min 0,05 par défaut, sans effet ici (coefficients >= 1).
Les sources non listées dans le tableau II (courant externe, gas puff, pastilles) sont
absentes. Écart de traduction possible : TORAX v0.x pouvait activer par défaut une source
de courant externe (« jext ») ; voir le README.
"""

CONFIG = {
    'plasma_composition': {
        'main_ion': {'D': 0.5, 'T': 0.5},
        'impurity': {'impurity_mode': 'fractions', 'species': 'Ne'},
        'Z_eff': 2.0,
    },
    'profile_conditions': {
        'I_p': 11.5e6,
        'psi_source': 'geometry',
        'T_i': {0.0: {0.0: 8.0, 1.0: 0.2}},
        'T_i_right_bc': 0.2,
        'T_e': {0.0: {0.0: 8.0, 1.0: 0.2}},
        'T_e_right_bc': 0.2,
        'n_e_right_bc': 0.5e20,
        'n_e_bar_is_f_GW': False,
        'normalize_n_e': True,
        'n_e_bar': 0.8e20,
        'n_e': {0.0: {0.0: 1.0, 1.0: 1.0}},
    },
    'numerics': {
        'evolve_ion_heat': True,
        'evolve_electron_heat': True,
        'evolve_current': True,
        'evolve_density': True,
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
        'generic_particle': {
            'S_total': 3.0e21,
            'deposition_location': 0.2,
            'particle_width': 0.25,
        },
        'generic_heat': {
            'gaussian_location': 0.11,
            'gaussian_width': 0.2,
            'P_total': 50.0e6,
            'electron_heat_fraction': 0.5,
        },
        'ohmic': {},
        'fusion': {},
        'ei_exchange': {},
    },
    'neoclassical': {
        'bootstrap_current': {'model_name': 'sauter'},
    },
    'pedestal': {},
    'transport': {
        'core_transport_models': {
            'constant': {
                'model_name': 'prescribed',
                'chi_i': 2.0,
                'chi_e': 1.0,
                'D_e': 1.0,
                'V_e': -0.15,
            },
        },
    },
    'solver': {
        'solver_type': 'newton_raphson',
    },
    'time_step_calculator': {
        'calculator_type': 'fixed',
        'dt': 0.05,
        't_final': 10.0,
        'exact_t_final': True,
    },
}
