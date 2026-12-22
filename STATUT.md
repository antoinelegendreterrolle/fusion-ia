# Statut du projet

Mis à jour : 2026-12-22 16:20

## Où on en est
- **Couche 0D (PROCESS)** : 60 campagnes revenues de GitHub Actions et analysées. SPARC, ITER et ARC sont validés (A-02 à A-04) : ITER Pfus +3,9 %, Q −0,7 % ; SPARC Pfus −7,7 %, Q −10,8 % ; ARC par écart expliqué terme par terme. Conclusions 0D encore marquées **provisoires** : la levée de cette mention (règle 3) reste à décider par Antoine, SPARC étant validé avec réserve (A-02c, A-02d).
- **SPARC : A-02 remis en question (provisoire, PR #3 et #4 fusionnées)**. Avec les piquages publiés (057), au même Ip : Q −26,5 % / −19,1 %, hors ±15 % ; les piédestaux n'arrangent rien (060 : Q −33 à −39 %). Ce n'est pas le rayonnement : PROCESS rayonne autant que le modèle publié (11,3-11,5 contre 11,5-12,3 MW) et l'énergie stockée concorde (22,8 contre 22,0-22,6 MJ). Hypothèse (PR #4) : l'article calcule W avec les moyennes volumiques et la fusion avec les profils ; le code POPCON ouvert de CFS (cfspopcon 9.0.2) fait exactement cela, et met la densité volumique dans IPB98 (H98 0,97-1,005 au point publié). Effet sur le Q ≈ 11 publié à chiffrer (A-02d).
- **ARC sur la base Wesson (provisoire)** : Q 12,9 (−5,0 %), bootstrap 0,61 (−3,0 %) à Pfus 525 MW.
- **Couche 1,5D (TORAX 2.0.0)** : ITER L-mode reproduit à ≤ 1,5 % (A-10). SPARC avec QLKNN : Q 11,1 contre 9,0 pour TRANSP + TGLF (provisoire).
- **Machine de 400 MWe** (provisoire) : cohérence 0D/1,5D à H ≈ 0,77, R0 ≈ 10,3 m, coût ≈ +44 %. Leviers de coût : densité ×2 −19 %, q95 2,0 −9 %, ensemble −21 %. La limite de β (βN thermique 3,6 appliquée, pas 3,0) pèse peu : la relâcher rapporte −1,1 %, mais la durcir à 3,0 coûterait +8 % (059).
- **Champ TF en Nb3Sn : ligne close** (champ crête 11-12 T, provisoire). **Tritium** (V-03) : 56 kg brûlés par an et par GW de fusion, stock mondial ≈ 20 kg.

## Suite prévue
- A-02c question 3 (portée pour ITER, ARC et le grand tokamak ; critère de reproduction fondé sur W et τE·P_loss), puis A-02d : la convention du POPCON publié change-t-elle le Q ≈ 11 de SPARC ?
- A-05i13 : audit de la limite de β dans toutes les bases (3,0 écrit, 3,6 appliqué ; 3,0 réel coûterait 8 %).
- A-05g3 (ITER, τE et ⟨Te⟩) ; A-12d (L–H de SPARC).
- Avis d'Antoine attendu : levée ou non de la mention « provisoire » (règle 3), relecture de la vue 3D (S-02).
- Veille de janvier 2027 (V-07) à la 1re exécution du mois.
