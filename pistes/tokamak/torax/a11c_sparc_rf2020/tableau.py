"""A-11c — tableau de comparaison (stdout, Markdown) à partir des JSON de cas_rf2020.py et de
rf2020_courbes.json. Usage : python -I tableau.py > tableau.md"""
import json, os
ICI = os.path.dirname(os.path.abspath(__file__))
fig = json.load(open(os.path.join(ICI, 'rf2020_courbes.json')))
f6c = {round(e['T_ped_sur_EPED'], 2): e for e in fig['fig6c']}
VAR = [('base', 1.0, 'sans dents de scie'), ('centre01', 1.0, 'sans dents de scie, chi 0,1 au centre'),
       ('scie', 1.0, 'dents de scie (simple)'), ('ttop23', 2 / 3, 'sans dents de scie'),
       ('scie_ttop23', 2 / 3, 'dents de scie'), ('scie_ttop12', 0.5, 'dents de scie')]
print('# A-11c — SPARC : passerelle TORAX 2.0.0 + QLKNN avec les entrées de Rodriguez-Fernandez et al. 2020\n')
print('Généré par `tableau.py` à partir de `sparc_rf2020_*.json` et `rf2020_courbes.json`. '
      'Publié : tableau 3 et fig. 6(c) de doi:10.1017/S0022377820001075 (TRANSP + TGLF-SAT1 + EPED). '
      'TORAX : moyenne sur la seconde moitié du calcul (8 s). Q TORAX = Pfus / (P_ICRF + Pohm).\n')
print('| Variante | T_top / EPED | Q TORAX | Q publié | écart Q | Pfus TORAX (MW) | Pfus / P_ICRF | H98 TORAX | H98 publié | ⟨Te⟩ / ⟨Ti⟩ TORAX (keV) | ν_Te / ν_Ti | Prad total (MW) | f_bs | q95 | q_min | NRMSD Te / Ti / ne vs fig. 3b (%) |')
print('|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|')
for v, frac, desc in VAR:
    chemin = os.path.join(ICI, f'sparc_rf2020_{v}.json')
    if not os.path.exists(chemin):
        continue
    r = json.load(open(chemin))['torax']
    pub = f6c.get(round(frac, 2), {})
    Qp, Hp = pub.get('Q'), pub.get('H98')
    Q = r['Q_PROCESS_def_moy2'] if 'Q_PROCESS_def_moy2' in r else r['Q_PROCESS_def']
    ecart = f'{100 * (Q / Qp - 1):+.1f} %' if Qp else '—'
    prad = r['Prad_imp_MW'] + r['Pbrems_MW'] + r['Pcyclo_MW']
    pr = r['profils']
    print(f"| `{v}` ({desc}) | {frac:.3g} | {Q:.2f} | {Qp:.2f} | {ecart} | {r['Pfus_MW_moy2']:.1f} | {r['Pfus_MW_moy2'] / 11:.2f} | "
          f"{r['H98_moy2']:.3f} | {Hp:.3f} | {r['Te_vol_keV']:.2f} / {r['Ti_vol_keV']:.2f} | {r['nu_Te']:.2f} / {r['nu_Ti']:.2f} | "
          f"{prad:.1f} | {r['f_bootstrap']:.3f} | {r['q95']:.2f} | {r['q_min_moy2']:.2f} | "
          f"{pr['NRMSD_Te_pc']:.1f} / {pr['NRMSD_Ti_pc']:.1f} / {pr['NRMSD_ne_pc']:.2f} |")
print('\nValeurs publiées au point nominal (tableau 3, § 3.2-3.3) : Q 9,0 ; H98 1,0 ; ⟨Te⟩ 8,2 keV, ⟨Ti⟩ 7,8 keV ; '
      'ν_Te 2,7, ν_Ti 2,5, ν_ne 1,3 ; Prad 13,2 MW ; f_bs ≈ 0,12 ; q95 ≈ 3,4. Pfus déduite du § 3.3 '
      '(16,6 MW = 77 % de P_alpha) : ≈ 108,5 MW. Les profils de la fig. 3(b) sont pris au sommet du dernier '
      'cycle de dents de scie (juste avant l\'effondrement), d\'où un centre plus piqué que la moyenne temporelle.')
