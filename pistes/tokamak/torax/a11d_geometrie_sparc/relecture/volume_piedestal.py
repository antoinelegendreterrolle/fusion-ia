"""A-11v, point 3(b) — Où tombe le haut du piédestal (ρ_top = 0,94, flux toroïdal normalisé) dans chaque géométrie ?

Construit la géométrie TORAX de `d0` (ITER hybride remise à l'échelle) et de `d1` (équilibre SPARC, lsf 0,99 ;
et 0,995 / 0,998) exactement comme `cas_d.py`, et donne : volume total, fraction du volume sous ρ 0,94,
volume de la couche de piédestal, ψN poloïdal au rayon ρ 0,94 et rayon mineur relatif r/a au plan médian.
Les entrées du piédestal (T_top, n_top, rho_norm_top) sont lues dans la configuration construite.

Usage (depuis ce dossier) : python -I volume_piedestal.py > volume_piedestal.txt   (environnement .venv-torax)
"""
import os, sys
import numpy as np

ICI = os.path.dirname(os.path.abspath(__file__))
HAUT = os.path.dirname(ICI)
sys.path.insert(0, os.path.join(HAUT, '..', 'a11c_sparc_rf2020'))
import cas_rf2020 as C  # noqa: E402
import torax  # noqa: E402

GEO = os.path.join(HAUT, 'geo')


for nom, lsf in (('iter', None), ('sparc', 0.99), ('sparc', 0.995), ('sparc', 0.998)):
    for var in ('scie', 'scie_ttop12'):
        pt, cfg, entrees = C.construire(var, 14.0)
        if nom == 'sparc':
            cfg['geometry'] = {'model_name': 'eqdsk', 'geometry_file': 'SPARC_DN_PRD_freegs_20221013.geqdsk',
                               'geometry_directory': GEO, 'cocos': 7, 'last_surface_factor': lsf,
                               'target_psi_grid_resolution': 516}
        ped = cfg['pedestal']['structure_model']
        if var == 'scie':
            tc = torax.ToraxConfig.from_dict(cfg)
            g = tc.geometry.build_runtime_params(0.0).geometry  # API TORAX 2.0.0
            rho = np.asarray(g.rho_face_norm); V = np.asarray(g.volume_face)
            frac = float(np.interp(0.94, rho, V) / V[-1])
            psi = np.asarray(g.psi_from_Ip_face) if hasattr(g, 'psi_from_Ip_face') else None
            Rin = np.asarray(g.R_in_face); Rout = np.asarray(g.R_out_face)
            a_rel = (Rout - Rin) / (Rout[-1] - Rin[-1])
            ligne = (f'{nom:5s} lsf {str(lsf):5s} : V {V[-1]:.3f} m³ ; V(ρ ≤ 0,94)/V {frac:.4f} ; couche de piédestal '
                     f'{V[-1] * (1 - frac):.3f} m³ ; r/a au plan médian à ρ 0,94 : {float(np.interp(0.94, rho, a_rel)):.4f}')
            if psi is not None:
                pn = (psi - psi[0]) / (psi[-1] - psi[0])
                ligne += f' ; ψN à ρ 0,94 : {float(np.interp(0.94, rho, pn)):.4f}'
            print(ligne)
        print(f'      {var:12s} rho_norm_top {ped["rho_norm_top"]} ; T_e_top {ped["T_e_top"]:.4f} keV ; '
              f'T_i_top {ped["T_i_top"]:.4f} keV ; n_e_top {ped["n_e_top"]:.4e} m⁻³')
