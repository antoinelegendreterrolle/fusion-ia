"""A-02f — SPARC : H98 qui redonne Pfus 140 MW avec ne et ni piqués différemment (1,43 / 1,33), par TORAX 2.0.0.

Second outil face au modèle à la main de A-02d (`../../calculs/a02d_convention_popcon/conventions_q.py`, H98 1,100).
Ce que TORAX apporte d'indépendant : sa géométrie (volume, surface, densité ligne sur ses propres grilles), sa
réactivité D-T, son bremsstrahlung, son contenu en ions (quasi-neutralité) et sa loi IPB98(y,2)
(`torax/_src/physics/scaling_laws.py` : 0,0562, Ip^0,93, B^0,15, n̄^0,41, P^-0,69, R^1,97, ε^0,58, κ_a^0,78, M^0,19).
Ce qui est repris du modèle à la main (pour comparer la même question) :
- entrées du mémo arXiv:2311.05016 (tableau p. 4) : R0 1,85 m, ε 0,3081, κ_a 1,75, B0 12,2 T, Ip 8,7 MA,
  ⟨ne⟩ 3,1e20, n_DT/ne 0,85, Zeff ≈ 1,5, ν_T 2,5 (pic/moyenne), ν_ne 1,43, ν_ni 1,33, profils paraboliques
  (1 - ρ²)^(ν - 1), P_RF 11,1 MW et P_ohm 1,7 MW fixés, P_rad = 2,25 × bremsstrahlung ;
- convention « cohérente » : W intégré sur les profils (W_thermal_total de TORAX), densité ligne dans IPB98.
Choix de cette unité :
- géométrie circulaire de TORAX avec correction d'élongation (κ 1,75 à la séparatrice) ;
- ions : D-T (profil n_DT = 0,85 ⟨ne⟩ ν_ni (1-ρ²)^(ν_ni-1)) + béryllium (Z 4) par quasi-neutralité, ce qui donne
  Zeff ≈ 1,45 et ⟨n_ions⟩ ≈ 2,75e20 (mémo : 1,5 et 2,7e20) ; le rapport n_DT/ne est imposé par un profil de Zeff ;
  là où il dépasserait 1 (ρ > 0,95 pour ν_ne ≠ ν_ni), il est plafonné à 0,99 (part du volume ≈ 10 %, T < 3 % du pic) ;
- aucune équation de transport résolue (evolve_* = False) : les profils sont prescrits ; la température est balayée
  dans le temps (un pas = un point), puis le H98 requis est recalculé hors de TORAX :
  H98 = (W / P_loss) / τ98(P_loss), avec τ98(P) = τ98_T × (P / P_loss,T)^-0,69, où τ98_T = tau_E / H98 et
  P_loss,T = W / tau_E sont lus dans les sorties de TORAX (même loi, même géométrie, seul P change) ;
  P_loss = f P_α + P_RF + P_ohm - P_rad (convention P_in - P_rad de Creely 2020, celle du « 1,100 »)
  et P_loss = f P_α + P_RF + P_ohm (convention P_in de la base d'IPB98, A-02g, celle du « 0,985 »).
- calage f : comme dans A-02d, la fusion est multipliée par f pour que le point publié (⟨T⟩ 7,3 keV, piquages
  publiés) donne 140 MW ; on donne aussi le résultat sans calage (f = 1).
Lancer : .venv-torax/bin/python -I pistes/tokamak/torax/a02f_piquages_distincts/calcul.py > .../calcul.txt
"""
import json, os, sys, time
import numpy as np

ICI = os.path.dirname(os.path.abspath(__file__))
R0, EPS, KA, B0, IP = 1.85, 0.3081, 1.75, 12.2, 8.7e6
NE, FDT, NU_T = 3.1e20, 0.85, 2.5
PRF, POHM = 11.1, 1.7
Z_IMP = 4.0
T_MOY = np.round(np.arange(5.0, 9.01, 0.125), 4)      # balayage de <T> (keV), un pas de temps chacun
RHO = np.linspace(0, 1, 101)
CAS = {'distincts_1.43_1.33': (1.43, 1.33), 'unique_1.33': (1.33, 1.33), 'unique_1.43': (1.43, 1.43)}


