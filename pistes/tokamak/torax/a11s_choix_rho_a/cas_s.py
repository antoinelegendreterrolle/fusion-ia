"""A-11s — Copie de `../a11r_seuil_decrochage/cas_r.py` + option `--depart` (test d'hystérésis) ; sorties `s_*.json`.

`--depart FICHIER.json` : T_e et T_i initiaux pris dans `profil_final` d'un calcul précédent (sortie xarray de TORAX :
ρ 0, centres des 25 cellules (k + 1/2)/25, ρ 1), au lieu des profils PROCESS. Le reste est inchangé.

Docstring de cas_r.py :
A-11r — Seuil du décrochage dans l'« état bas » à αn 0,5 (copie de `../a11q_diffusion_defaut/cas_q.py`).

Seuls changements : option `--rho_a` (début du raccord de lissage de la densité, défaut de la passerelle 0,75),
capture des entrées et sorties de QLKNN au dernier appel (même technique que `../a11m_lissage_defaut/cas_m.py`,
code de TORAX non modifié), sorties `r_*.json` dans ce dossier.

Docstring de cas_q.py :
A-11q — Diffusion du courant physique par défaut dans la passerelle (dents de scie actives).

Configuration de `../a11m_lissage_defaut/cas_m.py` (machine de 400 MWe, base `large_tokamak_rr10_IN.DAT`, densité
lissée par défaut si αn < 1, dents de scie « simple », rayonnement piloté f = fraction PROCESS − 0,203), sans la
capture QLKNN ; seul changement : `P.lancer(cfg)` avec son nouveau défaut (facteur 200 jusqu'à 50 s, puis 1,
`../a11_passerelle/passerelle.py`, `diffusion_physique_si_scie`). Statistiques sur la fenêtre [--fenetre, t_final]
comme `../a11p_audit_facteur200/cas_p.py` (défaut 75 s).
Contrôle : `--campagne 043_hfact_branche_basse --nom m_c077` doit redonner `../a11p_audit_facteur200/p_m_c077_bascule50.json`.
Usage : python -I cas_q.py --campagne 062_piquage_coherence --nom an05_c077 --alphan 0.5
"""
import argparse, json, os, sys
import numpy as np

ICI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(ICI, '..', 'a11_passerelle'))
import passerelle as P  # noqa: E402
import jax  # noqa: E402
from torax._src.transport_model import qlknn_model_wrapper as QW  # noqa: E402

CAPTURE = {}
_predict = QW.QLKNNModelWrapper.predict


def _predict_capture(self, inputs):
    out = _predict(self, inputs)
    noms = list(self.inputs_and_ranges.keys())

    def ranger(x, o):
        CAPTURE['entrees'] = {n: np.asarray(x)[:, k].tolist() for k, n in enumerate(noms)}
        CAPTURE['sorties'] = {k: np.asarray(v).squeeze().tolist() for k, v in o.items()}
        CAPTURE['n_appels'] = CAPTURE.get('n_appels', 0) + 1
    jax.debug.callback(ranger, inputs, out)
    return out


QW.QLKNNModelWrapper.predict = _predict_capture

ap = argparse.ArgumentParser()
ap.add_argument('--campagne', default='043_hfact_branche_basse')
ap.add_argument('--nom', required=True)
ap.add_argument('--alphan', type=float, default=None, help='piquage de densité prescrit (sinon celui de la base)')
ap.add_argument('--t_final', type=float, default=100.0)
ap.add_argument('--fenetre', type=float, default=75.0)
ap.add_argument('--rho_a', type=float, default=P.LISSAGE_RHO_A_A11M, help='début du raccord de lissage de la densité')
ap.add_argument('--decalage', type=float, default=0.203, help='f_imp = fraction rayonnée PROCESS − décalage (A-11g : 0,283)')
ap.add_argument('--depart', default=None, help='JSON dont profil_final donne T_e/T_i initiaux')
args = ap.parse_args()

pt = P.lire_point(args.campagne, args.nom)
base = P.lire_in_dat(os.path.join(P.PISTE, 'references', 'large_tokamak_rr10_IN.DAT'))
if args.alphan is not None:
    base['alphan'] = args.alphan
