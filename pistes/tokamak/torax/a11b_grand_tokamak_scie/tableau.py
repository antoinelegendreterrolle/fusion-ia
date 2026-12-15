"""A-11b — tableau de synthèse à partir des JSON de cas_scie.py (écrit tableau.md sur stdout)."""
import json, os
ICI = os.path.dirname(os.path.abspath(__file__))
CAS = [('sans', 'sans_t100', 'sans dents de scie (= A-11)', '1'),
       ('sans_T08', 'sans_T08_t100', 'sans, T initiale ×0,8', '1'),
       ('sans_sansxe', 'sans_sansxe_t100', 'sans, sans Xe', '0'),
       ('scie', 'scie_t100', 'dents de scie', '1'),
       ('scie_xe09', 'scie_xe09_t100', 'dents de scie', '0,9'),
       ('scie_xe075', 'scie_xe075_t100', 'dents de scie', '0,75'),
       ('scie_xe05', 'scie_xe05_t100', 'dents de scie', '0,5'),
       ('scie_sansxe', 'scie_sansxe_t100', 'dents de scie', '0')]
f = lambda x, n=1: '—' if x is None else f'{x:.{n}f}'.replace('.', ',')
print('# A-11b — grand tokamak `ref` (campagne 035) avec et sans dents de scie (TORAX 2.0.0)\n')
print('PROCESS : Pfus 1624,9 MW, ⟨Te⟩ 13,79 keV, H = 1,2 (hypothèse), Prad 231,5 MW (`../a11_passerelle/grand_tokamak_ref.json`).')
print('Fenêtre : seconde moitié du calcul (moyenne pondérée en temps, min – max). « Xe » : facteur sur n_Xe/n_e de PROCESS (6,30e-4).\n')
print('| Cas | Modèle | Xe | Fin | Pfus moy (MW) | Pfus min – max | H98 moy | ⟨Te⟩ moy (keV) | q_min moy | ΔW/W 10 % finaux | Période W (s) | Prad imp. final (MW) |')
print('|---|---|---|---|---|---|---|---|---|---|---|---|')
for cle, fic, modele, xe in CAS:
    d = json.load(open(os.path.join(ICI, f'grand_tokamak_{fic}.json')))
    t = d['torax']
    fin = 'NaN à ' + f(t['t_final_s']) + ' s' if 'NAN' in d['erreur_torax'] else f(t['t_final_s'], 0) + ' s'
    print(f"| `{cle}` | {modele} | {xe} | {fin} | {f(t['Pfus_MW_moy2'])} | {f(t['Pfus_MW_min2'])} – {f(t['Pfus_MW_max2'])} | "
          f"{f(t['H98_moy2'], 3)} | {f(t['Te_vol_keV_moy2'], 2)} | {f(t['q_min_moy2'], 3)} | "
          f"{t['variation_W_dernier_10pc']:.2e} | {f(t.get('periode_W_s'))} | {f(t['Prad_imp_MW'])} |")
print('\nBilan de puissance du cas `scie` (Xe nominal) pendant l\'effondrement (`grand_tokamak_scie_t100.json`, trace_fine) :\n')
print('| t (s) | Pfus (MW) | Palpha (MW) | Prad imp. (MW) | Te0 (keV) | ⟨Te⟩ (keV) | q_min |')
print('|---|---|---|---|---|---|---|')
tr = json.load(open(os.path.join(ICI, 'grand_tokamak_scie_t100.json')))['torax']['trace_fine']
for cible in (0, 0.19, 1.0, 2.2, 4.0, 10.6, 14.1, 18.1):
    i = min(range(len(tr['t_s'])), key=lambda k: abs(tr['t_s'][k] - cible))
    print(f"| {f(tr['t_s'][i], 2)} | {f(tr['Pfus_MW'][i])} | {f(tr['Palpha_MW'][i])} | {f(tr['Prad_imp_MW'][i])} | "
          f"{f(tr['Te0_keV'][i], 2)} | {f(tr['Te_vol_keV'][i], 2)} | {f(tr['q_min'][i], 3)} |")