POIDS = None   # poids volumiques de TORAX sur RHO (None : dV ∝ ρ dρ, comme le modèle à la main)


def parab(moy, nu):
    """Profil (1 - ρ²)^α de moyenne volumique `moy` et de pic/moyenne `nu`.
    Poids du modèle à la main (dV ∝ ρ dρ) : α = ν - 1 exactement. Poids de TORAX : α résolu numériquement."""
    if POIDS is None:
        return moy * nu * np.clip(1 - RHO**2, 0, None) ** (nu - 1)
    forme = lambda a: np.clip(1 - RHO**2, 0, None) ** a
    lo, hi = 1e-4, 6.0
    for _ in range(80):
        a = 0.5 * (lo + hi)
        if 1 / np.sum(POIDS * forme(a)) < nu: lo = a
        else: hi = a
    return moy * forme(a) / np.sum(POIDS * forme(a))


def poids_torax(dt):
    p = dt['profiles'].dataset
    v = np.asarray(p['volume'])[0]
    r = np.asarray(p['volume'].coords[[c for c in p['volume'].coords if c.startswith('rho')][0]])
    vr = np.interp(np.linspace(0, 1, 2001), r, v)
    rr = np.linspace(0, 1, 2001)
    # poids de RHO (points de la grille fine) par différence de volume entre milieux successifs
    bords = np.concatenate([[0], 0.5 * (RHO[1:] + RHO[:-1]), [1]])
    vb = np.interp(bords, rr, vr)
    return np.diff(vb) / vb[-1]


def config(nu_ne, nu_ni):
    ne = np.maximum(parab(NE, nu_ne), 0.01 * NE)
    ndt = np.maximum(parab(FDT * NE, nu_ni), 1e-3 * NE)
    dil = np.minimum(ndt / ne, 0.99)
    zeff = Z_IMP - (Z_IMP - 1) * dil                    # quasi-neutralité D-T + Be : Zeff = Z - (Z - 1) n_DT/ne
    T = {}
    for k, tm in enumerate(T_MOY):
        prof = np.maximum(parab(tm, NU_T), 0.05)
        T[float(k)] = dict(zip(RHO.tolist(), prof.tolist()))
    return {
        'plasma_composition': {
            'main_ion': {'D': 0.5, 'T': 0.5},
            'impurity': {'impurity_mode': 'fractions', 'species': {'Be': 1.0}},
            'Z_eff': {0.0: dict(zip(RHO.tolist(), zeff.tolist()))},
        },
        'profile_conditions': {
            'I_p': IP, 'psi_source': 'j',
            'T_i': T, 'T_e': T,
            'T_i_right_bc': 0.05, 'T_e_right_bc': 0.05,
            'n_e': {0.0: dict(zip(RHO.tolist(), ne.tolist()))},
            'normalize_n_e': False, 'n_e_bar_is_f_GW': False,
            'n_e_right_bc': float(ne[-1]),
        },
        'numerics': {'evolve_ion_heat': False, 'evolve_electron_heat': False,
                     'evolve_current': False, 'evolve_density': False},
        'geometry': {'model_name': 'circular', 'R_major': R0, 'a_minor': EPS * R0, 'B_0': B0,
                     'elongation_LCFS': KA, 'n_rho': 50},
        'sources': {'fusion': {}, 'bremsstrahlung': {}},
        'pedestal': {},
        'transport': {'core_transport_models': {'c': {'model_name': 'prescribed'}}},
        'solver': {'solver_type': 'linear'},
        'time_step_calculator': {'calculator_type': 'fixed', 'dt': 1.0,
                                 't_final': float(len(T_MOY) - 1), 'max_steps': 1000},
    }


