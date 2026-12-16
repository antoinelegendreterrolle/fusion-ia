"""A-11g — Te0 et forme du profil de température PROCESS le long de l'échelle de `hfact`.

Lit les points de 400 MWe de la base `large_tokamak_rr10_IN.DAT` (campagnes 035 et 037) et
reconstruit le profil Te de PROCESS (piédestal, mêmes formules que la passerelle A-11 :
`passerelle.profil_process`) à partir de ⟨Te⟩ (`Te_keV`) et des paramètres de profil de la base.
Aucun calcul PROCESS : simple relecture. Sortie : te0_process.json et tableau imprimé.
"""
import json, os, sys
import numpy as np

ICI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(ICI, '..', 'a11_passerelle'))
import passerelle as P  # noqa: E402

BASE = P.lire_in_dat(os.path.join(P.PISTE, 'references', 'large_tokamak_rr10_IN.DAT'))
POINTS = [('035_base_rr10_grand_tokamak', 'ref')] + [
    ('037_relecture_rr10_verrous', n) for n in
    ('h_c065', 'h_c070', 'h_c075', 'h_c080', 'h_c085', 'h_c090', 'h_c095', 'h_c100', 'h_c110')]

rho = np.linspace(0, 1, 401)
rp, tped, tsep = BASE['radius_plasma_pedestal_temp_norm'], BASE['temp_plasma_pedestal_kev'], BASE['temp_plasma_separatrix_kev']
lignes = []
for camp, nom in POINTS:
    pt = P.lire_point(camp, nom)
    t = P.profil_process(rho, pt['Te_keV'], BASE['alphat'], (rp, tped, tsep), BASE.get('tbeta', 2.0))
    lignes.append({'campagne': camp, 'nom': nom, 'H': pt['H'], 'faisable': pt['faisable'], 'R0_m': pt['R0_m'],
                   'coe_mUSD_kWh_1990': pt['coe_mUSD_kWh_1990'], 'capex_MUSD1990': pt['capex_MUSD1990'],
                   'Pfus_MW': pt['Pfus_MW'], 'Pinj_MW': pt['Pinj_MW'], 'Ip_MA': pt['Ip_MA'], 'B0_T': pt['B0_T'],
                   'Te_vol_keV': pt['Te_keV'], 'Te0_keV': float(t[0]), 'Te_rho05_keV': float(np.interp(0.5, rho, t)),
                   'piquage_Te0_sur_moy': float(t[0] / pt['Te_keV'])})
json.dump({'base': 'large_tokamak_rr10_IN.DAT', 'alphat': BASE['alphat'], 'tbeta': BASE.get('tbeta', 2.0),
           'T_ped_keV': tped, 'rho_ped': rp, 'points': lignes},
          open(os.path.join(ICI, 'te0_process.json'), 'w'), indent=1, ensure_ascii=False)
print('nom       H     R0(m)   coe    Pfus    Pinj  <Te>   Te0   Te0/<Te>')
for l in lignes:
    print(f"{l['nom']:8s} {l['H']:.3f} {l['R0_m']:7.4f} {l['coe_mUSD_kWh_1990']:7.2f} {l['Pfus_MW']:7.1f} {l['Pinj_MW']:6.1f} "
          f"{l['Te_vol_keV']:6.3f} {l['Te0_keV']:6.2f} {l['piquage_Te0_sur_moy']:.3f}")
