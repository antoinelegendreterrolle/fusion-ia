"""A-11x — analyse : entrées de TGLFNN-UKAEA « multimachine » 3.2.1 sur SPARC face aux bornes d'entraînement.

Lit `entrees_x12_tglfnn_f100.npz` et `entrees_x13_tglfnn_f050.npz` (produits par `cas_x.py`), les poids
et les points de référence du paquet `tglfnn_ukaea` 0.3.0. Écrit `analyse.txt`.
Lancer : ../../../../.venv-torax/bin/python -I analyse.py > analyse.txt
"""
import os
import numpy as np
import jax.numpy as jnp
import tglfnn_ukaea
from fusion_surrogates.tglfnn_ukaea import tglfnn_ukaea_model as M

ICI = os.path.dirname(os.path.abspath(__file__))
W = tglfnn_ukaea.load('multimachine')
R = tglfnn_ukaea.load_reference('multimachine')
LAB = [str(s) for s in W['input_labels']]
MU, SD = W['input_mean'][0], W['input_std'][0]
RHO_F = np.linspace(0, 1, 26)                 # faces TORAX (25 mailles)
SEL = (RHO_F >= 0.15) & (RHO_F <= 0.94)       # plage du modèle de transport (rho_min 0,15, rho_max 0,94)

# Bornes publiées. P = Zanisi et al., FEC 2025 (IAEA-CN-392, ID 13368), § 2.1 p. 3 ;
# V = van de Plassche et al., Phys. Plasmas 27, 022310 (2020), tableau I (repris « mêmes dimensions et
# plages » par P), gradients R/L convertis en a/L avec RMAJ_LOC = R/a = 3 (P, § 2.1).
PUBLIE = {
    'RMIN_LOC': (0.0, 1.0, 'P'), 'DRMAJDX_LOC': (-0.3, 0.0, 'P'), 'KAPPA_LOC': (1.2, 1.5, 'P'),
    'DELTA_LOC': (-0.2, 0.2, 'P'), 'VEXB_SHEAR': (-0.2, 0.2, 'P'),
    'Q_LOC': (0.66, 15.0, 'V'), 'SHAT': (-1.0, 5.0, 'V*'), 'TAUS_2': (0.25, 2.5, 'V'), 'ZEFF': (1.0, 3.0, 'V'),
    'RLTS_1': (0.0, 14 / 3, 'V/3'), 'RLTS_2': (0.0, 14 / 3, 'V/3'), 'RLNS_1': (-5 / 3, 6 / 3, 'V/3'),
}
# Bornes « uniformes équivalentes » des normalisations du réseau : mu +- sqrt(3) sigma.
UNIF = {l: (MU[i] - 3 ** .5 * SD[i], MU[i] + 3 ** .5 * SD[i]) for i, l in enumerate(LAB)}
REFMIN, REFMAX = R['inputs'].min(0), R['inputs'].max(0)

modele = M.TGLFNNukaeaModel('multimachine')


def ecart_rel(x):
    p = modele.predict(jnp.asarray(x))
    out = {}
    for k in ('efe_gb', 'efi_gb'):
        m, v = np.asarray(p[k][..., 0]), np.asarray(p[k][..., 1])
        out[k] = (m, np.sqrt(v) / np.maximum(np.abs(m), 1e-3))
    return out


print('A-11x — TGLFNN-UKAEA multimachine', str(W['version']), str(W['model_name']), 'sur SPARC (géométrie publiée)')
print(f'Faces gardées : rho {RHO_F[SEL].min():.2f}-{RHO_F[SEL].max():.2f} ({SEL.sum()} faces)\n')
print('§ 1. Bornes (publiées / uniforme équivalente mu±√3σ des normalisations / enveloppe des 64 points de référence)')
for i, l in enumerate(LAB):
    b = PUBLIE.get(l)
    pub = f'[{b[0]:7.3g}, {b[1]:7.3g}] {b[2]:4s}' if b else '        (non publiée)     '
    print(f'  {l:12s} publié {pub}  unif [{UNIF[l][0]:7.3g}, {UNIF[l][1]:7.3g}]  réf [{REFMIN[i]:7.3g}, {REFMAX[i]:7.3g}]')

ref = ecart_rel(R['inputs'])
print('\n  Points de référence (dans le domaine) : sigma/|moyenne| médian efi', f'{np.median(ref["efi_gb"][1]):.3f}',
      'efe', f'{np.median(ref["efe_gb"][1]):.3f}', '; pour |efi| > 1 GB :',
      f'{np.median(ref["efi_gb"][1][np.abs(ref["efi_gb"][0]) > 1]):.3f}')