cfg, entrees = P.construire(pt, base, args.t_final, lissage_rho_a=args.rho_a)
if args.depart:
    pf = json.load(open(args.depart))['profil_final']
    nc = len(pf['T_e']) - 2  # sortie xarray de TORAX : 0, centres des cellules, 1
    rc = [0.0] + [(k + 0.5) / nc for k in range(nc)] + [1.0]
    for v in ('T_e', 'T_i'):
        cfg['profile_conditions'][v] = {0.0: dict(zip(rc, pf[v]))}
cfg['mhd'] = {'sawtooth': {'trigger_model': {'model_name': 'simple'},
                           'redistribution_model': {'model_name': 'simple'}}}
chauff = pt['Palpha_MW'] + pt['Pinj_MW'] + pt['Pohm_MW']
f = max(pt['Prad_MW'] / chauff - args.decalage, 0.0)
cfg['sources']['impurity_radiation'] = {'model_name': 'P_in_scaled_flat_profile', 'fraction_P_heating': f}
dt_, duree, erreur = P.lancer(cfg)  # défaut A-11q
s = dt_['scalars'].dataset
p = dt_['profiles'].dataset
t = np.asarray(s['time'])
crash = np.r_[False, np.diff(t) < 1e-4]
i = int(np.searchsorted(t, args.fenetre))
poids = np.diff(t[i - 1:]) if i > 0 else np.diff(np.r_[t[0], t])


def st(x):
    x = np.asarray(x)[i:]
    return {'moy': float(np.sum(x * poids) / np.sum(poids)), 'min': float(x.min()), 'max': float(x.max())}


ic = np.where(crash)[0]
per = np.diff(t[ic[t[ic] >= args.fenetre]])
W = np.asarray(s['W_thermal_total'])
res = {
    'process': {'campagne': args.campagne, 'nom': args.nom, 'H': pt['H'], 'Pfus_MW': pt['Pfus_MW'], 'R0_m': pt['R0_m'],
                'alphan': base['alphan'], 'f_imp': f, 'densite_lissee_rho_a': entrees.get('densite_lissee_rho_a')},
    'facteur_diffusion_courant': cfg['numerics']['current_diffusion_time_reduction_factor'],
    'reglages': vars(args), 'erreur_torax': erreur, 'duree_calcul_s': duree, 't_final_atteint_s': float(t[-1]),
    'n_pas': int(len(t)), 'n_crash_fenetre': int(len(per) + 1 if len(ic[t[ic] >= args.fenetre]) else 0),
    'periode_mediane_s': float(np.median(per)) if len(per) else None,
    'Pfus_MW': st(np.asarray(s['P_fusion']) / 1e6), 'H98': st(s['H98']), 'Te_vol_keV': st(s['T_e_volume_avg']),
    'Te0_keV': st(np.asarray(p['T_e'])[:, 0]), 'q0': st(np.asarray(p['q'])[:, 0]), 'ne_vol_m3': st(s['n_e_volume_avg']),
    'amplitude_W_fenetre': float((W[i:].max() - W[i:].min()) / np.mean(W[i:])),
}
res['ecart_torax_process'] = res['Pfus_MW']['moy'] / pt['Pfus_MW'] - 1
res['qlknn_final'] = CAPTURE
res['profil_final'] = {v: np.asarray(p[v].isel(time=-1)).tolist() for v in ('T_e', 'T_i', 'n_e')}
for v in ('chi_turb_i', 'chi_turb_e'):
    if v in p:
        res['profil_final'][v] = np.asarray(p[v].isel(time=-1)).tolist()
suffixe = '_dep' + os.path.basename(args.depart).replace('.json', '') if args.depart else ''
nom = f's_{args.nom}_an{base["alphan"]:.2f}_ra{args.rho_a:.4f}{suffixe}.json'
json.dump(res, open(os.path.join(ICI, nom), 'w'), indent=1, ensure_ascii=False)
print(json.dumps(res, indent=1, ensure_ascii=False))
