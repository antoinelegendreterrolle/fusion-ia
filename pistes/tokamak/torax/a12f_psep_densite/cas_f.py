"""A-12f — Tenue de la H-mode nominale de SPARC en convention P_net (éq. 6 de Delabie et al. 2026), sans hystérésis.

Problème (A-12e) : l'éq. (6) (P_sep/S = 0,030 Bt^0,73 n̄e^1,07 ...) a un exposant de densité 1,07, la loi de Martin de
TORAX 0,717. Un préfacteur constant calé au nominal (1,0169 = éq. 6 / Martin à n̄e 3,443e20, `../a12e_hysteresis/seuils.txt`)
surestime le seuil à la densité d'accès.
Vérification préalable demandée par le DESK : dans TORAX 2.0.0, `P_LH_prefactor` est un `pydantic.PositiveFloat`
(`torax/_src/pedestal_model/config.py` l. 126) : **pas de préfacteur interpolé en temps**. En revanche
`P_LH_hysteresis_factor` est un `UnitIntervalTimeVaryingScalar` (l. 127), appliqué seulement en H-mode (seuil de retour
= P_LH × préfacteur × facteur, `formation/power_scaling_formation_model.py` l. 336 et 371-373).
Montage de cette unité : préfacteur constant 1,0169 (valeur nominale, la plus haute de la montée) et « facteur
d'hystérésis » dépendant du temps h(t) = (n̄e(t)/n̄e,nom)^(1,07 − 0,717) ≤ 1, qui n'est **pas** une hystérésis : il
fait suivre au seuil de retour H → L la densité de l'éq. (6). Il vaut 1 au plateau (aucune hystérésis au nominal).
Limite : le critère d'**accès** (L → H, sans facteur) reste à 1,0169 × Martin, c'est-à-dire surestimé à 2e20 ; l'accès
de l'éq. (6) y est donc plus facile que dans le calcul (vérifié séparément dans le README).
Usage : python -I cas_f.py --nom f19 --p_final 19
"""
import argparse, json, os, sys
import numpy as np

ICI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(ICI, '..', 'a12e_hysteresis'))
import cas_e as E  # noqa: E402

PREF_NOM = 1.0169
EXPO = 1.07 - 0.717

if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('--nom', required=True)
    ap.add_argument('--p_icrf', type=float, default=25.0)
    ap.add_argument('--p_final', type=float, default=19.0)
    ap.add_argument('--t_final', type=float, default=14.0)
    a0 = ap.parse_args()
    a = argparse.Namespace(nom=a0.nom, p_icrf=a0.p_icrf, p_final=a0.p_final, t_montee=3.0, duree_montee=5.0,
                           t_baisse=9.0, largeur=0.5, hysteresis=1.0, t_final=a0.t_final, prefacteur=PREF_NOM,
                           depart_lmode=True)
    E.PREFACTEUR = PREF_NOM
    pt, cfg, ent = E.construire(a)
    rel = ent['densite_relative']
    rel_nom = E.N_NOM / 2.0e20
    h = {t: (r / rel_nom) ** EXPO for t, r in rel.items()}
    cfg['pedestal']['formation_model']['P_LH_hysteresis_factor'] = h
    ent.update({'A12f': {'prefacteur': PREF_NOM, 'facteur_retour_t': h, 'exposant': EXPO}})
    dt, duree, err = E.P.lancer(cfg, diffusion_physique=False)  # comportement avant A-11q
    s = dt['scalars'].dataset
    t = np.asarray(s['time'])
    g = lambda n: np.asarray(s[n], dtype=float) if n in s else E.chercher(dt, n)
    series = {
        't_s': t, 'ne_vol_1e20': g('n_e_volume_avg') / 1e20, 'ne_ligne_1e20': g('n_e_line_avg') / 1e20,
        'P_heat_MW': g('P_heat_total') / 1e6, 'P_LH_martin_MW': g('P_LH_martin') / 1e6, 'Pfus_MW': g('P_fusion') / 1e6,
        'Paux_MW': g('P_aux_total') / 1e6, 'Te_vol_keV': g('T_e_volume_avg'), 'H98': g('H98'), 'Q': g('Q_fusion'),
        'mode': E.chercher(dt, 'confinement_mode'),
    }
    # rapport à l'éq. (6) émulée : P_heat / (1,0169 × Martin × (n̄e/n̄e,nom)^0,353)
    n_nom = series['ne_ligne_1e20'][-1] if abs(rel[max(rel)] - rel_nom) < 1e-12 else np.nan
    series['P_heat_sur_eq6'] = series['P_heat_MW'] / (PREF_NOM * series['P_LH_martin_MW']
                                                      * (series['ne_ligne_1e20'] / n_nom) ** EXPO)
    series['P_heat_sur_acces'] = series['P_heat_MW'] / (PREF_NOM * series['P_LH_martin_MW'])
    idx = sorted(set(np.searchsorted(t, np.arange(0, a.t_final + 1e-9, 0.5)).clip(0, len(t) - 1)))
    lignes = [{k: (float(v[i]) if v is not None and np.ndim(v) else None) for k, v in series.items()} for i in idx]
    out = {'nom': a.nom, 'entrees': ent, 'erreur_torax': err, 'duree_calcul_s': duree, 'n_pas': len(t),
           'echantillons_0_5s': lignes}
    json.dump(out, open(os.path.join(ICI, a.nom + '.json'), 'w'), indent=1, ensure_ascii=False, default=str)
    print(f"{a.nom} : erreur « {err} », {duree:.0f} s, {len(t)} pas")
    cols = ['t_s', 'ne_ligne_1e20', 'P_heat_MW', 'P_LH_martin_MW', 'P_heat_sur_eq6', 'P_heat_sur_acces', 'Paux_MW',
            'Pfus_MW', 'Te_vol_keV', 'H98', 'Q', 'mode']
    print(' | '.join(cols))
    for l in lignes:
        print(' | '.join('—' if l[c] is None else f"{l[c]:.3f}" for c in cols))