for nom, titre in (('x12_tglfnn_f100', 'point EPED'), ('x13_tglfnn_f050', 'T_ped/2')):
    d = np.load(os.path.join(ICI, f'entrees_{nom}.npz'))
    x = d['x_moy'][SEL]; rho = RHO_F[SEL]
    print(f'\n§ 2. {nom} ({titre}) : {d["n_appels"]} appels, {d["n_gardes"]} gardés (derniers 25 %)')
    print('  rho   ' + ' '.join(f'{l[:9]:>9s}' for l in LAB))
    for j in range(len(rho)):
        print(f'  {rho[j]:.2f}  ' + ' '.join(f'{x[j, i]:9.3g}' for i in range(len(LAB))))
    print('  Fraction des faces hors bornes (publiées | uniformes) :')
    hors_pub = np.zeros(len(rho), bool); hors_unif = np.zeros(len(rho), bool)
    for i, l in enumerate(LAB):
        lo, hi = UNIF[l]; hu = (x[:, i] < lo) | (x[:, i] > hi); hors_unif |= hu
        if l in PUBLIE:
            hp = (x[:, i] < PUBLIE[l][0]) | (x[:, i] > PUBLIE[l][1])
            if not PUBLIE[l][2].startswith('V/3'):   # gradients : conversion ambiguë, non comptés
                hors_pub |= hp
            sp = f'{hp.mean():5.0%}'
        else:
            sp = '   - '
        print(f'    {l:12s} {sp} | {hu.mean():5.0%}   (min {x[:, i].min():.3g}, max {x[:, i].max():.3g})')
    print(f'  Au moins une entrée hors bornes publiées (hors gradients) : {hors_pub.mean():.0%} '
          f'({hors_pub.sum()}/{len(rho)}) ; hors bornes uniformes : {hors_unif.mean():.0%} ({hors_unif.sum()}/{len(rho)})')
    z = np.abs((x - MU) / SD)
    print('  |z| max par face (écart normalisé du réseau) : ' + ' '.join(f'{v:.1f}' for v in z.max(1)))
    print('  entrée qui le porte : ' + ' '.join(LAB[k][:5] for k in z.argmax(1)))
    e = ecart_rel(x)
    print('  sigma/|moyenne| efi par face : ' + ' '.join(f'{v:.2f}' for v in e['efi_gb'][1]))
    print('  sigma/|moyenne| efe par face : ' + ' '.join(f'{v:.2f}' for v in e['efe_gb'][1]))
    print('  efi moyen (GB) par face : ' + ' '.join(f'{v:.2g}' for v in e['efi_gb'][0]))
    gros = np.abs(e['efi_gb'][0]) > 1
    print(f'  médianes efi {np.median(e["efi_gb"][1]):.3f}, efe {np.median(e["efe_gb"][1]):.3f} ; '
          f'efi pour |efi| > 1 GB : {np.median(e["efi_gb"][1][gros]) if gros.any() else float("nan"):.3f} ({gros.sum()} faces)')
    # Sensibilité : ramener kappa et delta dans les bornes publiées change-t-il les flux ?
    xc = x.copy()
    for l in ('KAPPA_LOC', 'DELTA_LOC'):
        i = LAB.index(l); xc[:, i] = np.clip(xc[:, i], PUBLIE[l][0], PUBLIE[l][1])
    ec = ecart_rel(xc)
    r = ec['efi_gb'][0] / e['efi_gb'][0]
    print('  efi(κ, δ ramenés aux bornes)/efi : ' + ' '.join(f'{v:.2f}' for v in r))

import json
print('\n§ 3. Effet de l\'extrapolation en κ et δ sur Q (κ ≤ 1,5, δ ≤ 0,2 avant le réseau ; `A11X_BORNER=1`)')
Q = {}
for nom in ('x12_tglfnn_f100', 'x13_tglfnn_f050', 'x14_tglfnn_f100_borne', 'x15_tglfnn_f050_borne'):
    Q[nom] = json.load(open(os.path.join(ICI, f'serie_{nom}.json')))['Q_moy']
U = {k: json.load(open(os.path.join(ICI, '..', 'a11u_coeur_bord', f'serie_{k}.json')))['Q_moy']
     for k in ('u12_tglfnn_f100', 'u13_tglfnn_f050')}
print(f'  contrôle : x12 Q {Q["x12_tglfnn_f100"]!r} contre u12 {U["u12_tglfnn_f100"]!r} '
      f'(écart relatif {Q["x12_tglfnn_f100"] / U["u12_tglfnn_f100"] - 1:.1e}) ; '
      f'x13 {Q["x13_tglfnn_f050"]!r} contre u13 {U["u13_tglfnn_f050"]!r}')
PUB_EPED, PUB_DEMI = 9.047, 3.063   # Rodriguez-Fernandez et al. 2020, fig. 6(c) (valeurs lues par A-11c)
for tag, a, b in (('tel quel', 'x12_tglfnn_f100', 'x13_tglfnn_f050'),
                  ('κ, δ bornés', 'x14_tglfnn_f100_borne', 'x15_tglfnn_f050_borne')):
    print(f'  {tag:12s} Q(EPED) {Q[a]:.3f} ({Q[a] / PUB_EPED - 1:+.1%}) ; Q(1/2) {Q[b]:.3f} '
          f'({Q[b] / PUB_DEMI - 1:+.1%}) ; rapport {Q[b] / Q[a]:.3f} (publié {PUB_DEMI / PUB_EPED:.3f})')
