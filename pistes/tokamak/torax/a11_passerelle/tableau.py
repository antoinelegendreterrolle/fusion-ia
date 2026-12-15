"""A-11 — Tableau des écarts PROCESS (0D) / TORAX (1,5D) à partir des JSON de passerelle.py."""
import json, os, sys
ICI = os.path.dirname(os.path.abspath(__file__))
CAS = ['grand_tokamak_ref.json', 'sparc_q3_44.json', 'sparc_q3_44_Ttop3.json',
       'sparc_q3_44_Ttop4.json', 'sparc_q3_44_Ttop5.json']
LIGNES = [('Pfus (MW)', 'Pfus_MW', 'Pfus_MW'), ('Q = Pfus/(Pinj+Pohm)', 'Q', 'Q_PROCESS_def'),
          ('τE (s)', 'tauE_s', 'tauE_s'), ('W (MJ)', 'W_J', 'W_J'), ('H98', 'H', 'H98'),
          ('⟨Te⟩ (keV)', 'Te_keV', 'Te_vol_keV'), ('⟨ne⟩ (1e20 m⁻³)', 'ne_m3', 'ne_vol_m3'),
          ('Pohm (MW)', 'Pohm_MW', 'Pohm_MW'), ('Volume (m³)', 'V_m3', 'V_m3')]
ECH = {'W_J': 1e-6, 'ne_m3': 1e-20, 'ne_vol_m3': 1e-20}
print('| Cas | grandeur | PROCESS | TORAX (moyenne 2e moitié) | min – max 2e moitié | écart |')
print('|---|---|---|---|---|---|')
for c in CAS:
    f = os.path.join(ICI, c)
    if not os.path.exists(f):
        continue
    d = json.load(open(f))
    e = d['entrees_torax']
    nom = f"{d['source']['campagne']} `{d['source']['nom']}`, T_top {e['T_top_keV']:.2f} keV à ρ {e['rho_top']}"
    for lib, kp, kt in LIGNES:
        p = d['process'][kp] * ECH.get(kp, 1)
        r = d['torax']
        if kt + '_moy2' in r:
            t = r[kt + '_moy2'] * ECH.get(kt, 1)
            plage = f"{r[kt + '_min2'] * ECH.get(kt, 1):.4g} – {r[kt + '_max2'] * ECH.get(kt, 1):.4g}"
        elif kt == 'Q_PROCESS_def':
            t = r['Pfus_MW_moy2'] / (r['Paux_MW'] + r['Pohm_MW_moy2'])
            plage = '—'
        else:
            t = r[kt] * ECH.get(kt, 1)
            plage = '(instant final)'
        print(f'| {nom} | {lib} | {p:.4g} | {t:.4g} | {plage} | {100*(t-p)/p:+.1f} % |')
    print(f"| {nom} | Te0 (keV) PROCESS / TORAX | {e['T0_process_keV']:.4g} | {d['torax']['Te0_keV']:.4g} | (instant final) | {100*(d['torax']['Te0_keV']-e['T0_process_keV'])/e['T0_process_keV']:+.1f} % |")
    print(f"| {nom} | f_bootstrap TORAX ; Prad imp.+brems.+cyclo. TORAX (MW) vs Prad PROCESS | {d['process']['Prad_MW']:.4g} | {d['torax']['Prad_imp_MW']+d['torax']['Pbrems_MW']+d['torax']['Pcyclo_MW']:.4g} (fbs {d['torax'].get('f_bootstrap',0):.3f}, q_min {d['torax']['q_min_moy2']:.3f}) | (instant final) | — |")
    print(f"| {nom} | état final TORAX | — | t = {d['torax']['t_final_s']:.2f} s, ΔW/W (10 % finaux) {d['torax']['variation_W_dernier_10pc']:.1e}, {d['erreur_torax']}, {d['torax']['n_pas']} pas | — | — |")
