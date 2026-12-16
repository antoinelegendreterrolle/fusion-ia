"""A-11g — tableau.md à partir de te0_process.json et des sorties de cas_h.py (+ A-11f `scie_cf0.297` pour `ref`)."""
import glob, json, os

ICI = os.path.dirname(os.path.abspath(__file__))
v = lambda x, n=1: f'{x:.{n}f}'.replace('.', ',')
te0 = json.load(open(os.path.join(ICI, 'te0_process.json')))
L = ['# A-11g — cartographie 0D relue au H98 de la passerelle (base `large_tokamak_rr10_IN.DAT`, 400 MWe)', '',
     '## 1. Profil Te de PROCESS le long de l\'échelle de `hfact` (campagnes 035 et 037, `te0_process.py`)', '',
     f"Profil à piédestal de la base (alphat {v(te0['alphat'],2)}, tbeta {v(te0['tbeta'])}, T_ped {v(te0['T_ped_keV'])} keV à ρ {v(te0['rho_ped'],2)}), reconstruit depuis ⟨Te⟩.", '',
     '| Point | H | R0 (m) | Coût (m$/kWh 1990) | Pfus (MW) | Pinj (MW) | ⟨Te⟩ (keV) | Te0 (keV) | Te0/⟨Te⟩ |', '|---|---|---|---|---|---|---|---|---|']
for p in te0['points']:
    L.append(f"| `{p['nom']}` | {v(p['H'],2)} | {v(p['R0_m'],4)} | {v(p['coe_mUSD_kWh_1990'],2)} | {v(p['Pfus_MW'])} | {v(p['Pinj_MW'])} | "
             f"{v(p['Te_vol_keV'],3)} | {v(p['Te0_keV'],2)} | {v(p['piquage_Te0_sur_moy'],3)} |")
L += ['', '## 2. Passerelle TORAX 2.0.0 sur ces points (dents de scie, rayonnement piloté ; `cas_h.py`)', '',
      'Moyennes sur 50-100 s. `ref` : A-11f, `../a11f_rayonnement_pilote/grand_tokamak_scie_cf0.297_t100.json`.', '',
      '| Point | H PROCESS | H98 TORAX | Pfus PROCESS (MW) | Pfus TORAX (MW) | écart | ⟨Te⟩ P / T (keV) | Te0 P / T (keV) | Te0/⟨Te⟩ TORAX | q_min | fraction rayonnée P / T | V TORAX / PROCESS | ΔW/W 10 % finaux |',
      '|---|---|---|---|---|---|---|---|---|---|---|---|---|']
fich = [('ref', os.path.join(ICI, '..', 'a11f_rayonnement_pilote', 'grand_tokamak_scie_cf0.297_t100.json'))]
fich += sorted((os.path.basename(f).split('_scie')[0], f) for f in glob.glob(os.path.join(ICI, 'h_c*_scie_*.json')))
te0p = {p['nom']: p for p in te0['points']}
for nom, f in fich:
    d = json.load(open(f)); t = d['torax']; p = te0p[nom]
    import re
    camp = '035_base_rr10_grand_tokamak' if nom == 'ref' else '037_relecture_rr10_verrous'
    pt = next(json.loads(l) for l in open(os.path.join(ICI, '..', '..', 'campagnes', camp, 'resultats.jsonl')) if json.loads(l)['nom'] == nom)
    fr_p = pt['Prad_MW'] / (pt['Palpha_MW'] + pt['Pinj_MW'] + pt['Pohm_MW'])
    b = t['bilan_rad_2e_moitie']
    L.append(f"| `{nom}` | {v(pt['H'],2)} | {v(t['H98_moy2'],3)} | {v(pt['Pfus_MW'])} | {v(t['Pfus_MW_moy2'])} | "
             f"{v(100*(t['Pfus_MW_moy2']/pt['Pfus_MW']-1))} % | {v(pt['Te_keV'],2)} / {v(t['Te_vol_keV_moy2'],2)} | "
             f"{v(p['Te0_keV'],2)} / {v(t['Te0_keV'],2)} | {v(t['Te0_keV']/t['Te_vol_keV'],3)} | {v(t['q_min_moy2'],3)} | "
             f"{v(fr_p,3)} / {v(b['frac_rad_tot'],3)} | {v(t['V_m3']/pt['V_m3'],3)} | {t['variation_W_dernier_10pc']:.1e} |")
open(os.path.join(ICI, 'tableau.md'), 'w').write('\n'.join(L) + '\n')
print('\n'.join(L))
