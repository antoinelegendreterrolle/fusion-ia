# Statut du projet

Mis à jour : 2026-12-19 23:50

## Où on en est
- **Couche 0D (PROCESS)** : 49 campagnes revenues de GitHub Actions. SPARC, ITER et maintenant ARC sont validés (A-02 à A-04) : ITER Pfus +3,9 %, Q −0,7 % ; SPARC Pfus −7,7 %, Q −10,8 % (tolérance 15 %) ; ARC par écart expliqué terme par terme. Les conclusions 0D restent marquées **provisoires** tant qu'Antoine n'a pas statué (règle 3, PR #1).
- **ARC (A-04, validé avec réserves)** : à Ip 7,8 MA et H98 1,8 publiés, Pfus −20 % = volume −2 % × composition non publiée −3 % × température −16 %. Le terme de température vaut H98 ×1,12 : le H98 publié compte la perte comme Pα + Pext (143 MW), alors que PROCESS soustrait 22 MW de rayonnement de cœur et n'injecte que 28 MW (bootstrap plus grand) ; IPB98 refait à la main colle à PROCESS à 0,1 %. Le τE publié (0,64 s) reste incohérent (PR #1). Aimant ARTIFICIEL.
- **Couche 1,5D (TORAX 2.0.0)** : cas publié ITER L-mode reproduit à ≤ 1,5 % (A-10). SPARC avec QLKNN et les entrées publiées (A-11c, provisoire) : Q 11,1 contre 9,0 pour TRANSP + TGLF (+23 %).
- **Machine de 400 MWe** (provisoire) : cohérence 0D/1,5D à H ≈ 0,77, soit R0 ≈ 10,3 m (+24 %) et coût ≈ +44 % (043). En coût d'investissement (048) : densité ×2 : −19 % ; q95 jusqu'à 2,0 : −9 % ; H 1,0 : +13 %, H 0,86 : +29 %.
- **Marge L–H de SPARC** (A-12, provisoire) : au point nominal, Psep ≈ 0,75 × le seuil ; en L-mode à ⟨n⟩ 2,0e20, 25 MW d'ICRF franchissent ce seuil (1,06-1,09 ×).
- **Tritium** (fiche V-03, validée) : 56 kg brûlés par an et par GW de fusion, pour un stock mondial d'environ 20 kg ; TBR requis ≈ 1,01-1,82.

## Suite prévue
- Campagne 050 revenue, à analyser (A-05a5) : champ crête TF désormais lu dans PROCESS ; le plateau de champ (≈ 11,0 T sur la base actuelle d'après un test local) tient-il quand on libère le conducteur puis l'épaisseur minimale du bobinage TF ?
- A-04d : pourquoi la fraction de bootstrap d'ARC est trop grande dans PROCESS. Piste écartée : PROCESS utilise bien le β thermique (lecture du code) ; reste à chiffrer la loi de Wilson au point publié.
- A-05i10 : combiner densité et q95 en coût d'investissement ; A-12d : transition L–H dynamique de SPARC ; T-02.
- Avis d'Antoine attendu : PR #1, levée possible de la mention « provisoire », et relecture de la vue 3D du tokamak (S-02, page `tokamak.html` du tableau de bord, statuts lus dans le DESK).
- Veille de janvier 2027 (V-07) à la 1re exécution du mois.
