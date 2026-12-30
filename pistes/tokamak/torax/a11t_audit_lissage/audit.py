"""A-11t — Audit du défaut global LISSAGE_RHO_A (0,75) de la passerelle avant de le passer à 0,575.

Sans lancer TORAX : pour chaque famille de scripts qui appelle `passerelle.construire()` avec le défaut,
construit la configuration TORAX complète avec lissage_rho_a = 0,75, 0,575 et None (forme brute), puis
compare les configurations (JSON trié, au bit près). Si la configuration finale est identique, le défaut
n'a aucun effet sur les résultats publiés de cette famille (TORAX est déterministe à configuration égale).
Pour les familles touchées, chiffre l'effet sur le profil de densité (n(0)/<n>_vol, écart max).

Usage : python -I audit.py > audit.txt
"""
import hashlib, json, os, sys

import numpy as np

ICI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(ICI, '..', 'a11_passerelle'))
sys.path.insert(0, os.path.join(ICI, '..', 'a11c_sparc_rf2020'))
import passerelle as P  # noqa: E402
import cas_rf2020 as C  # noqa: E402

VALEURS = (0.75, 0.575, None)
DEFAUT_ORIGINE = P.construire.__defaults__
# Valeur historique (A-11m à A-11s) : la constante dédiée si elle existe (après A-11t), sinon le défaut d'avant.
HIST = getattr(P, 'LISSAGE_RHO_A_A11M', 0.75)


def avec_defaut(rho_a, fabrique):
    """Appelle fabrique() avec le défaut de construire() remplacé par rho_a (même mécanisme qu'un changement
    de la constante dans passerelle.py)."""
    d = list(DEFAUT_ORIGINE)
    d[-1] = rho_a
    P.construire.__defaults__ = tuple(d)
    try:
        return fabrique()
    finally:
        P.construire.__defaults__ = DEFAUT_ORIGINE


def cle(cfg):
    return json.dumps(cfg, sort_keys=True, default=float)


def densite(cfg):
    prof = cfg['profile_conditions']['n_e'][0.0]
    r = np.array(sorted(prof)); n = np.array([prof[k] for k in r])
    rr = np.linspace(0, 1, 401); nn = np.interp(rr, r, n)
    moy = np.trapezoid(nn * rr, rr) / np.trapezoid(rr, rr)  # moyenne volumique cylindrique
    return nn, float(nn[0] / moy)


def comparer(nom, fabrique, usages):
    try:
        cfgs = {v: avec_defaut(v, fabrique) for v in VALEURS}
    except ValueError as e:
        print(f'\n## {nom}')
        print(f'usages : {usages}')
        print(f'construction impossible, quel que soit le lissage : {e}')
        return True
    k = {v: cle(c) for v, c in cfgs.items()}
    ident = k[0.75] == k[0.575]
    ident_brut = k[0.75] == k[None]
    print(f'\n## {nom}')
    print(f'usages : {usages}')
    print(f'configuration TORAX identique 0,75 / 0,575 : {ident} ; identique 0,75 / forme brute : {ident_brut}')
    print(f'sha256 de la configuration à 0,75 : {hashlib.sha256(k[0.75].encode()).hexdigest()[:16]}')
    if not ident:
        n75, p75 = densite(cfgs[0.75]); n57, p57 = densite(cfgs[0.575]); nb, pb = densite(cfgs[None])
        ecart = float(np.max(np.abs(n57 - n75) / n75))
        diff = sorted(set(_chemins(cfgs[0.75], cfgs[0.575])))
        print(f'clés qui diffèrent : {diff}')
        print(f'n(0)/<n>_vol : brute {pb:.4f} ; 0,75 {p75:.4f} ; 0,575 {p57:.4f} ; écart max |n(0,575)-n(0,75)|/n {100*ecart:.2f} %')
    return ident


def _chemins(a, b, pre=''):
    if isinstance(a, dict) and isinstance(b, dict):
        for x in set(a) | set(b):
            if x not in a or x not in b:
                yield f'{pre}/{x}'
            else:
                yield from _chemins(a[x], b[x], f'{pre}/{x}')
    elif cle(a) != cle(b):
        yield pre.split('/')[1] + '/' + pre.split('/')[2] if pre.count('/') >= 2 else pre


