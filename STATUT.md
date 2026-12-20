# Statut du projet

Mis à jour : 2026-12-20 02:55

## Où on en est
- **Couche 0D (PROCESS)** : 51 campagnes revenues de GitHub Actions. SPARC, ITER et maintenant ARC sont validés (A-02 à A-04) : ITER Pfus +3,9 %, Q −0,7 % ; SPARC Pfus −7,7 %, Q −10,8 % (tolérance 15 %) ; ARC par écart expliqué terme par terme. Les conclusions 0D restent marquées **provisoires** tant qu'Antoine n'a pas statué (règle 3, PR #1).
- **ARC (A-04, validé avec réserves)** : à Ip 7,8 MA et H98 1,8 publiés, Pfus −20 % = volume −2 % × composition non publiée −3 % × température −16 %. Le terme de température vaut H98 ×1,12 : le H98 publié compte la perte comme Pα + Pext (143 MW), alors que PROCESS soustrait 22 MW de rayonnement de cœur et n'injecte que 28 MW (bootstrap plus grand) ; IPB98 refait à la main colle à PROCESS à 0,1 %. Le τE publié (0,64 s) reste incohérent (PR #1). Aimant ARTIFICIEL. Bootstrap (A-04d) : la loi de Wilson de PROCESS donne fBS 0,739 au β thermique publié contre 0,63 (+17 %), à cause du profil de courant par défaut (alphaj 1,0 ; il faudrait ≈ 2,8).
- **Couche 1,5D (TORAX 2.0.0)** : cas publié ITER L-mode reproduit à ≤ 1,5 % (A-10). SPARC avec QLKNN et les entrées publiées (A-11c, provisoire) : Q 11,1 contre 9,0 pour TRANSP + TGLF (+23 %). Marge L–H de SPARC (A-12, provisoire) : Psep ≈ 0,75 × le seuil au point nominal ; en L-mode à ⟨n⟩ 2,0e20, 25 MW d'ICRF le franchissent (1,06-1,09 ×).
- **Machine de 400 MWe** (provisoire) : cohérence 0D/1,5D à H ≈ 0,77, soit R0 ≈ 10,3 m (+24 %) et coût ≈ +44 % (043). En coût d'investissement (048) : densité ×2 : −19 % ; q95 jusqu'à 2,0 : −9 % ; H 1,0 : +13 %, H 0,86 : +29 %.
- **Champ des bobines TF en Nb3Sn** (A-05a5 et A-05a6, campagnes 050-051, provisoire) : le champ crête plafonne à 11,0-11,3 T, loin de la limite de 14 T. Lever les bornes du conducteur puis relâcher de 30 % les quatre limites de la bobine (boîtier, courant critique, décharge, point chaud) ne rend au total que −2,2 % de R0 : la taille est fixée par le plasma et le solénoïde central, pas par l'aimant TF.
- **Tritium** (fiche V-03, validée) : 56 kg brûlés par an et par GW de fusion, pour un stock mondial d'environ 20 kg ; TBR requis ≈ 1,01-1,82.

## Suite prévue
- A-05a7 : relâcher le solénoïde central puis q95 depuis la bobine TF relâchée, pour voir si le champ crête monte enfin vers 14 T.
- A-04e : refaire le calage d'ARC avec un bootstrap calé sur le fBS publié (alphaj ≈ 2,8 ou loi de Sauter) pour voir si Q revient dans la tolérance.
- A-05i10 : combiner densité et q95 en coût d'investissement ; A-12d : transition L–H dynamique de SPARC ; T-02.
- Avis d'Antoine attendu : PR #1, levée possible de la mention « provisoire », et relecture de la vue 3D du tokamak (S-02).
- Veille de janvier 2027 (V-07) à la 1re exécution du mois.
