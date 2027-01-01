"""A-11d — Géométrie de SPARC dans la passerelle : équilibre publié au lieu d'ITER hybride remis à l'échelle.

Calcul identique à A-11n (`../a11n_scie/cas_n.py` : entrées de Rodriguez-Fernandez et al. 2020 via
`../a11c_sparc_rf2020/cas_rf2020.py`, dents de scie « simple », diffusion du courant ×200 jusqu'à
`--t_bascule` puis physique), sauf la géométrie :
- `--geometrie iter` : forme d'ITER hybride (`iterhybrid.mat2cols`) remise à l'échelle R0 1,85 m,
  a 0,569 m, B0 12,2 T (comportement de A-11c / A-11n, contrôle) ;
- `--geometrie sparc` : équilibre FreeGS de la décharge de référence de SPARC, double nul
  (`geo/SPARC_DN_PRD_freegs_20221013.geqdsk`, dépôt public CFS SPARCPublic, licence MIT, commit
  5b913b8216d05346b22e2e1e87c2ff100761613f, dossier PrimaryReferenceDischarge, fichier « 2 - »).
  Le fichier est en flux par radian (COCOS 1-8 : courant de Ampère sur la surface 0,95 = 8,697 MA
  avec ψ par radian, contre 1,38 MA avec ψ/2π, `verif_eqdsk.py`) ; la bibliothèque `eqdsk` l'identifie
  comme COCOS 7 ou 8 (même signe des champs) : `--cocos` 7 par défaut, 8 en contrôle.

Les sorties sont celles de `cas_n.py` (`serie_<nom>.json`, déplacé dans ce dossier) plus un bloc
`geometrie` (κ, δ, q95, f_bootstrap, volume) lu dans les sorties de TORAX.

Usage : python -I cas_d.py --geometrie iter|sparc --variante scie|scie_ttop12 --nom NOM [options de cas_n.py]
"""
import json, os, runpy, shutil, sys

ICI = os.path.dirname(os.path.abspath(__file__))
TORAX_DIR = os.path.join(ICI, '..')
sys.path.insert(0, os.path.join(TORAX_DIR, 'a11c_sparc_rf2020'))
import cas_rf2020 as C  # noqa: E402

GEO = os.path.join(ICI, 'geo')
FICHIER = 'SPARC_DN_PRD_freegs_20221013.geqdsk'

argv = sys.argv[1:]
def extraire(opt, defaut):
    if opt in argv:
        i = argv.index(opt); v = argv[i + 1]; del argv[i:i + 2]; return v
    return defaut
geometrie = extraire('--geometrie', 'sparc')
cocos = int(extraire('--cocos', '7'))
lsf = float(extraire('--last_surface_factor', '0.99'))
n_rho = extraire('--n_rho', None)
# Grille ψ du fichier (129 x 129, pas 2,7 cm) trop grossière : la boîte de recherche de TORAX (frontière ± 1 cm)
# coupe les surfaces au-delà de ψN ≈ 0,97 (`verif_eqdsk.py`). Raffinement ×4 par défaut.
resol = int(extraire('--target_psi_grid_resolution', '516'))

_construire = C.construire


def construire(variante, t_final):
    pt, cfg, entrees = _construire(variante, t_final)
    if geometrie == 'sparc':
        cfg['geometry'] = {'model_name': 'eqdsk', 'geometry_file': FICHIER, 'geometry_directory': GEO,
                           'cocos': cocos, 'last_surface_factor': lsf,
                           'target_psi_grid_resolution': resol}
    if n_rho is not None:
        cfg['geometry']['n_rho'] = int(n_rho)
    entrees['geometrie'] = dict(cfg['geometry'])
    return pt, cfg, entrees


C.construire = construire

# Capture des sorties de TORAX pour le bloc « géométrie ».
_lancer = C.P.lancer
CAPTURE = {}


def lancer(cfg, diffusion_physique=True):
    dt, duree, erreur = _lancer(cfg, diffusion_physique=diffusion_physique)
    import numpy as np
    s = dt['scalars'].dataset; p = dt['profiles'].dataset
    t = np.asarray(s['time']); i50 = int(np.searchsorted(t, 0.5 * t[-1]))
    def moy(nom):
        return float(np.mean(np.asarray(s[nom])[i50:])) if nom in s else None
    g = {k: moy(k) for k in ['q95', 'f_bootstrap', 'I_bootstrap', 'li3', 'beta_N', 'H98', 'tau_E',
                             'n_e_volume_avg', 'T_e_volume_avg', 'T_i_volume_avg', 'P_ohmic_e', 'q_min']}
    for nom in ['elongation', 'delta', 'delta_upper', 'delta_lower', 'volume', 'area', 'vpr', 'R_major', 'a_minor', 'B_0']:
        for ds in (p, s):
            if nom in ds:
                x = np.asarray(ds[nom])
                g[nom] = x[-1].tolist() if x.ndim == 1 and ds is p else (x.tolist() if x.ndim == 0 else x[..., -1].tolist() if x.ndim > 1 else x[-1].tolist())
                break
    if 'q' in p:
        q = np.asarray(p['q'])
        g['q_profil_final'] = q[-1].tolist()
    if 'volume' in p:
        g['V_m3'] = float(np.asarray(p['volume'])[-1][-1])
    CAPTURE.update(g)
    return dt, duree, erreur


C.P.lancer = lancer

sys.argv = [os.path.join(TORAX_DIR, 'a11n_scie', 'cas_n.py')] + argv
runpy.run_path(sys.argv[0], run_name='__main__')

nom = argv[argv.index('--nom') + 1]
src = os.path.join(TORAX_DIR, 'a11n_scie', f'serie_{nom}.json')
dst = os.path.join(ICI, f'serie_{nom}.json')
shutil.move(src, dst)
d = json.load(open(dst))
d['geometrie'] = {'choix': geometrie, 'cocos': cocos if geometrie == 'sparc' else None,
                  'last_surface_factor': lsf if geometrie == 'sparc' else None,
                  'target_psi_grid_resolution': resol if geometrie == 'sparc' else None, 'n_rho': n_rho, **CAPTURE}
json.dump(d, open(dst, 'w'), indent=1, ensure_ascii=False)
print(json.dumps({k: v for k, v in CAPTURE.items() if k not in ('q_profil_final',) and not isinstance(v, list)}, indent=1))
