"""Génère tableau.md à partir de m_*.json (cas_marge.py) et seuils_epfl.json."""
import glob, json, os
ICI = os.path.dirname(os.path.abspath(__file__))
s = json.load(open(os.path.join(ICI, 'seuils_epfl.json')))
L = ['# A-12 — Marge L–H de SPARC (TORAX 2.0.0 + QLKNN, cas A-11c avec dents de scie ; provisoire)', '',
     'Généré par `tableau.py`. Seuils : `seuils_epfl.py` (éq. 10-11 de arXiv 2605.00624) et Martin 2008 (éq. 1 du même article).', '',
     '## Reproduction des seuils EPFL', '', '| Machine | n_min calculé / publié (m⁻³) | P_min calculé / publié (MW) |', '|---|---|---|']
for m in ('ITER', 'SPARC'):
    d = s[m]
    L.append(f"| {m} | {d['n_min_m3']:.3e} / {d['n_pub']:.1e} ({d['ecart_n_pc']:+.2f} %) | {d['P_min_MW']:.2f} / {d['P_pub']:.0f} ({d['ecart_P_pc']:+.2f} %) |")
L += ['', 'Sensibilité de P_min SPARC (MW) : ' + ', '.join(f'{k} → {v:.2f}' for k, v in s['SPARC_sensibilite'].items()), '',
      '## Puissance à la séparatrice', '',
      '| Cas | P_ICRF (MW) | Pfus (MW) | Q | H98 | P_alpha | P_rad | P_loss | P_sep | P_LH EPFL (n ρ0,95) | P_sep / P_LH EPFL | P_sep / P_min EPFL | P_LH Martin D / DT | P_loss / Martin DT | ΔW/W |',
      '|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|']
for f in sorted(glob.glob(os.path.join(ICI, 'm_*.json')), key=lambda f: (json.load(open(f))['variante'], json.load(open(f))['P_ICRF_MW'])):
    d = json.load(open(f))
    L.append(f"| `{os.path.basename(f)[:-5]}` | {d['P_ICRF_MW']:g} | {d['Pfus_MW']:.1f} | {d['Q']:.2f} | {d['H98']:.3f} | {d['Palpha_MW']:.2f} | {d['Prad_total_MW']:.2f} | {d['P_loss_MW']:.2f} | **{d['P_sep_MW']:.2f}** | {d['P_LH_EPFL_n95_MW']:.2f} | **{d['P_sep_sur_P_LH_EPFL']:.3f}** | {d['P_sep_sur_P_min_EPFL']:.3f} | {d['P_LH_Martin_D_MW']:.2f} / {d['P_LH_Martin_DT_MW']:.2f} | {d['P_loss_sur_Martin_DT']:.3f} | {d['variation_W_dernier_10pc']:.1e} |")
d = json.load(open(os.path.join(ICI, 'm_scie_p11.json')))
L += ['', f"n_e ligne {d['ne_ligne_m3']:.3e} m⁻³, n_e(ρ 0,95) {d['ne_rho095_m3']:.3e} m⁻³ (profil prescrit de la fig. 3b, identique dans tous les cas), S séparatrice {d['S_sep_m2']:.2f} m² ({d['S_source']})."]
open(os.path.join(ICI, 'tableau.md'), 'w').write('\n'.join(L) + '\n')
print('\n'.join(L))
