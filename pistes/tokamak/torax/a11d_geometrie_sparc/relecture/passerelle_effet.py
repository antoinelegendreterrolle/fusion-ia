"""A-11v, point 3(d) — Les changements du 2026-12-29 dans la passerelle (A-11q : diffusion du courant physique par
défaut ; A-11s : constante LISSAGE_RHO_A_A11S) touchent-ils le calcul de A-11d ?

`cas_d.py` → `cas_n.py` → `cas_rf2020.construire` → `passerelle.construire(pt, base, t_final)` (lissage par défaut
LISSAGE_RHO_A = 0,75), puis `cas_rf2020` remplace n_e, T_e, T_i et le piédestal par les profils de l'article, et
`cas_n.py` appelle `P.lancer(cfg, diffusion_physique=False)` avec son propre calendrier (×200 jusqu'à 4 s, puis 1).
Ce script construit la configuration complète avec lissage 0,75, 0,575 et sans lissage, et compare les
configurations obtenues champ par champ.

Usage (depuis ce dossier) : python -I passerelle_effet.py > passerelle_effet.txt   (environnement .venv-torax)
"""
import json, os, sys
ICI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(ICI, '..', '..', 'a11c_sparc_rf2020'))
import cas_rf2020 as C  # noqa: E402
P = C.P
_orig = P.construire
cfgs = {}
for la in (P.LISSAGE_RHO_A, P.LISSAGE_RHO_A_A11S, None):
    C.P.construire = lambda pt, base, t_final, _la=la: _orig(pt, base, t_final, lissage_rho_a=_la)
    for var in ('scie', 'scie_ttop12'):
        pt, cfg, entrees = C.construire(var, 14.0)
        cfgs[(la, var)] = json.dumps(cfg, sort_keys=True, default=str)
        print(f'lissage_rho_a {la} {var:12s} : alphan de la base {entrees.get("alphan", "?")} ; '
              f'densite_lissee_rho_a {entrees.get("densite_lissee_rho_a")} ; longueur de la config {len(cfgs[(la, var)])}')
for var in ('scie', 'scie_ttop12'):
    a = cfgs[(P.LISSAGE_RHO_A, var)]
    for la in (P.LISSAGE_RHO_A_A11S, None):
        print(f'{var:12s} : configuration avec lissage {la} identique à celle avec {P.LISSAGE_RHO_A} : {cfgs[(la, var)] == a}')
src = open(os.path.join(ICI, '..', '..', 'a11n_scie', 'cas_n.py')).read()
print("cas_n.py appelle 'P.lancer(cfg, diffusion_physique=False)' :", 'C.P.lancer(cfg, diffusion_physique=False)' in src)
