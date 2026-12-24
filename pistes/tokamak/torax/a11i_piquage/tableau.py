"""A-11i — Tableau et décomposition des 3 calculs TORAX de `m_c077` (043) à αn 0,5 / 1,0 / 1,5.

Lit les `m_c077_an*_scie_*_t100.json` (sortie de `cas_piquage.py`), le calcul de A-11h
(`../a11h_coherence/m_c077_scie_cf0.348_t100.json`, contrôle) et les écarts de fusion TORAX/PROCESS de
A-11h (`../a11h_coherence/*_scie_*_t100.json`, branche Pinj 75 MW) ; écrit `tableau.md`.

Décompositions (poids cylindrique 2ρdρ, réactivité DT de Bosch-Hale recopiée de
`../../calculs/a05g5_grand_tokamak_fusion_pression/fusion_pression.py`, n_DT ∝ n_e) :
- « effet direct » : Pfus(αn) / Pfus(1,0) en gardant les profils de T finaux TORAX de αn 1,0 et en ne
  changeant que la densité prescrite (même ⟨n_e⟩) ;
- « proxy PROCESS » : même rapport avec les profils PROCESS du point (⟨T⟩ fixé), c.-à-d. ce que
  PROCESS ferait à machine et ⟨T⟩ inchangées (sans réoptimisation : la campagne 062 le dira) ;
- H de cohérence « TORAX seul » : l'écart de fusion TORAX/PROCESS de A-11h est linéarisé en H sur
  m_c075..m_c080 ; on y ajoute ln(Pfus TORAX(αn)/Pfus TORAX(1,0)), PROCESS inchangé.
"""
import glob, json, os, sys
import numpy as np

ICI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(ICI, '..', 'a11_passerelle'))
import passerelle as P  # noqa: E402

N = 4000
rho = (np.arange(N) + 0.5) / N
w = 2 * rho / N
GRILLE_T = np.concatenate([[0.0], (np.arange(25) + 0.5) / 25, [1.0]])


def sigv_dt(T):
    BG, mrc2 = 34.3827, 1124656.0
    C = [1.17302e-9, 1.51361e-2, 7.51886e-2, 4.60643e-3, 1.35e-2, -1.0675e-4, 1.366e-5]
    T = np.maximum(T, 1e-3)
    th = T / (1 - T * (C[1] + T * (C[3] + T * C[5])) / (1 + T * (C[2] + T * (C[4] + T * C[6]))))
    xi = (BG**2 / (4 * th)) ** (1 / 3)
    return C[0] * th * np.sqrt(xi / (mrc2 * T**3)) * np.exp(-3 * xi) * 1e-6


def ne_prescrit(d):
    nd = d['config']['profile_conditions']['n_e']['0.0']
    return np.interp(rho, np.array([float(k) for k in nd]), np.array(list(nd.values())))


def ti_final(d):
    return np.interp(rho, GRILLE_T, d['torax']['profil_final']['T_i'])


def rendement(ne, ti):
    return np.sum(w * ne**2 * sigv_dt(ti))


cas = {}
for f in sorted(glob.glob(os.path.join(ICI, 'm_c077_an*_scie_*_t100.json'))):
    d = json.load(open(f))
    cas[d['source']['alphan_prescrit']] = (os.path.basename(f), d)
ref_nom, ref = cas[1.0]
ctl = json.load(open(os.path.join(ICI, '..', 'a11h_coherence', 'm_c077_scie_cf0.348_t100.json')))

# Écarts de A-11h sur la branche Pinj 75 MW (H, écart log TORAX/PROCESS)
pts = []
for f in glob.glob(os.path.join(ICI, '..', 'a11h_coherence', 'm_c0*_scie_*_t100.json')):
    d = json.load(open(f))
    if 0.749 < d['process']['H'] < 0.801:
        pts.append((d['process']['H'], np.log(d['torax']['Pfus_MW_moy2'] / d['process']['Pfus_MW'])))
pts.sort()
pente, ordo = np.polyfit([p[0] for p in pts], [p[1] for p in pts], 1)
H0 = -ordo / pente

pt = P.lire_point('043_hfact_branche_basse', 'm_c077')
base = P.lire_in_dat(os.path.join(P.PISTE, 'references', 'large_tokamak_rr10_IN.DAT'))
a = pt['R0_m'] / pt['A']
ngw = pt['Ip_MA'] / (np.pi * a**2) * 1e20
nped = P.DEFAUTS_PROCESS['f_nd_plasma_pedestal_greenwald'] * ngw if 'f_nd_plasma_pedestal_greenwald' not in base else base['f_nd_plasma_pedestal_greenwald'] * ngw
nsep = base['f_nd_plasma_separatrix_greenwald'] * ngw
te_p = P.profil_process(rho, pt['Te_keV'], base['alphat'], (base['radius_plasma_pedestal_temp_norm'],
                        base['temp_plasma_pedestal_kev'], base['temp_plasma_separatrix_kev']), base.get('tbeta', 2.0))