def lancer(cfg):
    import torax
    t0 = time.time()
    hist = torax.run_simulation(torax.ToraxConfig.from_dict(cfg))
    return hist.simulation_output_to_xr(), time.time() - t0, str(getattr(hist, 'sim_error', ''))


def extraire(dt):
    s = dt['scalars'].dataset
    g = lambda n: np.asarray(s[n], dtype=float)
    W, tauE, H98 = g('W_thermal_total'), g('tau_E'), g('H98')
    Ploss_T = W / tauE
    return {
        'time': g('time'), 'Te_vol': g('T_e_volume_avg'), 'ne_vol': g('n_e_volume_avg'),
        'ne_line': g('n_e_line_avg') if 'n_e_line_avg' in s else None,
        'Pfus': g('P_fusion') / 1e6, 'Palpha': g('P_alpha_total') / 1e6,
        'Pbrems': np.abs(g('P_bremsstrahlung_e')) / 1e6, 'W': W / 1e6,
        'tau98_T': tauE / H98, 'Ploss_T': Ploss_T / 1e6,
        'Zeff_vol': g('Z_eff_volume_avg') if 'Z_eff_volume_avg' in s else None,
    }


def h_requis(r, f, avec_rad):
    pl = f * r['Palpha'] + PRF + POHM - (2.25 * r['Pbrems'] if avec_rad else 0.0)
    tau98 = r['tau98_T'] * (pl / r['Ploss_T']) ** -0.69
    return (r['W'] / pl) / tau98, pl


def croisement(x, y, cible):
    """Interpolation linéaire de x là où y = cible (y croissant)."""
    return float(np.interp(cible, y, x))


