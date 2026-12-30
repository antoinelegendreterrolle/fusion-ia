"""A-11x — TGLFNN-UKAEA « multimachine » sur SPARC : les entrées du réseau sont-elles dans son domaine ?

Enveloppe de `../a11u_coeur_bord/cas_u.py` (aucun script existant modifié). On remplace
`TGLFNNukaeaModel.predict` (paquet fusion_surrogates, TORAX 2.0.0) par une version qui, en plus, renvoie
hors de JAX (`jax.debug.callback`) les 13 entrées et les sorties [moyenne, variance] de chaque appel.
Les appels de la fenêtre d'analyse (derniers 25 % des appels) sont moyennés face par face et écrits dans
`entrees_<nom>.npz` ; la série TORAX `serie_<nom>.json` est rangée ici.
Usage : comme `cas_u.py`, avec `--transport tglfnn`. Avec `A11X_BORNER=1`, κ et δ sont plafonnés à 1,5 et 0,2
(bornes publiées) avant l'appel au réseau : test de l'effet de l'extrapolation sur Q.
"""
import os, runpy, shutil, sys

import jax
import jax.numpy as jnp
import numpy as np
from fusion_surrogates.tglfnn_ukaea import tglfnn_ukaea_model as M

ICI = os.path.dirname(os.path.abspath(__file__))
U_DIR = os.path.join(ICI, '..', 'a11u_coeur_bord')
APPELS = []

_predict = M.TGLFNNukaeaModel.predict


BORNER = os.environ.get('A11X_BORNER') == '1'   # test : κ et δ ramenés dans les bornes publiées


def predict(self, inputs):
    if BORNER:  # KAPPA_LOC (colonne 9) <= 1,5 ; DELTA_LOC (colonne 10) <= 0,2 (Zanisi et al. FEC 2025, § 2.1)
        inputs = inputs.at[..., 9].set(jnp.minimum(inputs[..., 9], 1.5))
        inputs = inputs.at[..., 10].set(jnp.minimum(inputs[..., 10], 0.2))
    out = _predict(self, inputs)

    def _cb(x, efe, efi, pfi):
        APPELS.append((np.asarray(x), np.asarray(efe), np.asarray(efi), np.asarray(pfi)))
    jax.debug.callback(_cb, inputs, out['efe_gb'], out['efi_gb'], out['pfi_gb'])
    return out


M.TGLFNNukaeaModel.predict = predict

argv = sys.argv[1:]
nom = argv[argv.index('--nom') + 1]
sys.argv = [os.path.join(U_DIR, 'cas_u.py')] + argv
runpy.run_path(sys.argv[0], run_name='__main__')

shutil.move(os.path.join(U_DIR, f'serie_{nom}.json'), os.path.join(ICI, f'serie_{nom}.json'))
n = len(APPELS)
garde = APPELS[int(0.75 * n):]
x = np.stack([a[0] for a in garde])
res = {'x_moy': x.mean(0), 'x_min': x.min(0), 'x_max': x.max(0), 'n_appels': n, 'n_gardes': len(garde),
       'labels': np.array(M.TGLFNNukaeaModel('multimachine').input_labels)}
for i, k in enumerate(('efe_gb', 'efi_gb', 'pfi_gb')):
    res[k] = np.stack([a[i + 1] for a in garde]).mean(0)
np.savez(os.path.join(ICI, f'entrees_{nom}.npz'), **res)
print('A-11x', nom, 'appels', n, 'gardes', len(garde), 'forme', x.shape)
