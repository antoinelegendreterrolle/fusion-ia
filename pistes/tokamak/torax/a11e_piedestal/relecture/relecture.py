"""Contre-expertise de la PR #7 (A-11e), indépendante de extraire_rf2020.py / comparer.py.

1. Relit la fig. 6(c) de Rodriguez-Fernandez et al. 2020 (doi:10.1017/S0022377820001075, p. 13)
   avec un étalonnage refait à la main : centres des croix (Q, axe de droite) et graduations.
2. Recalcule Q TORAX = Pfus / (P_ICRF + P_ohm) depuis les profils_*.json de A-11e.
3. Chiffre les hypothèses qui pourraient renverser la conclusion (écart à 1/2 > 30 %).

Usage : python -I relecture.py CHEMIN_DU_PDF  (PDF : https://www.osti.gov/pages/servlets/purl/1705066)
Dépendance : pymupdf (venv jetable).
"""
import json, sys, pathlib
import pymupdf

ICI = pathlib.Path(__file__).resolve().parent
page = pymupdf.open(sys.argv[1])[12]  # p. 13 de l'article

# --- 1. Fig. 6(c) : graduations de l'axe Q (traits noirs à droite du cadre, x 291,1-292,6) -------
ticks_y = sorted({round((g['rect'].y0 + g['rect'].y1) / 2, 2) for g in page.get_drawings()
                  if abs(g['rect'].x0 - 291.1) < 0.05 and abs(g['rect'].x1 - 292.57) < 0.05
                  and 60 < g['rect'].y0 < 192}, reverse=True)
# 6 graduations, étiquettes 0, 2, 4, 6, 8, 10 (la dernière a deux glyphes)
assert len(ticks_y) == 6, ticks_y
pente = (ticks_y[0] - ticks_y[-1]) / 10.0           # pt par unité de Q
Q_de_y = lambda y: (ticks_y[0] - y) / pente
# graduations de l'axe x (traits verticaux sous le cadre, y 189,15-190,61) : 0,5 … 1,0
tx = sorted({round((g['rect'].x0 + g['rect'].x1) / 2, 2) for g in page.get_drawings()
             if abs(g['rect'].y0 - 189.15) < 0.05 and abs(g['rect'].y1 - 190.61) < 0.05
             and 186 < g['rect'].x0 < 292 and g['rect'].width < 0.5})
assert len(tx) == 6, tx
x_de = lambda x: 0.5 + (x - tx[0]) / (tx[-1] - tx[0]) * 0.5
# croix = tracés carrés ~5,1 x 5,1 pt, 12 segments, en couleur
croix = {}
for g in page.get_drawings():
    r, f = g['rect'], g.get('fill')
    if f and max(f) > 0.3 and 4.9 < r.width < 5.3 and 4.9 < r.height < 5.3 and len(g['items']) == 12 \
            and 186 < r.x0 < 291 and 70 < r.y0 < 189:
        croix[round(x_de((r.x0 + r.x1) / 2), 3)] = round(Q_de_y((r.y0 + r.y1) / 2), 3)
print('1. Fig. 6(c) relue : graduations Q', ticks_y, '; x', tx)
for k in sorted(croix):
    print(f'   T_ped/EPED = {k:.3f} : Q publié = {croix[k]:.3f}')
Qpub = {1.0: croix[1.0], 2 / 3: croix[0.667], 0.5: croix[0.5]}

# --- 2. Q TORAX depuis les profils de A-11e --------------------------------------------------------
fich = {1.0: 'profils_scie.json', 2 / 3: 'profils_scie_ttop23.json', 0.5: 'profils_scie_ttop12.json'}
fich_ss = {2 / 3: 'profils_scie_ttop23_sans_scie.json', 0.5: 'profils_scie_ttop12_sans_scie.json'}
T = {k: json.load(open(ICI.parent / v)) for k, v in fich.items()}
print('\n2. Q TORAX recalculé = Pfus / (P_ICRF + P_ohm) (moyennes 4-8 s)')
for k, d in T.items():
    q = d['Pfus_MW_moy2'] / (d['Paux_MW'] + d['Pohm_MW_moy2'])
    print(f"   {k:.3f} : Pfus {d['Pfus_MW_moy2']:.2f} MW, P_ICRF {d['Paux_MW']:.2f}, P_ohm {d['Pohm_MW_moy2']:.2f}"
          f" -> Q {q:.3f} ; publié {Qpub[k]:.3f} ; écart {100 * (q / Qpub[k] - 1):+.1f} %")
