# Statut du projet

Mis à jour : 2026-12-23 02:05

## Où on en est
- **Couche 0D (PROCESS)** : 60 campagnes revenues de GitHub Actions et analysées. SPARC, ITER et ARC sont validés (A-02 à A-04) : ITER Pfus +3,9 %, Q −0,7 % ; SPARC Pfus −7,7 %, Q −10,8 % ; ARC par écart expliqué terme par terme. Conclusions 0D encore marquées **provisoires** : la levée de cette mention (règle 3) reste à décider par Antoine, SPARC étant validé avec réserve (A-02c, A-02d, PR #5).
- **SPARC : A-02 validé avec réserve (provisoire)**. Avec les piquages publiés (057), au même Ip : Q −26,5 % / −19,1 %, hors ±15 %. Cause trouvée (A-02d, **PR #5 à vérifier**) : le point publié vient d'un POPCON où W ∼ ⟨n⟩⟨T⟩ (mémo Body, Hasse & Creely 2023, arXiv:2311.05016). En calcul 0D cohérent, à H98 = 1, Q tombe à 6,0-6,9 ; il faut **H98 ≈ 1,10** pour retrouver 140 MW et Q 11. Cela touche la marge de confinement empirique, pas les prédictions à profils (TRANSP/TGLF, TORAX). Convention propre à SPARC (ITER et ARC non concernés, A-02c).
- **ARC sur la base Wesson (provisoire)** : Q 12,9 (−5,0 %), bootstrap 0,61 (−3,0 %) à Pfus 525 MW.
- **Couche 1,5D (TORAX 2.0.0)** : ITER L-mode reproduit à ≤ 1,5 % (A-10). SPARC avec QLKNN : Q 11,1 contre 9,0 pour TRANSP + TGLF (provisoire).
- **Machine de 400 MWe** (provisoire) : cohérence 0D/1,5D à H ≈ 0,77, R0 ≈ 10,3 m, coût ≈ +44 %. Leviers de coût : densité ×2 −19 %, q95 2,0 −9 %, ensemble −21 %. La limite de β (βN thermique 3,6 appliquée, pas 3,0) pèse peu : la relâcher rapporte −1,1 %, mais la durcir à 3,0 coûterait +8 % (059).
- **Champ TF en Nb3Sn : ligne close** (champ crête 11-12 T, provisoire). **Tritium** (V-03) : 56 kg brûlés par an et par GW de fusion, stock mondial ≈ 20 kg.

## Suite prévue
- A-02e : campagne 061 en calcul (SPARC aux piquages publiés, hfact 1,00-1,15) : PROCESS retrouve-t-il Q 11 vers H98 1,06-1,08 comme prévu à la main ?
- A-05i13 : audit de la limite de β dans toutes les bases (3,0 écrit, 3,6 appliqué ; 3,0 réel coûterait 8 %).
- A-05g3 (ITER, τE et ⟨Te⟩) ; A-11i (cohérence 0D/1,5D et piquage de densité prescrit) ; A-12d (L–H de SPARC).
- Avis d'Antoine attendu : PR #5 (convention du POPCON de SPARC, H98 ≈ 1,10) ; critère de reproduction proposé (Pfus et Q ±15 % aux piquages publiés, plus W ±15 % dans la convention de la publication) ; levée ou non de la mention « provisoire » (règle 3) ; relecture de la vue 3D (S-02).
- Veille de janvier 2027 (V-07) à la 1re exécution du mois.
