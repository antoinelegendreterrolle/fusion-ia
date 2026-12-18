"""A-12b : tableau des cas L-mode (lit les l_*.json de ce dossier) -> tableau.md."""
import json, os, glob
ICI = os.path.dirname(os.path.abspath(__file__))
L = ['| cas | ⟨n⟩_vol (1e20) | P_ICRF | P_ohm | P_α | P_rad | P_net | Martin DT (⟨n⟩_vol) | P_net / Martin DT | / Martin DT paroi métal (×0,84) | P_net / P_min EPFL | H98 | ⟨Te⟩ keV | ΔW/W (10 % final) |',
     '|---|---|---|---|---|---|---|---|---|---|---|---|---|---|']
cas = []
for f in sorted(glob.glob(os.path.join(ICI, 'l_*.json'))):
    d = json.load(open(f)); e = d['entrees']
    cas.append((os.path.basename(f)[:-5], d, e))
    L.append(f"| `{os.path.basename(f)[:-5]}` | {d['ne_vol_m3']/1e20:.3f} | {e['P_ICRF_MW']:g} | {d['Pohm_MW']:.2f} | {d['Palpha_MW']:.2f} | "
             f"{d['Prad_total_MW']:.2f} | {d['P_net_MW']:.2f} | {d['P_LH_Martin_DT_nvol_MW']:.2f} | {d['P_net_sur_Martin_DT']:.3f} | "
             f"{d['P_net_sur_Martin_DT_paroi_metal']:.3f} | {d['P_net_sur_P_min_EPFL']:.3f} | {d['H98']:.3f} | {d['Te_vol_keV']:.2f} | {d['variation_W_dernier_10pc']:.1e} |")
# densité de croisement Martin DT à 25 MW (interpolation linéaire entre 2,0 et 2,2, bord chi 1)
a = json.load(open(os.path.join(ICI, 'l_n2_p25_q0.9_chi1.json'))); b = json.load(open(os.path.join(ICI, 'l_n2.2_p25_q0.9_chi1.json')))
x0, y0, x1, y1 = a['ne_vol_m3'], a['P_net_sur_Martin_DT'], b['ne_vol_m3'], b['P_net_sur_Martin_DT']
nc = x0 + (1 - y0) * (x1 - x0) / (y1 - y0)
L += ['', f"Densité volumique où P_net = Martin DT à 25 MW (interpolation linéaire, bord χ 1) : {nc/1e20:.3f}e20 m⁻³."]
open(os.path.join(ICI, 'tableau.md'), 'w').write('\n'.join(L) + '\n')
print('\n'.join(L))
