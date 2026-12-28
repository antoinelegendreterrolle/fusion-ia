"""A-12 — Marge L–H de SPARC dans la passerelle TORAX (cas A-11c, provisoire).

Reprend `a11c_sparc_rf2020/cas_rf2020.py` (entrées de Rodriguez-Fernandez 2020, dents de scie)
en changeant seulement P_ICRF, et calcule la puissance qui traverse la séparatrice :
  P_loss = P_ICRF + P_ohm + P_alpha                (définition du seuil de Martin 2008, dW/dt ≈ 0)
  P_sep  = P_loss − P_rad (impuretés + bremsstrahlung + cyclotron, tout le volume TORAX)
et les compare :
  - au seuil EPFL (De Lucca et al., arXiv 2605.00624, éq. 8 évaluée sur la branche haute densité :
    P_LH(n) = P_min (n_bord / n_min)^(21/20), P_min et n_min de `seuils_epfl.py`) ;
  - au seuil ITPA de Martin 2008, éq. (1) de l'article (n ligne, B0, surface S), ×1 (deutérium)
    et ×2/2,5 (correction isotopique en 1/M de Delabie 2026 citée par l'article, appliquée au DT).
S = <|∇V|> à la séparatrice (g0 de TORAX au dernier nœud de face).
Usage : python -I cas_marge.py --variante scie --p_icrf 25
"""
import argparse, json, os, sys
import numpy as np

ICI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(ICI, '..', 'a11c_sparc_rf2020'))
sys.path.insert(0, ICI)
import cas_rf2020 as C  # noqa: E402
import seuils_epfl as E  # noqa: E402

P = C.P


def surface_sep(dt):
    for noeud in dt.subtree:
        g = noeud.dataset
        for nom in ('g0_face', 'g0'):
            if nom in g:
                x = np.asarray(g[nom]); x = x[-1] if x.ndim > 1 else x
                return float(x[-1]), f'{noeud.path}/{nom}'
    return None, None


def calculer(variante, p_icrf, t_final=8.0):
    pt, cfg, entrees = C.construire(variante, t_final)
    cfg['sources']['generic_heat']['P_total'] = p_icrf * 1e6
    entrees['P_ICRF_MW'] = p_icrf
    dt, duree, erreur = P.lancer(cfg, diffusion_physique=False)  # comportement avant A-11q
    res = P.bilan(dt, pt)
    S, nomS = surface_sep(dt)
    d = json.load(open(os.path.join(C.ICI, 'rf2020_courbes.json')))
    rn, yn = C.courbe(d, 'ne')
    n95 = float(np.interp(0.95, rn, yn)) * 1e20
    Prad = res['Prad_imp_MW'] + res['Pbrems_MW'] + res['Pcyclo_MW']
    Ploss = p_icrf + res['Pohm_MW'] + res['Palpha_MW']
    Psep = Ploss - Prad
    s = E.MACHINES['SPARC']
    Pmin = E.p_min(s['Ip'], s['B'], s['a'], s['R']) / 1e6
    nmin = E.n_min(s['Ip'], s['B'], s['a'])
    P_epfl = Pmin * (n95 / nmin) ** (21 / 20) if n95 > nmin else Pmin
    B0 = 12.2
    P_martin = 0.0488 * (res['ne_ligne_m3'] / 1e20) ** 0.717 * B0 ** 0.803 * S ** 0.941 if S else None
    out = {'variante': variante, 'P_ICRF_MW': p_icrf, 'erreur_torax': erreur, 'duree_calcul_s': duree,
           'Pfus_MW': res['Pfus_MW'], 'Pfus_MW_moy2': res['Pfus_MW_moy2'], 'Palpha_MW': res['Palpha_MW'],
           'Pohm_MW': res['Pohm_MW'], 'Prad_total_MW': Prad, 'Q': res['Pfus_MW'] / (p_icrf + res['Pohm_MW']),
           'H98': res['H98'], 'Te_vol_keV': res['Te_vol_keV'], 'beta_N': res['beta_N'],
           'variation_W_dernier_10pc': res['variation_W_dernier_10pc'],
           'ne_ligne_m3': res['ne_ligne_m3'], 'ne_rho095_m3': n95, 'S_sep_m2': S, 'S_source': nomS,
           'P_loss_MW': Ploss, 'P_sep_MW': Psep,
           'P_min_EPFL_MW': Pmin, 'n_min_EPFL_m3': nmin, 'P_LH_EPFL_n95_MW': P_epfl,
           'P_LH_Martin_D_MW': P_martin, 'P_LH_Martin_DT_MW': P_martin * 2 / 2.5 if P_martin else None}
    out['P_sep_sur_P_LH_EPFL'] = Psep / P_epfl
    out['P_sep_sur_P_min_EPFL'] = Psep / Pmin
    if P_martin:
        out['P_loss_sur_Martin_D'] = Ploss / P_martin
        out['P_loss_sur_Martin_DT'] = Ploss / (P_martin * 0.8)
    return out


if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('--variante', default='scie', choices=['scie', 'scie_ttop23', 'scie_ttop12'])
    ap.add_argument('--p_icrf', type=float, default=11.0)
    a = ap.parse_args()
    out = calculer(a.variante, a.p_icrf)
    json.dump(out, open(os.path.join(ICI, f'm_{a.variante}_p{a.p_icrf:g}.json'), 'w'), indent=1)
    print(json.dumps(out, indent=1))
