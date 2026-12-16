"""Génère campagne.json de 042 (A-11h) : échelle fine de hfact entre 0,70 et 0,75, deux branches."""
import json, os
ICI = os.path.dirname(os.path.abspath(__file__))
src = json.load(open(os.path.join(ICI, '..', '037_relecture_rr10_verrous', 'campagne.json')))
garder = [c for c in src['configs'] if c['nom'] in ('ref', 'ref_rr06', 'ref_rr08', 'ref_h') or c['nom'].startswith('h_c')]
garder = [c for c in garder if c['nom'] not in ('h_c065', 'h_c060')]  # chaîne de contrôle jusqu'à h_c070
B = {"boundu(3)": 12.0, "boundl(3)": 5.0}
def cfg(nom, h, dep):
    return {"nom": nom, "params": B | {"boundu(10)": round(h, 2), "hfact": round(h - 0.01, 2)}, "depart_de": dep}
configs = list(garder)
dep = 'h_c075'                       # branche « Pinj 200 MW » : descente depuis 0,75
for h in (0.74, 0.73, 0.72, 0.71, 0.70):
    n = f'd_c{int(round(h*100)):03d}'; configs.append(cfg(n, h, dep)); dep = n
dep = 'h_c070'                       # branche « Pinj 75 MW » : montée depuis 0,70
for h in (0.71, 0.72, 0.73, 0.74, 0.75):
    n = f'm_c{int(round(h*100)):03d}'; configs.append(cfg(n, h, dep)); dep = n
desc = ("A-11h (provisoire). Question : la passerelle TORAX (A-11g, dents de scie, rayonnement piloté) donne une fusion "
        "supérieure à PROCESS au point 400 MWe de hfact 0,70 (h_c070 de 037 : +19,8 %) et inférieure à 0,75 (h_c075 : -8,3 %), "
        "entre lesquels PROCESS change de branche (Pinj 75 -> 199 MW, R0 10,9098 -> 10,5876 m). Où se fait le changement de "
        "branche, et quels R0 et coût entre 0,70 et 0,75 au pas de 0,01, sur chacune des deux branches ? "
        "Chaîne de contrôle identique à 037 jusqu'à h_c070 (attendu au bit près : h_c075 R0 10,58759 m, h_c070 10,90975 m) ; "
        "d_c074..d_c070 descendent depuis h_c075 (branche Pinj 200 MW), m_c071..m_c075 montent depuis h_c070 (branche Pinj 75 MW). "
        "Base large_tokamak_rr10_IN.DAT, R0 <= 12 m.")
out = {"base": src['base'], "description": desc, "configs": configs}
json.dump(out, open(os.path.join(ICI, 'campagne.json'), 'w'), indent=1, ensure_ascii=False)
print(len(configs), [c['nom'] for c in configs])