def ne_process(an):
    return P.profil_process(rho, pt['ne_m3'], an, (base['radius_plasma_pedestal_density_norm'], nped, nsep), 2.0)


L = ['# A-11i — piquage de densité prescrit à TORAX sur `m_c077` (043, H 0,77) (provisoire)', '',
     'Sortie de `tableau.py`. Moyennes sur 50-100 s simulées. f_imp 0,348 (= A-11h). Seul change le piquage αn du profil de',
     'densité prescrit (forme PROCESS à piédestal, même ⟨n_e⟩, n_ped et n_sep). PROCESS : `043_hfact_branche_basse/resultats.csv`,',
     f'm_c077, Pfus {pt["Pfus_MW"]:.1f} MW, R0 {pt["R0_m"]:.4f} m, ⟨ne⟩ {pt["ne_m3"]:.4e} m⁻³, ⟨Te⟩ {pt["Te_keV"]:.3f} keV.', '',
     f'Contrôle αn 1,0 contre A-11h (`../a11h_coherence/m_c077_scie_cf0.348_t100.json`) : Pfus {ref["torax"]["Pfus_MW_moy2"]:.6f} '
     f'contre {ctl["torax"]["Pfus_MW_moy2"]:.6f} MW (écart relatif {ref["torax"]["Pfus_MW_moy2"]/ctl["torax"]["Pfus_MW_moy2"]-1:.1e}).', '',
     '| αn | n0 prescrit (1e19) | n0/⟨n⟩ | Pfus TORAX (MW) | / αn 1,0 | écart à PROCESS | H98 | ⟨Te⟩ (keV) | ⟨Ti⟩ (keV) | Te0 (keV) | W (MJ) | fraction rayonnée | Pbrems (MW) | q_min | ΔW/W 10 % finaux | Fichier |',
     '|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|']
lignes_dec = []
for an in sorted(cas):
    nom, d = cas[an]
    t, b = d['torax'], d['torax']['bilan_rad_2e_moitie']
    fen = t['fenetre_2e_moitie']
    ne = ne_prescrit(d)
    rap = t['Pfus_MW_moy2'] / ref['torax']['Pfus_MW_moy2']
    L.append(f"| {an:.1f} | {ne[0]/1e19:.3f} | {ne[0]/pt['ne_m3']:.3f} | {t['Pfus_MW_moy2']:.1f} | {rap:.4f} | "
             f"{100*(t['Pfus_MW_moy2']/pt['Pfus_MW']-1):+.1f} % | {t['H98_moy2']:.3f} | {t['Te_vol_keV_moy2']:.3f} | "
             f"{fen['Ti_vol_keV']['moy']:.3f} | {t['Te0_keV']:.2f} | {t['W_J_moy2']/1e6:.0f} | {b['frac_rad_tot']:.3f} | "
             f"{b['Pbrems_MW']:.1f} | {t['q_min_moy2']:.3f} | {t['amplitude_W_10pc_finaux']:.1e} | `{nom}` |")
    direct = rendement(ne, ti_final(ref)) / rendement(ne_prescrit(ref), ti_final(ref))
    proxy = rendement(ne_process(an), te_p) / rendement(ne_process(1.0), te_p)
    transp = rap / direct
    H_seul = H0 - np.log(rap) / pente
    lignes_dec.append(f"| {an:.1f} | {rap:.4f} | {direct:.4f} | {transp:.4f} | {proxy:.4f} | {H_seul:.3f} ({H_seul-H0:+.3f}) |")

L += ['', '## Décomposition et H de cohérence', '',
      f'Écart log TORAX/PROCESS de A-11h linéarisé sur {len(pts)} points de la branche Pinj 75 MW (H {pts[0][0]:.2f}-{pts[-1][0]:.2f}) : '
      f'pente {pente:.3f} par unité de H, écart nul à H {H0:.4f} (A-11h : ≈ 0,769).', '',
      '| αn | Pfus TORAX / αn 1,0 | effet direct (T de αn 1,0) | réponse du transport (rapport / direct) | proxy PROCESS (⟨T⟩ fixé) | H de cohérence, TORAX seul (écart) |',
      '|---|---|---|---|---|---|'] + lignes_dec
L += ['', 'H « TORAX seul » : PROCESS gardé à αn 1,0 ; extrapolation linéaire, non fiable loin de 0,75-0,80. '
      'Le proxy PROCESS ne réoptimise pas la machine : la campagne 062 donne la réponse de PROCESS.']
open(os.path.join(ICI, 'tableau.md'), 'w').write('\n'.join(L) + '\n')
print('\n'.join(L))
