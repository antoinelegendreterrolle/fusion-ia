"""A-12e : copie de ../a12d_transition_lh/cas_transition.py avec un prefacteur de seuil choisi (--prefacteur),
pour appliquer au plateau nominal les lois metal-wall TC-26 de Delabie et al. 2026 (voir seuils.py, README).
Sorties dans ce dossier.

Texte d'origine (A-12d) :
A-12d — Transition L–H dynamique de SPARC dans TORAX 2.0.0 (provisoire).

Question (DESK) : une H-mode installée à ⟨n⟩_vol ≈ 2e20 (accès de Hughes 2025, ~60 % de la densité nominale) tient-elle
pendant la montée de densité jusqu'à la densité nominale (⟨n⟩_vol 3,19e20), alors qu'au nominal P_net/P_LH ≈ 0,75
(A-12c) est sous le facteur d'hystérésis 0,8 ?
Point de départ : le cas L-mode de A-12b (`../a12b_acces_lmode/cas_lmode.construire_lmode`, entrées de
Rodriguez-Fernandez 2020, dents de scie, QLKNN jusqu'à ρ 0,9 puis χ 1 m²/s), auquel on ajoute :
  - piédestal `set_T_top_n_top` de A-11c (ρ_top 0,94, T_top 4,29 keV, n_top = 2,87e20 × densité relative), en mode
    « internal_boundary_condition », transition linéaire sur `--largeur` s ;
  - formation `martin_scaling` de TORAX, départ en L-mode, hystérésis 0,8 (DESK). NB : la loi de TORAX
    (`torax/_src/physics/scaling_laws.py`) contient déjà le facteur isotopique 2/A_eff (= 0,8 en D-T) et prend la
    densité **ligne** ; le critère de Hughes 2025 (A-12c) prend la densité **volumique**. Choix de cette unité :
    P_LH_prefactor = (⟨n⟩_vol / n̄)^0,717 = (1/1,0811)^0,717 = 0,9456 (rapport de A-12b, `l_n2_p25_q0.9_chi1.json`),
    pas 0,8 (qui compterait deux fois l'isotope). La formation compare P_heat = chauffage − puits (rayonnement compris,
    sans dW/dt) = P_net de Hughes 2025 ;
  - densité prescrite dépendant du temps : ⟨n⟩_vol 2,0e20 jusqu'à `--t_montee`, rampe linéaire jusqu'à 3,19e20 en
    `--duree_montee` s, puis plateau ;
  - P_ICRF : `--p_icrf` jusqu'à `--t_baisse`, puis rampe de 1 s vers `--p_final`.
Départ : par défaut, profils Te, Ti finaux d'un pré-calcul L-mode stationnaire de A-12b (6 s) ; `--depart_brut`
garde les profils H-mode de A-11c (premier essai : transition dès t = 0, `c25_brut.txt`).
Code du mode (TORAX) : 0 L, 1 H, 2 transition vers H, 3 transition vers L.
Usage : python -I cas_transition.py --nom c25 --p_icrf 25 --p_final 25
"""
import argparse, json, os, sys
import numpy as np

ICI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(ICI, '..', 'a12b_acces_lmode'))
sys.path.insert(0, os.path.join(ICI, '..', 'a12d_transition_lh'))
import cas_lmode as L  # noqa: E402

P = L.P
N_NOM = L.N_VOL_NOMINAL          # 3,188e20 (A-12c)
N_TOP_NOM = 2.8691980688001735e20  # A-11c, sparc_rf2020_scie.json
T_TOP = 4.2867767319758565       # idem
PREFACTEUR = (1 / 1.0811) ** 0.717


def profils_lmode(p_icrf):
    """Pré-calcul : L-mode stationnaire de A-12b (⟨n⟩_vol 2,0e20, 6 s) ; renvoie ses profils finaux de Te, Ti."""
    _, cfg0, _ = L.construire_lmode(2.0, p_icrf, 0.9, 1.0, 6.0)
    dt0, _, err0 = P.lancer(cfg0, diffusion_physique=False)  # comportement avant A-11q
    p = dt0['profiles'].dataset
    out = {}
    for var in ('T_e', 'T_i'):
        r = np.asarray(p[var].coords[[c for c in p[var].coords if c.startswith('rho')][0]])
        out[var] = dict(zip(r.tolist(), np.asarray(p[var].isel(time=-1)).tolist()))
    s0 = dt0['scalars'].dataset
    out['Pfus_MW'] = float(np.asarray(s0['P_fusion'])[-1]) / 1e6
    out['Te_vol_keV'] = float(np.asarray(s0['T_e_volume_avg'])[-1])
    out['erreur'] = str(err0)
    return out


