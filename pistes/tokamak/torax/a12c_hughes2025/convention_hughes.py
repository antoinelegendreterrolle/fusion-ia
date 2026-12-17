"""A-12c : convention de Hughes et al., Nucl. Fusion 65 (2025) 052001 (doi:10.1088/1741-4326/adc3a9, CC BY 4.0).

1) Tableau 1 de l'article (8 simulations L-mode PORTALS-CGYRO, DT, 12,2 T, 8,7 MA) : on en déduit le seuil
   implicite P_L-H = P_net / (P_net/P_L-H) et on le compare à Martin 2008 × (2/A_eff), A_eff = 2,5 (DT 50:50),
   évalué à la densité volumique moyenne publiée, B 12,2 T et S = 61,37 m² (surface TORAX de A-12).
   Les coefficients de Martin 2008 (0,0488 n^0,717 B^0,803 S^0,941) sont ceux de l'éq. 1 de arXiv 2605.00624,
   déjà recodée en A-12 ; l'éq. 1 de Hughes 2025 est une image non lue : ce test vérifie la correspondance.
2) Applique la convention de Hughes 2025 (P_net = P_loss − P_rad comparé au seuil ITPA DT) aux cas TORAX de A-12.
Sortie : resultats.json (lu par README.md).
"""
import json, os
ICI = os.path.dirname(os.path.abspath(__file__))
A12 = os.path.join(ICI, '..', 'a12_marge_lh')
S_TORAX = 61.37
def martin(n20, B, S, A_eff=2.5):
    return 0.0488 * n20**0.717 * B**0.803 * S**0.941 * (2.0 / A_eff)
# Tableau 1 de Hughes 2025 : (P_in, <n> 1e20, P_net, P_rad, P_net/P_LH)
T1 = [(8.3, 1.0, 7.3, 1.5, 0.56), (8.3, 2.1, 2.9, 6.9, 0.13), (8.3, 2.1, 5.1, 5.8, 0.21),
      (18.3, 1.0, 17.5, 1.8, 1.31), (18.3, 1.4, 16.7, 2.8, 0.99), (18.3, 1.4, 17.1, 2.9, 0.99),
      (18.3, 2.2, 13.0, 7.7, 0.54), (18.3, 2.2, 15.5, 6.4, 0.65)]
res = {'tableau1': []}
for pin, n, pnet, prad, r in T1:
    impl = pnet / r
    m = martin(n, 12.2, S_TORAX)
    # surface qui rendrait Martin égal au seuil implicite
    S_eq = S_TORAX * (impl / m) ** (1 / 0.941)
    res['tableau1'].append(dict(P_in=pin, n_vol=n, P_net=pnet, P_rad=prad, ratio=r, P_LH_implicite=round(impl, 2),
                                P_LH_martin_DT_S61=round(m, 2), ecart_pct=round(100 * (impl / m - 1), 1), S_equivalente=round(S_eq, 1)))
# moyenne pondérée sur les lignes à ratio >= 0,5 (arrondi à 2 chiffres moins pénalisant)
fort = [x for x in res['tableau1'] if x['ratio'] >= 0.5]
res['ecart_moyen_ratio_ge_0_5_pct'] = round(sum(x['ecart_pct'] for x in fort) / len(fort), 1)
res['S_equivalente_moyenne'] = round(sum(x['S_equivalente'] for x in fort) / len(fort), 1)
# 2) cas A-12 dans la convention Hughes
res['a12'] = []
for f in sorted(os.listdir(A12)):
    if not (f.startswith('m_scie') and f.endswith('.json')): continue
    d = json.load(open(os.path.join(A12, f)))
    n_l = d['ne_ligne_m3'] / 1e20
    m_l = martin(n_l, 12.2, d['S_sep_m2'])
    res['a12'].append(dict(cas=f[:-5], P_ICRF=d['P_ICRF_MW'], P_net=round(d['P_sep_MW'], 2), n_ligne=round(n_l, 3),
                           P_LH_DT_ligne=round(m_l, 2), P_net_sur_P_LH=round(d['P_sep_MW'] / m_l, 3),
                           P_net_sur_P_LH_paroi_metal_moins16pc=round(d['P_sep_MW'] / (0.84 * m_l), 3)))
# densité PRD déduite de l'énoncé de Hughes : n_th,min ≈ 1,9e20 ≈ 60 % de la densité H-mode du PRD
n_prd = 1.9 / 0.60
res['n_PRD_deduite_1e20'] = round(n_prd, 2)
res['P_LH_DT_n_PRD'] = round(martin(n_prd, 12.2, S_TORAX), 2)
res['P_LH_DT_n_thmin'] = round(martin(1.9, 12.2, S_TORAX), 2)
for nom, psep in [('TORAX_A12', 24.00), ('Creely2020', 28.96)]:
    res[f'P_net_{nom}_sur_P_LH_DT_n_PRD'] = round(psep / res['P_LH_DT_n_PRD'], 3)
json.dump(res, open(os.path.join(ICI, 'resultats.json'), 'w'), indent=1, ensure_ascii=False)
print(json.dumps(res, indent=1, ensure_ascii=False))