if __name__ == '__main__':
    import argparse
    ap = argparse.ArgumentParser()
    ap.add_argument('--poids', choices=['main', 'torax'], default='main',
                    help="main : formes (1-ρ²)^(ν-1) du modèle à la main ; torax : piquages recalés sur le volume de TORAX")
    args = ap.parse_args()
    if args.poids == 'torax':
        dt0, _, _ = lancer(config(1.43, 1.33))
        POIDS = poids_torax(dt0)
    res = {}
    for nom, (nu_ne, nu_ni) in CAS.items():
        dt, duree, err = lancer(config(nu_ne, nu_ni))
        r = extraire(dt)
        r['duree_s'], r['erreur'] = duree, err
        p = dt['profiles'].dataset
        geo = dt['scalars'].dataset
        r['V_m3'] = float(np.asarray(p['volume'])[0, -1]) if 'volume' in p else None
        ni = np.asarray(p['n_i'])[0]; ne = np.asarray(p['n_e'])[0]; ti = np.asarray(p['T_i'])[-1]
        w = poids_torax(dt)
        rc = np.asarray(p['n_i'].coords[[c for c in p['n_i'].coords if c.startswith('rho')][0]])
        nim, nem, tim = (np.interp(RHO, rc, x) for x in (ni, ne, ti))
        r['ni_vol'] = float(np.sum(w * nim)); r['ne_vol_calc'] = float(np.sum(w * nem))
        r['pic_ne'] = float(nem[0] / r['ne_vol_calc']); r['pic_ni'] = float(nim[0] / r['ni_vol'])
        r['pic_T_dernier'] = float(tim[0] / np.sum(w * tim))
        res[nom] = r
        print(f"{nom} : {len(r['time'])} pas, {duree:.1f} s, erreur « {err} »", file=sys.stderr)

    out = []
    pr = lambda *a: out.append(' '.join(str(x) for x in a))
    ref = res['distincts_1.43_1.33']
    f_cal = 140.0 / float(np.interp(7.3, ref['Te_vol'], ref['Pfus']))
    pr('A-02f — TORAX 2.0.0, profils prescrits (paraboliques du mémo arXiv:2311.05016), géométrie circulaire')
    pr(f"Poids des profils : {args.poids}")
    pr(f"Calage de la fusion (piquages publiés, <Te> 7,3 keV) : Pfus TORAX {140/f_cal:.2f} MW -> f = {f_cal:.4f} "
       f"(modèle à la main : 149,89 MW, f = 0,9340)")
    for nom, r in res.items():
        i = int(np.argmin(abs(r['Te_vol'] - 7.3)))
        pr(f"\n-- {nom} : à <Te> {r['Te_vol'][i]:.3f} keV : <ne> {r['ne_vol'][i]:.4e}, n̄ "
           f"{(r['ne_line'][i] if r['ne_line'] is not None else float('nan')):.4e} (n̄/<ne> "
           f"{(r['ne_line'][i]/r['ne_vol'][i] if r['ne_line'] is not None else float('nan')):.4f}), "
           f"V {r['V_m3']:.3f} m3")
        pr(f"   TORAX : <n_DT> {r['ni_vol']:.4e} (n_DT/ne {r['ni_vol']/r['ne_vol_calc']:.4f}), pic/moyenne ne {r['pic_ne']:.4f}, "
           f"n_DT {r['pic_ni']:.4f}, T {r['pic_T_dernier']:.4f}")
        pr(f"   Pfus {r['Pfus'][i]:.2f} MW, Palpha {r['Palpha'][i]:.2f}, Pbrems {r['Pbrems'][i]:.3f} (x2,25 = "
           f"{2.25*r['Pbrems'][i]:.2f}), W {r['W'][i]:.3f} MJ, tau98_T {r['tau98_T'][i]:.4f} s à P_loss,T {r['Ploss_T'][i]:.2f} MW")
        for f, lab in ((f_cal, 'calé'), (1.0, 'sans calage')):
            pf = f * r['Pfus']
            T140 = croisement(r['Te_vol'], pf, 140.0)
            for avec_rad, conv in ((True, 'P_in - P_rad'), (False, 'P_in')):
                H, pl = h_requis(r, f, avec_rad)
                H140 = float(np.interp(T140, r['Te_vol'], H)); pl140 = float(np.interp(T140, r['Te_vol'], pl))
                W140 = float(np.interp(T140, r['Te_vol'], r['W']))
                res[nom][f'H140_{lab}_{conv}'] = H140
                pr(f"   [{lab:11s}, {conv:12s}] Pfus 140 MW à <Te> {T140:.3f} keV : H98 requis {H140:.4f} "
                   f"(P_loss {pl140:.2f} MW, W {W140:.3f} MJ, tauE {W140/pl140:.3f} s)")
    pr('\nRésumé : H98 requis pour Pfus 140 MW (convention cohérente : W intégré, densité ligne)')
    pr('  cas                       | P_in-P_rad calé | P_in-P_rad sans calage | P_in calé | main (A-02d, P_in-P_rad, calé)')
    main = {'distincts_1.43_1.33': 1.100, 'unique_1.33': 1.082, 'unique_1.43': 1.057}
    for nom in CAS:
        r = res[nom]
        pr(f"  {nom:25s} | {r['H140_calé_P_in - P_rad']:.4f}          | {r['H140_sans calage_P_in - P_rad']:.4f}"
           f"                 | {r['H140_calé_P_in']:.4f}    | {main[nom]:.3f}")
    d = res['distincts_1.43_1.33']
    for u in ('unique_1.33', 'unique_1.43'):
        pr(f"  rapport distincts / {u} (P_in-P_rad, calé) : TORAX {d['H140_calé_P_in - P_rad']/res[u]['H140_calé_P_in - P_rad']:.4f}, "
           f"main {main['distincts_1.43_1.33']/main[u]:.4f}")
    print('\n'.join(out))
    json.dump({k: {kk: (vv.tolist() if isinstance(vv, np.ndarray) else vv) for kk, vv in v.items()} for k, v in res.items()},
              open(os.path.join(ICI, f'calcul_{args.poids}.json'), 'w'), indent=1, ensure_ascii=False)
