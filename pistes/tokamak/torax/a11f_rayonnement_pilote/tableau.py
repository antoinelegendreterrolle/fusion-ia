"""A-11f — tableau des cas à rayonnement piloté (lit les JSON du dossier et ceux de A-11b)."""
import glob, json, os
ICI = os.path.dirname(os.path.abspath(__file__))
ref = json.load(open(os.path.join(ICI, '..', 'a11_passerelle', 'grand_tokamak_ref.json')))['process']
pin_p = ref['Palpha_MW'] + ref['Pinj_MW'] + ref['Pohm_MW']
pt = None
for l in open(os.path.join(ICI, '..', '..', 'campagnes', '035_base_rr10_grand_tokamak', 'resultats.jsonl')):
    d = json.loads(l)
    if d.get('nom') == 'ref':
        pt = d
f = lambda x, n=1: f'{x:.{n}f}'.replace('.', ',')
print('# A-11f — grand tokamak `ref` (campagne 035) avec rayonnement piloté (TORAX 2.0.0)\n')
print(f"PROCESS (`../a11_passerelle/grand_tokamak_ref.json`, `035/resultats.jsonl`) : Pfus {f(ref['Pfus_MW'])} MW, "
      f"chauffage Palpha + Pinj + Pohm = {f(pin_p)} MW, Prad {f(ref['Prad_MW'])} MW (fraction {f(ref['Prad_MW']/pin_p,3)}), "
      f"dont rayonnement de cœur soustrait de Ploss {f(pt['Prad_coeur_soustrait_MW'])} MW (fraction {f(pt['Prad_coeur_soustrait_MW']/pin_p,3)}), "
      f"H = {f(ref['H'],2)} (hypothèse).\n")
print('Rayonnement des impuretés : `P_in_scaled_flat_profile` (P_rad,imp = f × chauffage, profil plat), xénon gardé dans la '
      'composition. Bremsstrahlung (Zeff complet) et cyclotron calculés à part. Moyennes sur la seconde moitié (50-100 s).\n')
print('| Cas | Dents de scie | f | Pfus moy (MW) | min – max | H98 | ⟨Te⟩ (keV) | Te0 final (keV) | q_min | ΔW/W 10 % finaux | Chauffage (MW) | Prad imp. | Pbrems | Pcyclo | Prad total (MW) | Fraction rayonnée |')
print('|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|')
for fic in sorted(glob.glob(os.path.join(ICI, 'grand_tokamak_*_cf*_t100.json'))):
    d = json.load(open(fic)); t = d['torax']; b = t['bilan_rad_2e_moitie']
    fr = d['entrees_torax']['rayonnement']['fraction_P_heating']
    print(f"| `{os.path.basename(fic)[14:-10]}` | {'oui' if d['entrees_torax']['variante'] == 'scie' else 'non'} | {f(fr,3)} | "
          f"{f(t['Pfus_MW_moy2'])} | {f(t['Pfus_MW_min2'])} – {f(t['Pfus_MW_max2'])} | {f(t['H98_moy2'],3)} | {f(t['Te_vol_keV_moy2'],2)} | "
          f"{f(t['Te0_keV'],2)} | {f(t['q_min_moy2'],3)} | {t['amplitude_W_10pc_finaux']:.2e} | {f(b['Pin_MW'])} | {f(b['Prad_imp_MW'])} | "
          f"{f(b['Pbrems_MW'])} | {f(b['Pcyclo_MW'])} | {f(b['Prad_tot_MW'])} | {f(b['frac_rad_tot'],3)} |")
print('\nRappel A-11b (rayonnement de Mavrin, fraction de xénon fixe) : voir `../a11b_grand_tokamak_scie/tableau.md` '
      '(Xe ×1 et ×0,9 : effondrement ; ×0,75 et ×0,5 : oscillation ; sans Xe : 521,6 MW).')
