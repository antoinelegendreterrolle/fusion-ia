"""A-11w — Sensibilité de Q au piédestal de SPARC avec la géométrie publiée.

Enveloppe de `../a11d_geometrie_sparc/cas_d.py` (A-11d, PR #9 ; tant que la PR n'est pas fusionnée,
ce fichier n'existe que sur la branche `claude/a11d-geometrie-sparc` : l'extraire avec
`git checkout origin/claude/a11d-geometrie-sparc -- pistes/tokamak/torax/a11d_geometrie_sparc`).
Rien n'est modifié dans les scripts existants : on enveloppe `cas_rf2020.construire` et
`passerelle.lancer` avant que `cas_d.py` ne les enveloppe à son tour.

Toujours `--variante scie` (point EPED de A-11c/A-11d), puis :
- `--frac F`        : hauts de piédestal T_e_top et T_i_top multipliés par F (F = 0,5 redonne
                      exactement `scie_ttop12` : même multiplication dans `cas_rf2020.py` l. 56-57) ;
- `--sans_scie`     : modèle de dents de scie retiré juste avant le calcul ;
- `--dens_bord F`   : densité prescrite multipliée par une rampe 1 (ρ ≤ 0,5) → F (ρ ≥ 0,94), plus
                      n_e_top et la condition au bord multipliées par F (la densité n'évolue pas :
                      `evolve_density` False dans la passerelle) ;
- `--dO X`          : fraction d'oxygène n_O/n_e augmentée de X (Zeff +56·X, quasi-neutralité par
                      dilution du D-T) ;
toutes les autres options passent à `cas_d.py` / `cas_n.py` (`--last_surface_factor`, `--s_critical`, ...).

Sortie : `serie_<nom>.json` déplacé dans ce dossier, avec un bloc `a11w` (réglages).
Usage : python -I cas_w.py --nom NOM --frac F [--sans_scie] [--dens_bord F] [--dO X] [options de cas_d.py]
"""
import json, os, runpy, shutil, sys

import numpy as np

ICI = os.path.dirname(os.path.abspath(__file__))
TORAX_DIR = os.path.join(ICI, '..')
D_DIR = os.path.join(TORAX_DIR, 'a11d_geometrie_sparc')
sys.path.insert(0, os.path.join(TORAX_DIR, 'a11c_sparc_rf2020'))
import cas_rf2020 as C  # noqa: E402

argv = sys.argv[1:]


def extraire(opt, defaut, drapeau=False):
    if opt in argv:
        i = argv.index(opt)
        if drapeau:
            del argv[i]; return True
        v = argv[i + 1]; del argv[i:i + 2]; return v
    return defaut


frac = float(extraire('--frac', '1.0'))
sans_scie = extraire('--sans_scie', False, drapeau=True)
dens_bord = float(extraire('--dens_bord', '1.0'))
dO = float(extraire('--dO', '0.0'))
REGLAGES = {'frac_T_top': frac, 'sans_scie': sans_scie, 'dens_bord': dens_bord, 'dO': dO}

_construire = C.construire


def construire(variante, t_final):
    pt, cfg, entrees = _construire(variante, t_final)
    sm = cfg['pedestal']['structure_model']
    sm['T_e_top'] *= frac; sm['T_i_top'] *= frac
    entrees['T_e_top_keV'] = sm['T_e_top']; entrees['T_i_top_keV'] = sm['T_i_top']
    if dens_bord != 1.0:
        pc = cfg['profile_conditions']
        prof = pc['n_e'][0.0]
        r = np.array(list(prof.keys())); n = np.array(list(prof.values()))
        f = 1 + (dens_bord - 1) * np.clip((r - 0.5) / (C.RHO_TOP - 0.5), 0, 1)
        pc['n_e'] = {0.0: dict(zip(r.tolist(), (n * f).tolist()))}
        pc['n_e_right_bc'] *= dens_bord
        sm['n_e_top'] *= dens_bord
        entrees['n_top_m3'] = sm['n_e_top']; entrees['n_bord_m3'] = pc['n_e_right_bc']
    if dO != 0.0:
        sp = cfg['plasma_composition']['impurity']['species']
        sp['O'] = sp['O'] + dO
        entrees['composition'] = cfg['plasma_composition']
    entrees['a11w'] = REGLAGES
    return pt, cfg, entrees


C.construire = construire

_lancer = C.P.lancer


def lancer(cfg, diffusion_physique=True):
    if sans_scie:
        cfg.pop('mhd', None)
    dt, duree, erreur = _lancer(cfg, diffusion_physique=diffusion_physique)
    s = dt['scalars'].dataset
    t = np.asarray(s['time']); i50 = int(np.searchsorted(t, 0.5 * t[-1]))
    for nom in ('Z_eff_volume_avg', 'n_e_volume_avg', 'W_thermal_total', 'P_alpha_total', 'P_radiation_e'):
        if nom in s:
            REGLAGES['sortie_' + nom] = float(np.mean(np.asarray(s[nom])[i50:]))
    return dt, duree, erreur


C.P.lancer = lancer

if '--variante' not in argv:
    argv += ['--variante', 'scie']
sys.argv = [os.path.join(D_DIR, 'cas_d.py')] + argv
runpy.run_path(sys.argv[0], run_name='__main__')

nom = argv[argv.index('--nom') + 1]
src = os.path.join(D_DIR, f'serie_{nom}.json')
dst = os.path.join(ICI, f'serie_{nom}.json')
shutil.move(src, dst)
d = json.load(open(dst))
d['a11w'] = REGLAGES
json.dump(d, open(dst, 'w'), indent=1, ensure_ascii=False)
print('A-11w', nom, REGLAGES, 'Q_moy', d['Q_moy'])