def construire(a):
    pt, cfg, ent = L.construire_lmode(2.0, a.p_icrf, 0.9, 1.0, a.t_final)
    if a.depart_lmode:
        pl = profils_lmode(a.p_icrf)
        cfg['profile_conditions']['T_e'] = {0.0: pl['T_e']}
        cfg['profile_conditions']['T_i'] = {0.0: pl['T_i']}
        ent['precalcul_lmode'] = {k: v for k, v in pl.items() if k not in ('T_e', 'T_i')}
    pc = cfg['profile_conditions']
    base = pc['n_e'][0.0]                      # profil déjà à <n>_vol 2,0e20
    bc = pc['n_e_right_bc']
    t1, t2 = a.t_montee, a.t_montee + a.duree_montee
    temps = sorted({0.0, t1, t2, a.t_final})
    rel = {t: (1.0 if t <= t1 else (N_NOM / 2.0e20 if t >= t2 else 1 + (N_NOM / 2.0e20 - 1) * (t - t1) / (t2 - t1)))
           for t in temps}
    pc['n_e'] = {t: {k: v * rel[t] for k, v in base.items()} for t in temps}
    pc['n_e_right_bc'] = {t: bc * rel[t] for t in temps}
    f2 = 2.0e20 / N_NOM
    cfg['pedestal'] = {
        'structure_model': {'model_name': 'set_T_top_n_top', 'T_e_top': T_TOP, 'T_i_top': T_TOP,
                            'n_e_top': {t: N_TOP_NOM * f2 * rel[t] for t in temps}, 'rho_norm_top': 0.94},
        'mode': 'internal_boundary_condition',
        'transition_time_width': a.largeur,
        'formation_model': {'model_name': 'martin_scaling', 'P_LH_prefactor': PREFACTEUR,
                            'P_LH_hysteresis_factor': a.hysteresis, 'initial_confinement_mode': 'l_mode'},
    }
    tb = a.t_baisse
    cfg['sources']['generic_heat']['P_total'] = ({0.0: a.p_icrf * 1e6, tb: a.p_icrf * 1e6, tb + 1: a.p_final * 1e6}
                                                 if a.p_final != a.p_icrf else a.p_icrf * 1e6)
    cfg['time_step_calculator']['t_final'] = a.t_final
    ent.update({'A12d': vars(a), 'P_LH_prefactor': PREFACTEUR, 'densite_relative': rel})
    return pt, cfg, ent


def chercher(dt, nom):
    for noeud in dt.subtree:
        if nom in noeud.dataset:
            return np.asarray(noeud.dataset[nom])
    return None


if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('--nom', required=True)
    ap.add_argument('--p_icrf', type=float, default=25.0)
    ap.add_argument('--p_final', type=float, default=25.0)
    ap.add_argument('--t_montee', type=float, default=3.0)
    ap.add_argument('--duree_montee', type=float, default=5.0)
    ap.add_argument('--t_baisse', type=float, default=9.0)
    ap.add_argument('--largeur', type=float, default=0.5)
    ap.add_argument('--hysteresis', type=float, default=0.8)
    ap.add_argument('--t_final', type=float, default=14.0)
    ap.add_argument('--prefacteur', type=float, default=PREFACTEUR)
    ap.add_argument('--depart_brut', dest='depart_lmode', action='store_false',
                    help='départ des profils H-mode de A-11c (premier essai), au lieu de la L-mode stationnaire de A-12b')
    a = ap.parse_args()
    PREFACTEUR = a.prefacteur
    pt, cfg, ent = construire(a)
    dt, duree, err = P.lancer(cfg, diffusion_physique=False)  # comportement avant A-11q
    s = dt['scalars'].dataset
    t = np.asarray(s['time'])
    g = lambda n: np.asarray(s[n], dtype=float) if n in s else chercher(dt, n)
    mode = chercher(dt, 'confinement_mode')
    series = {
        't_s': t, 'ne_vol_1e20': g('n_e_volume_avg') / 1e20, 'ne_ligne_1e20': g('n_e_line_avg') / 1e20,
        'P_heat_MW': g('P_heat_total') / 1e6, 'P_LH_martin_MW': g('P_LH_martin') / 1e6,
        'P_LH_martin_min_MW': g('P_LH_martin_min') / 1e6, 'Pfus_MW': g('P_fusion') / 1e6,
        'Palpha_MW': g('P_alpha_total') / 1e6, 'Paux_MW': g('P_aux_total') / 1e6, 'Pohm_MW': g('P_ohmic_e') / 1e6,
        'Te_vol_keV': g('T_e_volume_avg'), 'H98': g('H98'), 'Q': g('Q_fusion'),
        'mode': mode,
    }
    # P_heat comparé au seuil de la formation (préfacteur compris)
    series['P_heat_sur_PLH_formation'] = series['P_heat_MW'] / (PREFACTEUR * series['P_LH_martin_MW'])
    idx = sorted(set(np.searchsorted(t, np.arange(0, a.t_final + 1e-9, 0.5)).clip(0, len(t) - 1)))
    lignes = []
    for i in idx:
        m = series['mode'][i] if series['mode'] is not None else None
        lignes.append({k: (float(v[i]) if v is not None and np.ndim(v) else None) for k, v in series.items()})
    out = {'nom': a.nom, 'entrees': ent, 'erreur_torax': err, 'duree_calcul_s': duree, 'n_pas': len(t),
           'echantillons_0_5s': lignes}
    json.dump(out, open(os.path.join(ICI, a.nom + '.json'), 'w'), indent=1, ensure_ascii=False, default=str)
    print(f"{a.nom} : erreur « {err} », {duree:.0f} s, {len(t)} pas")
    cols = ['t_s', 'ne_vol_1e20', 'P_heat_MW', 'P_LH_martin_MW', 'P_heat_sur_PLH_formation', 'Paux_MW', 'Palpha_MW',
            'Pfus_MW', 'Te_vol_keV', 'H98', 'mode']
    print(' | '.join(cols))
    for l in lignes:
        print(' | '.join('—' if l[c] is None else f"{l[c]:.3f}" for c in cols))
