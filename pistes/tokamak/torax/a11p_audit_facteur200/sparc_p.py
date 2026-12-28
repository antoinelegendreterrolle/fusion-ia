"""A-11p (2e partie) — Pourquoi le cœur de SPARC reste froid à T_ped/2 avec dents de scie (A-11n, Te(0) ≤ 9 keV).

Rejoue `../a11n_scie/cas_n.py` sans le modifier (runpy), en changeant seulement, dans `construire()` de
`../a11c_sparc_rf2020/cas_rf2020.py`, le patch central de transport (χ prescrit sous ρ 0,15, 1 m²/s dans la
passerelle) : option --chi_patch. Les autres options sont passées telles quelles à cas_n.py (dont
--flattening_factor). La sortie de cas_n.py (`../a11n_scie/serie_<nom>.json`) est déplacée dans ce dossier.
Usage : python -I sparc_p.py --chi_patch 0.1 -- --variante scie_ttop12 --nom p_... [options de cas_n.py]
"""
import os, runpy, shutil, sys

ICI = os.path.dirname(os.path.abspath(__file__))
N = os.path.join(ICI, '..', 'a11n_scie')
sys.path.insert(0, os.path.join(ICI, '..', 'a11c_sparc_rf2020'))
import cas_rf2020 as C  # noqa: E402

i = sys.argv.index('--')
mes, reste = sys.argv[1:i], sys.argv[i + 1:]
chi = float(mes[mes.index('--chi_patch') + 1]) if '--chi_patch' in mes else None
_construire = C.construire


def construire(variante, t_final):
    pt, cfg, entrees = _construire(variante, t_final)
    if chi is not None:
        cfg['transport']['core_transport_models']['inner_patch'].update({'chi_i': chi, 'chi_e': chi})
        entrees['chi_patch'] = chi
    return pt, cfg, entrees


C.construire = construire
sys.argv = [os.path.join(N, 'cas_n.py')] + reste
nom = reste[reste.index('--nom') + 1]
runpy.run_path(os.path.join(N, 'cas_n.py'), run_name='__main__')
shutil.move(os.path.join(N, f'serie_{nom}.json'), os.path.join(ICI, f'serie_{nom}.json'))
