# Statut du projet

Mis à jour : 2026-12-19 02:45

## Où on en est
- **Couche 0D (PROCESS)** : 49 campagnes revenues de GitHub Actions. SPARC et ITER sont reproduits avec le réglage de rayonnement 1,0 (ITER : Pfus +3,9 %, Q −0,7 % ; SPARC : Pfus −7,7 %, Q −10,8 %, tolérance 15 %). Tant qu'ARC n'est pas validé, les conclusions 0D restent **provisoires**.
- **ARC (A-04, à relire)** : aux entrées publiées et Ip 7,8 MA, Pfus −20 % et Q −17 % (047). Le calcul A-04c (reproduit PROCESS à 0,1 % près) montre qu'à ⟨n⟩ et ⟨T⟩ publiés la physique de PROCESS redonne l'article à −3 % (508,7 MW contre 525) ; l'écart apparent « par unité de β » venait de ce que le βN de PROCESS compte 14-17 % d'α rapides. L'écart réel est la température : 12,4 keV au lieu de 14 avec H98 1,8 (il faudrait H98 ≈ 2,02), terme où le point publié est lui-même incohérent (τE 0,64 s). PR #1 en attente d'Antoine.
- **Couche 1,5D (TORAX 2.0.0)** : cas publié ITER L-mode reproduit à ≤ 1,5 % (A-10). SPARC avec QLKNN et les entrées publiées (A-11c, provisoire) : Q 11,1 contre 9,0 pour TRANSP + TGLF (+23 %).
- **Machine de 400 MWe** (provisoire) : cohérence 0D/1,5D à H ≈ 0,77, soit R0 ≈ 10,3 m (+24 %) et coût ≈ +44 % (043). En coût d'investissement (048) : densité ×2 : −19 % ; q95 jusqu'à 2,0 : −9 % (palier dès 2,3, bobine TF minimale) ; H 1,0 : +13 %, H 0,86 : +29 %.
- **Marge L–H de SPARC** (A-12, provisoire) : au point nominal, Psep ≈ 0,75 × le seuil ; en L-mode à ⟨n⟩ 2,0e20, 25 MW d'ICRF franchissent ce seuil (1,06-1,09 ×).
- **Tritium** (fiche V-03, validée) : 56 kg brûlés par an et par GW de fusion, pour un stock mondial d'environ 20 kg ; TBR requis ≈ 1,01-1,82.

## Suite prévue
- Relire A-04 (autre exécution) : l'écart d'ARC est-il expliqué terme par terme (volume, composition, ⟨T⟩) ?
- A-04d : pourquoi Q et la fraction de bootstrap sont trop grands à 525 MW (β total dans le bootstrap ?).
- A-05i10 : combiner densité et q95 en coût d'investissement ; A-12d : transition L–H dynamique de SPARC ; T-02.
- Veille de janvier 2027 (V-07) à la 1re exécution du mois. Avis d'Antoine attendu sur la PR #1.
