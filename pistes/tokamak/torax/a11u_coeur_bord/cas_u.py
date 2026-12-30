"""A-11u — SPARC (géométrie publiée) : d'où vient l'excès de sensibilité de Q au piédestal ?

Enveloppe de `../a11w_sensibilite_piedestal/cas_w.py` (elle-même enveloppe de
`../a11d_geometrie_sparc/cas_d.py`, A-11d, PR #9 ; tant que la PR n'est pas fusionnée, extraire ce dossier
avec `git checkout origin/claude/a11d-geometrie-sparc -- pistes/tokamak/torax/a11d_geometrie_sparc`).
Aucun script existant n'est modifié : on enveloppe `cas_rf2020.construire` et `passerelle.lancer` avant
`cas_w.py` et `cas_d.py`, qui les enveloppent à leur tour.

Options propres (les autres passent à `cas_w.py` : `--frac`, `--sans_scie`, ...) :
- `--transport qlknn|sans_etg|bgb|tglfnn` : QLKNN de la passerelle (défaut), QLKNN sans le mode ETG
  (`include_ETG` False), ou modèle témoin sans seuil Bohm-gyroBohm de TORAX 2.0.0 sur la même plage
  (ρ 0,15-0,94, même patch central), ou TGLFNN-UKAEA « multimachine » (substitut neuronal de TGLF,
  poids fournis avec TORAX 2.0.0 par le paquet `tglfnn_ukaea` 0.3.0, réglages par défaut) ;
- `--mult_bgb M` : multiplicateur commun des 4 coefficients Bohm et gyroBohm (étalonnage du témoin).
Sortie : `serie_<nom>.json` de `cas_w.py`, déplacé ici, plus un bloc `profils` : T_e, T_i, n_e, q, chi
turbulents électrons et ions, moyennés dans le temps sur la fenêtre d'analyse, et `vpr` (dV/dρ).
"""
import json, os, runpy, shutil, sys

import numpy as np

ICI = os.path.dirname(os.path.abspath(__file__))
TORAX_DIR = os.path.join(ICI, '..')
W_DIR = os.path.join(TORAX_DIR, 'a11w_sensibilite_piedestal')
sys.path.insert(0, os.path.join(TORAX_DIR, 'a11c_sparc_rf2020'))
import cas_rf2020 as C  # noqa: E402

argv = sys.argv[1:]


def extraire(opt, defaut):
    if opt in argv:
        i = argv.index(opt); v = argv[i + 1]; del argv[i:i + 2]; return v
    return defaut


transport = extraire('--transport', 'qlknn')
mult = float(extraire('--mult_bgb', '1.0'))
fenetre = float(argv[argv.index('--fenetre') + 1]) if '--fenetre' in argv else None
REGL = {'transport': transport, 'mult_bgb': mult if transport == 'bgb' else None}

_construire = C.construire


def construire(variante, t_final):
    pt, cfg, entrees = _construire(variante, t_final)
    tr = cfg['transport']['core_transport_models']
    if transport == 'sans_etg':
        tr['qlknn']['include_ETG'] = False
    elif transport == 'bgb':
        q = tr.pop('qlknn')
        tr['bgb'] = {'model_name': 'bohm_gyrobohm', 'rho_min': q['rho_min'], 'rho_max': q['rho_max'],
                     **{f'chi_{s}_{t}_multiplier': mult for s in 'ei' for t in ('bohm', 'gyrobohm')}}
    elif transport == 'tglfnn':
        q = tr.pop('qlknn')
        tr['tglfnn'] = {'model_name': 'tglfnn_ukaea', 'machine': 'multimachine',
                        'rho_min': q['rho_min'], 'rho_max': q['rho_max']}
    entrees['a11u'] = REGL
    entrees['transport_config'] = json.loads(json.dumps(cfg['transport']))
    return pt, cfg, entrees


C.construire = construire

_lancer = C.P.lancer
PROFILS = {}


def lancer(cfg, diffusion_physique=True):
    dt, duree, erreur = _lancer(cfg, diffusion_physique=diffusion_physique)
    p = dt['profiles'].dataset
    t = np.asarray(p['time'])
    t0 = fenetre if fenetre is not None else 0.5 * t[-1]
    m = t >= t0
    w = np.diff(np.r_[t[m][0], t[m]])  # poids : durée de chaque pas
    w = np.where(w > 0, w, 1e-12)
    for var in ('T_e', 'T_i', 'n_e', 'q', 'chi_turb_e', 'chi_turb_i', 'vpr', 'psi'):
        if var not in p:
            continue
        x = p[var]
        cr = [c for c in x.coords if c.startswith('rho')][0]
        a = np.asarray(x)[m]
        PROFILS[var] = {'rho': np.asarray(x.coords[cr]).tolist(),
                        'moyenne': (np.sum(a * w[:, None], 0) / np.sum(w)).tolist(),
                        'final': a[-1].tolist()}
    PROFILS['fenetre_s'] = [float(t0), float(t[-1])]
    return dt, duree, erreur


C.P.lancer = lancer

sys.argv = [os.path.join(W_DIR, 'cas_w.py')] + argv
runpy.run_path(sys.argv[0], run_name='__main__')

nom = argv[argv.index('--nom') + 1]
src = os.path.join(W_DIR, f'serie_{nom}.json')
dst = os.path.join(ICI, f'serie_{nom}.json')
shutil.move(src, dst)
d = json.load(open(dst))
d['a11u'] = REGL
d['profils'] = PROFILS
json.dump(d, open(dst, 'w'), indent=1, ensure_ascii=False)
print('A-11u', nom, REGL, 'Q_moy', d['Q_moy'])
