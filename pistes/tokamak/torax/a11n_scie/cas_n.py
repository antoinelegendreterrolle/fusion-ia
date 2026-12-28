"""A-11n — Dents de scie de SPARC dans TORAX 2.0.0 : période, rayon d'inversion, série de Q.

Configuration identique à A-11c / A-11e (`construire()` de `../a11c_sparc_rf2020/cas_rf2020.py`,
variantes `scie` = haut de piédestal EPED, `scie_ttop12` = haut de piédestal divisé par 2),
avec en plus :
- les réglages du modèle « simple » de TORAX 2.0.0 (`s_critical`, `minimum_radius`,
  `flattening_factor`, `mixing_radius_multiplier`, `crash_step_duration`) ;
- le facteur `current_diffusion_time_reduction_factor` de la passerelle (200, comme l'exemple ITER
  hybride de TORAX) rendu dépendant du temps : 200 jusqu'à `--t_bascule`, puis `--facteur_apres`.
  Ce facteur divise le terme transitoire de l'équation du flux poloïdal (`numerics.py` de TORAX) :
  il accélère d'autant la reconstruction du cisaillement à q = 1 entre deux crashs.

Sorties (`serie_<nom>.json`) : séries temporelles (t, crash, Pfus, Pohm, Q = Pfus/(P_ICRF + Pohm),
Te(0), rayon de q = 1, cisaillement à q = 1), liste des crashs, période, rayon d'inversion
(rayon où Te avant/après crash se croisent), moyennes sur la fenêtre d'analyse.

Usage : python -I cas_n.py --variante scie|scie_ttop12 --nom NOM [options]
"""
import argparse, json, os, sys, time
import numpy as np

ICI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(ICI, '..', 'a11c_sparc_rf2020'))
import cas_rf2020 as C  # noqa: E402

ap = argparse.ArgumentParser()
ap.add_argument('--variante', required=True, choices=['scie', 'scie_ttop12'])
ap.add_argument('--nom', required=True)
ap.add_argument('--t_final', type=float, default=8.0)
ap.add_argument('--max_steps', type=int, default=20000)
ap.add_argument('--t_bascule', type=float, default=None, help='temps où le facteur de diffusion du courant change')
ap.add_argument('--facteur_apres', type=float, default=1.0)
ap.add_argument('--s_critical', type=float, default=None)
ap.add_argument('--minimum_radius', type=float, default=None)
ap.add_argument('--flattening_factor', type=float, default=None)
ap.add_argument('--mixing_radius_multiplier', type=float, default=None)
ap.add_argument('--crash_step_duration', type=float, default=None)
ap.add_argument('--fenetre', type=float, default=None, help='début de la fenêtre d\'analyse [s] (défaut : moitié)')
args = ap.parse_args()

pt, cfg, entrees = C.construire(args.variante, args.t_final)
cfg['time_step_calculator']['max_steps'] = args.max_steps
if args.t_bascule is not None:
    f0 = cfg['numerics']['current_diffusion_time_reduction_factor']
    # Interpolation linéaire entre deux points très proches = marche.
    cfg['numerics']['current_diffusion_time_reduction_factor'] = {
        0.0: f0, args.t_bascule: f0, args.t_bascule + 1e-3: args.facteur_apres, 1e3: args.facteur_apres}
st = cfg['mhd']['sawtooth']
if args.s_critical is not None:
    st['trigger_model']['s_critical'] = args.s_critical
if args.minimum_radius is not None:
    st['trigger_model']['minimum_radius'] = args.minimum_radius
if args.flattening_factor is not None:
    st['redistribution_model']['flattening_factor'] = args.flattening_factor
if args.mixing_radius_multiplier is not None:
    st['redistribution_model']['mixing_radius_multiplier'] = args.mixing_radius_multiplier
if args.crash_step_duration is not None:
    st['crash_step_duration'] = args.crash_step_duration

dt_, duree, erreur = C.P.lancer(cfg, diffusion_physique=False)  # comportement avant A-11q
s = dt_['scalars'].dataset
p = dt_['profiles'].dataset
t = np.asarray(s['time'])
# Le drapeau `sawtooth_crash` des sorties reste à 0 dans TORAX 2.0.0 (contrôle n1) : un crash se
# reconnaît à un pas de temps égal à `crash_step_duration` (1e-5 s par défaut). crash[k] = état
# juste après le crash, Te[k-1] = état juste avant.
csd = args.crash_step_duration or 1e-5
crash = np.r_[False, np.diff(t) < 10 * csd]
Pfus = np.asarray(s['P_fusion']) / 1e6
Pohm = np.asarray(s['P_ohmic_e']) / 1e6
Q = Pfus / (11.0 + Pohm)


def axe_rho(a):
    return np.asarray(a.coords[[c for c in a.coords if c.startswith('rho')][0]])


