# Statut du projet

Mis à jour : 2026-12-23 04:55

## Où on en est
- **Couche 0D (PROCESS)** : 61 campagnes revenues de GitHub Actions et analysées. SPARC, ITER et ARC sont validés (A-02 à A-04) : ITER Pfus +3,9 %, Q −0,7 % ; SPARC Pfus −7,7 %, Q −10,8 % ; ARC par écart expliqué terme par terme. Conclusions 0D encore marquées **provisoires** : la levée de cette mention (règle 3) reste à décider par Antoine, SPARC étant validé avec réserve (A-02c, A-02d, PR #5).
- **SPARC : A-02 validé avec réserve (provisoire)**. Avec les piquages publiés (057), au même Ip : Q −26,5 % / −19,1 %, hors ±15 %. Cause trouvée (A-02d, **PR #5 à vérifier**) : le point publié vient d'un POPCON où W ∼ ⟨n⟩⟨T⟩ (mémo Body, Hasse & Creely 2023, arXiv:2311.05016). En calcul 0D cohérent, à H98 = 1, Q tombe à 6,0-6,9 ; il faut **H98 ≈ 1,10** pour retrouver 140 MW et Q 11. **PROCESS confirme le calcul à la main** (061, A-02e) : avec un seul piquage de densité (0,33-0,43), Pfus 140 MW et Q 11 reviennent ensemble à hfact 1,042-1,068, à moins de 0,02 de la prédiction ; le 1,10 (ne et ni piqués différemment) reste à vérifier par un second outil (A-02f). Cela touche la marge de confinement empirique, pas les prédictions à profils (TRANSP/TGLF, TORAX). Convention propre à SPARC : pour ITER, A-05g3 vérifie que ⟨Te⟩ et ⟨ne⟩ publiés sont volumiques comme dans PROCESS (n ligne/volumique 1,015) ; son τE −7 % vient de P_loss +10 % (95,5 contre 86,7 MW), H98 implicite 1,02-1,03.
- **ARC sur la base Wesson (provisoire)** : Q 12,9 (−5,0 %), bootstrap 0,61 (−3,0 %) à Pfus 525 MW.
- **Couche 1,5D (TORAX 2.0.0)** : ITER L-mode reproduit à ≤ 1,5 % (A-10). SPARC avec QLKNN : Q 11,1 contre 9,0 pour TRANSP + TGLF (provisoire).
- **Machine de 400 MWe** (provisoire) : cohérence 0D/1,5D à H ≈ 0,77, R0 ≈ 10,3 m, coût ≈ +44 %. Leviers de coût : densité ×2 −19 %, q95 2,0 −9 %, ensemble −21 %. La limite de β (βN thermique 3,6 appliquée, pas 3,0) pèse peu : la relâcher rapporte −1,1 %, mais la durcir à 3,0 coûterait +8 % (059). Audit (A-05i13) : les reproductions SPARC, ITER, ARC n'en approchent jamais (βN thermique ≤ 2,92) ; les leviers densité/q95/hfact tournent à βN thermique 3,0-3,6, donc dépendent de ce choix.
- **Champ TF en Nb3Sn : ligne close** (champ crête 11-12 T, provisoire). **Tritium** (V-03) : 56 kg brûlés par an et par GW de fusion, stock mondial ≈ 20 kg.

## Suite prévue
- A-05g4 (SPARC, fusion par unité de pression aux piquages publiés) ; A-11i (cohérence 0D/1,5D et piquage de densité prescrit) ; A-12d (L–H de SPARC) ; A-02f (H98 ≈ 1,10 de SPARC avec ne et ni piqués différemment, par un second outil).
- Avis d'Antoine attendu : PR #5 (convention du POPCON de SPARC, H98 ≈ 1,10) ; critère de reproduction proposé (Pfus et Q ±15 % aux piquages publiés, plus W ±15 % dans la convention de la publication) ; levée ou non de la mention « provisoire » (règle 3) ; limite de β des bases (A-05i14 : écrire 3,6 explicitement, ou passer à une valeur sourcée comme 3,0 et recalculer les leviers) ; relecture de la vue 3D (S-02).
- Veille de janvier 2027 (V-07) à la 1re exécution du mois.
