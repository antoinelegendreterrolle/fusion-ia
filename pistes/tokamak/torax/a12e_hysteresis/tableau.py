"""A-12e : tableaux (toutes les 0,5 s) des 3 calculs TORAX, lus dans <nom>.json ; ecrit <nom>.txt.
Usage : python -I tableau.py"""
import json
from pathlib import Path
ICI = Path(__file__).resolve().parent
COLS = ['t_s', 'ne_vol_1e20', 'P_heat_MW', 'P_LH_martin_MW', 'P_heat_sur_PLH_formation', 'Paux_MW', 'Palpha_MW',
        'Pfus_MW', 'Te_vol_keV', 'H98', 'mode']
for f in sorted(ICI.glob('e_*.json')):
    d = json.loads(f.read_text())
    L = [f"{d['nom']} : erreur « {d['erreur_torax']} », prefacteur {d['entrees']['P_LH_prefactor']}, "
         f"hysteresis {d['entrees']['A12d']['hysteresis']}, ICRF {d['entrees']['A12d']['p_icrf']} -> {d['entrees']['A12d']['p_final']} MW",
         ' | '.join(COLS)]
    for e in d['echantillons_0_5s']:
        L.append(' | '.join(f"{e[c]:.3f}" for c in COLS))
    f.with_suffix('.txt').write_text('\n'.join(L) + '\n')
    print(f.stem, 'fin', L[-1])