Te = np.asarray(p['T_e']); rTe = axe_rho(p['T_e'])
q = np.asarray(p['q']); rq = axe_rho(p['q'])
sh = np.asarray(p['magnetic_shear']) if 'magnetic_shear' in p else None


def rho_q1(qp):
    idx = np.where((qp[:-1] - 1) * (qp[1:] - 1) <= 0)[0]
    if len(idx) == 0:
        return 0.0
    i = idx[-1]
    return float(rq[i] + (rq[i + 1] - rq[i]) * (1 - qp[i]) / (qp[i + 1] - qp[i]))


rq1 = np.array([rho_q1(q[k]) for k in range(len(t))])
s_q1 = np.array([float(np.interp(rq1[k], axe_rho(p['magnetic_shear']), sh[k])) if sh is not None else np.nan
                 for k in range(len(t))])
t0 = args.fenetre if args.fenetre is not None else 0.5 * t[-1]
m = t >= t0
poids = np.diff(np.r_[t[m][0], t[m]]) if m.sum() > 1 else np.ones(m.sum())
poids = np.diff(t[np.r_[np.where(m)[0][0] - 1, np.where(m)[0]]]) if np.where(m)[0][0] > 0 else poids


def moy(x):
    return float(np.sum(x[m] * poids) / np.sum(poids))


ic = np.where(crash)[0]
icf = ic[t[ic] >= t0]
periodes = np.diff(t[icf]) if len(icf) > 1 else np.array([])
# Rayon d'inversion : Te juste avant et juste après chaque crash (dans la fenêtre), croisement.
inv = []
for k in icf:
    if k == 0:
        continue
    d = Te[k] - Te[k - 1]
    j = np.where((d[:-1] < 0) & (d[1:] >= 0))[0]
    if len(j):
        jj = j[0]
        inv.append(float(rTe[jj] + (rTe[jj + 1] - rTe[jj]) * (-d[jj]) / (d[jj + 1] - d[jj])))
dts = np.diff(t[m])
sortie = {
    'variante': args.variante, 'nom': args.nom, 'reglages': {k: v for k, v in vars(args).items()},
    'erreur_torax': erreur, 'duree_calcul_s': duree, 't_final_atteint_s': float(t[-1]), 'n_pas': int(len(t)),
    'fenetre_debut_s': float(t0), 'pas_median_fenetre_s': float(np.median(dts)) if len(dts) else None,
    'n_crash_fenetre': int(len(icf)), 'n_pas_fenetre': int(m.sum()),
    'fraction_pas_avec_crash': float(crash[m].mean()),
    'periode_mediane_s': float(np.median(periodes)) if len(periodes) else None,
    'periode_min_max_s': [float(periodes.min()), float(periodes.max())] if len(periodes) else None,
    'rayon_inversion_median': float(np.median(inv)) if inv else None,
    'rho_q1_moy': moy(rq1), 'rho_q1_min_max': [float(rq1[m].min()), float(rq1[m].max())],
    'Pfus_MW_moy': moy(Pfus), 'Pohm_MW_moy': moy(Pohm), 'Q_moy': moy(Q),
    'Q_min_max': [float(Q[m].min()), float(Q[m].max())],
    'Te0_keV_moy': moy(Te[:, 0]), 'Te0_keV_min_max': [float(Te[m, 0].min()), float(Te[m, 0].max())],
    'Te_vol_keV_moy': moy(np.asarray(s['T_e_volume_avg'])),
    'q0_moy': moy(q[:, 0]),
}
k_pic = np.where(m)[0][int(np.argmax(Te[m, 0]))]
sortie['profil_Te_au_pic'] = {'t_s': float(t[k_pic]), 'rho': rTe.tolist(), 'Te': Te[k_pic].tolist()}
sortie['profil_Te_moyen'] = (np.sum(Te[m] * poids[:, None], axis=0) / np.sum(poids)).tolist()
# Série allégée (au plus ~4000 points) pour les figures et la relecture.
pas = max(1, len(t) // 4000)
sortie['serie'] = {'t': t[::pas].tolist(), 'crash': crash[::pas].astype(int).tolist(),
                   'Pfus_MW': Pfus[::pas].tolist(), 'Pohm_MW': Pohm[::pas].tolist(), 'Q': Q[::pas].tolist(),
                   'Te0_keV': Te[::pas, 0].tolist(), 'rho_q1': rq1[::pas].tolist(), 's_q1': s_q1[::pas].tolist(),
                   'q0': q[::pas, 0].tolist()}
sortie['temps_crash_fenetre_s'] = t[icf].tolist()[:2000]
json.dump(sortie, open(os.path.join(ICI, f'serie_{args.nom}.json'), 'w'), indent=1, ensure_ascii=False)
print(json.dumps({k: v for k, v in sortie.items() if k not in ('serie', 'temps_crash_fenetre_s', 'profil_Te_au_pic', 'profil_Te_moyen')}, indent=1, ensure_ascii=False))