d = T[0.5]
Pf, Pa, Po = d['Pfus_MW_moy2'], d['Paux_MW'], d['Pohm_MW_moy2']
Q12 = Pf / (Pa + Po)

# --- 3. Hypothèses de renversement -----------------------------------------------------------------
print('\n3. Hypothèses qui pourraient ramener l\'écart à 1/2 sous 30 %')
# (a) P_ohm de TRANSP au point dégradé. L'écart porte au fond sur Pfus : Pfus publiée = Q_pub (P_ICRF + P_ohm,TRANSP).
seuil = Pf / 0.70 / Qpub[0.5] - Pa
print(f'   (a) écart < 30 % seulement si P_ohm(TRANSP, 1/2) < {seuil:.2f} MW')
# P_ohm TRANSP au point EPED : p. 11 « 1.3 MW of ohmic power » ; Pfus déduite de « 77 % of the alpha power (16.6 MW) »
Pfus_eped = 16.6 / 0.77 * 5
print(f'       Pfus TRANSP EPED déduite de p. 11 : 16,6/0,77 x 5 = {Pfus_eped:.2f} MW ; Q avec 1,3 MW ohmique'
      f' {Pfus_eped / 12.3:.2f}, sans {Pfus_eped / 11:.2f} ; Q publié 9,0 (tableau 3) / {Qpub[1.0]:.2f} (fig. 6c)')
Po_impl = Pfus_eped / Qpub[1.0] - 11
print(f'       P_ohm impliquée par Q fig. 6c au point EPED : {Po_impl:.2f} MW')
r_ohm = Po / T[1.0]['Pohm_MW_moy2']
print(f'       TORAX : P_ohm x {r_ohm:.2f} entre EPED et 1/2 (plasma plus froid) ; appliqué à TRANSP :'
      f' {Po_impl * r_ohm:.2f} à {1.3 * r_ohm:.2f} MW > seuil')
# (b) Q publié pris au sommet du cycle de dents de scie (p. 9 : « Only profiles at the top of the last simulated
#     sawtooth crash are plotted » ; p. 14 : variation de Pfus et Q « about ~10 % during a sawtooth period »)
for dlt in (0.05, 0.10):
    qm = Qpub[0.5] * (1 - dlt)
    print(f'   (b) Q publié = sommet de cycle, moyenne {100 * dlt:.0f} % plus basse : Q moyen publié {qm:.3f},'
          f' écart {100 * (Q12 / qm - 1):+.1f} %')
# (c) dénominateur sans ohmique des deux côtés (convention écartée par A-11e : 140/11,2 = 12,5 MW > 11 MW)
print(f'   (c) Q = Pfus/P_ICRF pour TORAX : {Pf / Pa:.3f}, écart {100 * (Pf / Pa / Qpub[0.5] - 1):+.1f} %'
      f' (POPCON : 140/11,2 = {140 / 11.2:.2f} MW de dénominateur, > 11 MW : convention écartée)')
# (d) critère en rapport Q(1/2)/Q(EPED), insensible à l'écart absolu au point EPED
qe = T[1.0]['Pfus_MW_moy2'] / (T[1.0]['Paux_MW'] + T[1.0]['Pohm_MW_moy2'])
print(f'   (d) rapport Q(1/2)/Q(EPED) : TORAX {Q12 / qe:.3f}, publié {Qpub[0.5] / Qpub[1.0]:.3f},'
      f' écart {100 * (Q12 / qe / (Qpub[0.5] / Qpub[1.0]) - 1):+.1f} %')
# encadrement sans dents de scie
d2 = json.load(open(ICI.parent / fich_ss[0.5]))
q2 = d2['Pfus_MW_moy2'] / (d2['Paux_MW'] + d2['Pohm_MW_moy2'])
print(f'\n4. Sans dents de scie à 1/2 : Q {q2:.3f} ({100 * (q2 / Qpub[0.5] - 1):+.1f} %) ; encadrement'
      f' {Q12:.2f} < {Qpub[0.5]:.2f} < {q2:.2f} : {Q12 < Qpub[0.5] < q2}')