def base(nom):
    return P.lire_in_dat(os.path.join(P.PISTE, 'references', nom))


def famille_grand_tokamak(alphan, camp='087_piquage_coherence_h082_085', pt='an05_c082'):
    def f():
        b = base('large_tokamak_rr10_IN.DAT')
        if alphan is not None:
            b['alphan'] = alphan
        return P.construire(P.lire_point(camp, pt), b, 10.0)[0]
    return f


def cli(camp, pt, nom_base):
    return lambda: P.construire(P.lire_point(camp, pt), base(nom_base), 10.0)[0]


if __name__ == '__main__':
    print('A-11t — effet du défaut LISSAGE_RHO_A (0,75 -> 0,575) sur la configuration TORAX finale')
    print(f'défaut actuel : {P.LISSAGE_RHO_A} ; candidat : {P.LISSAGE_RHO_A_A11S}')
    for b in ('large_tokamak_rr10_IN.DAT', 'sparc_rr10_IN.DAT', 'iter_pub_IN.DAT', 'arc_wes_IN.DAT'):
        d = base(b)
        print(f"base {b} : alphan {d['alphan']} ; i_plasma_pedestal {int(d.get('i_plasma_pedestal', 0))}")
    res = {}
    for v in ('base', 'scie', 'scie_ttop12'):
        res[f'sparc_{v}'] = comparer(
            f'SPARC, cas_rf2020.construire({v!r})', lambda v=v: C.construire(v, 8.0)[1],
            'a11c, a11e, a11n, a11p/sparc_p, a12, a12b, a12d, a12e, a12f, et a11d/a11w/a11u (branche PR #9) qui l\'enveloppent')
    res['grand_tokamak_an1'] = comparer('Machine de 400 MWe, base alphan 1,0 (035 ref)',
                                        famille_grand_tokamak(None, '035_base_rr10_grand_tokamak', 'ref'),
                                        'a11b, a11f, a11g, a11h, a11p/cas_p (alphan 1,0 forcé)')
    for an in (0.5, 0.7, 0.9):
        res[f'grand_tokamak_an{an}'] = comparer(f'Machine de 400 MWe, alphan prescrit {an} (087 an05_c082)',
                                                famille_grand_tokamak(an),
                                                'a11m/cas_m et a11q/cas_q avec --alphan < 1 (défaut) ; a11r/cas_r, a11s/cas_s (--rho_a, défaut = constante)')
    res['cli_sparc'] = comparer('Ligne de commande, SPARC densité PROCESS (036 q3_44, sparc_rr10_IN.DAT)',
                                cli('036_base_rr10_sparc', 'q3_44', 'sparc_rr10_IN.DAT'),
                                'passerelle.py --base sparc_rr10_IN.DAT (aucun résultat publié n\'en dépend : A-11c remplace la densité)')
    res['cli_iter'] = comparer('Ligne de commande, ITER (078 rr10, iter_pub_IN.DAT)',
                               cli('078_ctl_betatot_iter_pub', 'rr10', 'iter_pub_IN.DAT'),
                               'passerelle.py --base iter_pub_IN.DAT (aucun script commité)')
    res['cli_arc'] = comparer('Ligne de commande, ARC (080 pub_q7_2, arc_wes_IN.DAT)',
                              cli('080_ctl_betatot_arc_wes', 'pub_q7_2', 'arc_wes_IN.DAT'),
                              'passerelle.py --base arc_wes_IN.DAT (aucun script commité)')
    print('\n## Défaut de la passerelle après A-11t')
    print(f'LISSAGE_RHO_A = {P.LISSAGE_RHO_A} ; défaut de construire() = {DEFAUT_ORIGINE[-1]} ; constante historique = {HIST}')
    for rel in ('a11m_lissage_defaut/cas_m.py', 'a11q_diffusion_defaut/cas_q.py',
                'a11r_seuil_decrochage/cas_r.py', 'a11s_choix_rho_a/cas_s.py'):
        txt = open(os.path.join(ICI, '..', rel)).read()
        print(f'{rel} : valeur historique 0,75 écrite explicitement : {"LISSAGE_RHO_A_A11M" in txt}')
    print('\n## Synthèse')
    for k, v in res.items():
        print(f'{k:24s} {"identique" if v else "CHANGE"}')
