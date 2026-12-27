"""A-12g : facteur d'hystérésis mesuré (P_HL/P_LH) face à celui qu'exige le nominal de SPARC.

Sources :
- Thomas, Groebner, Burrell, Osborne, Carlstrom, « The back transition and hysteresis effects in DIII-D »,
  rapport GA-A22697 (1997), https://www.osti.gov/servlets/purl/639746 (publié : PPCF 40 (1998) 707).
  Résumé p. iv : « PHL/PLH = 35%-70% » ; éq. (1) p. 1 : PSEP = PAUX + POH - PCORE - d(WP)/dt ;
  p. 4 : choc 92091 « sustaining power being only 15%-20% of the threshold power », densité ligne
  2,35e19 (aller) et 4,48e19 m^-3 (retour) (légende de la fig. 2) ; dérive favorable : « about a factor of two ».
- Rapports au seuil du nominal de SPARC à 11 MW : torax/a12e_hysteresis/README.md (tableau l. 59 ; seuils.txt).
Les rapports η de Thomas sont pris entre densités différentes. Pour les comparer à l'hystérésis à densité
fixe de TORAX (A-12f : seuil de retour h × P_LH(n̄e(t))), on ramène P_LH à la densité du retour avec
l'exposant en densité de Martin 2008 (0,717) ou de l'éq. (6) de Delabie 2026 (1,07).
"""

requis = {  # rapport P/P_seuil du nominal de SPARC à 11 MW (A-12e)
    "TC-26 éq. (6), P_net, D = 1": 0.728,
    "Hughes 2025 (Martin x 2/A_eff), P_net": 0.782,
}
eta_resume = (0.35, 0.70)          # DIII-D, résumé p. iv
eta_92091 = (0.15, 0.20)           # DIII-D choc 92091, p. 4
n_aller, n_retour = 2.35, 4.48     # 1e19 m^-3, légende fig. 2

print("1. Bande publiée (DIII-D, Thomas 1997, convention P_SEP = P_net) : eta = %.2f-%.2f" % eta_resume)
for nom, r in requis.items():
    print(f"   requis {r:.3f} ({nom}) : tenue si eta <= {r:.3f} -> bande entière en dessous : {eta_resume[1] <= r}"
          f" ; marge au haut de bande {r - eta_resume[1]:+.3f}")
print()
print("2. Correction de densité du choc 92091 (eta brut 0,15-0,20, n 2,35 -> 4,48e19)")
for nom, a in (("Martin 2008", 0.717), ("Delabie 2026 éq. (6)", 1.07)):
    f = (n_retour / n_aller) ** a
    lo, hi = (e / f for e in eta_92091)
    print(f"   {nom} (n^{a}) : P_LH(n_retour)/P_LH(n_aller) = {f:.3f} -> eta à densité fixe = {lo:.3f}-{hi:.3f}")
print()
print("3. Sans hystérésis (eta = 1 ; JET-ILW et ASDEX Upgrade, parois métalliques, qualitatif) :")
for nom, r in requis.items():
    print(f"   {nom} : rapport {r:.3f} < 1 -> H-mode perdue à 11 MW")
