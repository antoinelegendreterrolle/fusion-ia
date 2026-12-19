# Statut du projet

Mis à jour : 2026-12-19 01:05

## Où on en est
- **Couche 0D (PROCESS)** : 49 campagnes revenues de GitHub Actions. SPARC et ITER sont reproduits avec le réglage de rayonnement 1,0 (ITER : Pfus +3,9 %, Q −0,7 % ; SPARC : Pfus −7,7 %, Q −10,8 %, tolérance 15 %). **ARC (A-04, campagnes 047 et 049, provisoire, à relire)** : aux entrées publiées et Ip calé sur 7,8 MA, Pfus −20 % et Q −17 % ; le critère de 15 % n'est tenu qu'avec 3 % d'hélium (hypothèse non publiée : Pfus −11,5 %, Q −4,1 %) ou un confinement H98 1,88-1,96 au lieu de 1,8. Pfus et Q ne peuvent pas être retrouvés ensemble : pour 525 MW, PROCESS demande βN 3,0-3,2 contre 2,59 publié. Demande de vérification ouverte (PR #1). Tant qu'ARC n'est pas validé, les conclusions 0D restent **provisoires**.
- **Couche 1,5D (TORAX 2.0.0)** : cas publié ITER L-mode reproduit à ≤ 1,5 % (A-10). SPARC avec QLKNN et les entrées publiées (A-11c, provisoire) : Q 11,1 contre 9,0 pour TRANSP + TGLF (+23 %).
- **Machine de 400 MWe cohérente entre 0D et 1,5D** (A-11g, A-11h, provisoire) : au point 0D (H = 1,2 supposé), TORAX avec dents de scie ne donne que 463 MW de fusion contre 1625 ; l'écart s'annule à **H ≈ 0,77 : R0 ≈ 10,3 m (+24 %), coût ≈ +44 %** (campagne 043).
- **Verrous de la machine de 400 MWe en coût d'investissement** (A-05i9, campagne 048, provisoire) : en optimisant le coût, la machine reste sur la branche de chauffage la moins chère (75 MW) et les sauts de 044 disparaissent. Par rapport à l'optimum de coût : **densité ×2 : −19 %** ; q95 jusqu'à 2,0 : −9 %, avec un palier dès 2,3 quand la bobine TF atteint ses dimensions minimales ; confinement H 1,0 : +13 %, H 0,86 : +29 %. Sur une même branche, optimiser la taille ou le coût donne la même machine (±0,2 %).
- **Marge L–H de SPARC** (A-12, A-12b, A-12c, provisoire) : au point nominal, la puissance qui traverse la séparatrice ne vaut que 0,75 × le seuil (convention de l'équipe SPARC) ; en L-mode à ⟨n⟩ 2,0e20, 25 MW d'ICRF franchissent ce seuil (1,06-1,09 ×), pas le minimum du seuil théorique EPFL (0,95-0,98 ×).
- **Tritium** (fiche V-03, validée) : 56 kg de tritium brûlés par an et par GW de fusion, pour un stock mondial d'environ 20 kg ; TBR requis ≈ 1,01-1,82.

## Suite prévue
- Relire A-04 (ARC) par une autre exécution et attendre l'avis d'Antoine sur la PR #1.
- A-04c : isoler pourquoi PROCESS donne moins de fusion par unité de pression qu'ARC publié (profils, Ti/Te, alphas rapides, définition de βN).
- A-05i10 : combiner densité et q95 en coût d'investissement, et tester le palier « bobine TF minimale ».
- A-12d : transition L–H dynamique de SPARC ; T-02 (cycle du tritium).
- Veille de janvier 2027 (V-07) à la 1re exécution du mois.
