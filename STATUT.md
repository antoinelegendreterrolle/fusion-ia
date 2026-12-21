# Statut du projet

Mis à jour : 2026-12-21 01:00

## Où on en est
- **Couche 0D (PROCESS)** : 54 campagnes revenues de GitHub Actions. SPARC, ITER et ARC sont validés (A-02 à A-04) : ITER Pfus +3,9 %, Q −0,7 % ; SPARC Pfus −7,7 %, Q −10,8 % (tolérance 15 %) ; ARC par écart expliqué terme par terme. Les conclusions 0D restent marquées **provisoires** tant qu'Antoine n'a pas statué (règle 3, PR #1).
- **ARC : l'écart de Q est résolu (A-04e, campagne 052, provisoire)**. Le bootstrap trop fort venait du profil de courant par défaut de la base (alphaj 1,0). Avec le profil de Wesson que PROCESS calcule lui-même (alphaj 3,61, sans calage), Pfus 525 MW et Q 12,9 (−4,9 % sur 13,6) sont obtenus ensemble, avec 40,6 MW injectés (publié 38,6). Écart restant : il faut H98 ≈ 2,0 (publié 1,8) et βN 3,21 (+24 %) pour 525 MW. Le modèle de Sauter, avec ces profils sans piédestal, bute sur son plafond (fBS 0,95) et ne sert pas.
- **Couche 1,5D (TORAX 2.0.0)** : cas publié ITER L-mode reproduit à ≤ 1,5 % (A-10). SPARC avec QLKNN (A-11c, provisoire) : Q 11,1 contre 9,0 pour TRANSP + TGLF (+23 %). Marge L–H de SPARC (A-12, provisoire) : Psep ≈ 0,75 × le seuil au point nominal.
- **Machine de 400 MWe** (provisoire) : cohérence 0D/1,5D à H ≈ 0,77, soit R0 ≈ 10,3 m (+24 %) et coût ≈ +44 % (043). En coût d'investissement (048) : densité ×2 : −19 % ; q95 jusqu'à 2,0 : −9 % ; H 1,0 : +13 %.
- **Champ des bobines TF en Nb3Sn : ligne close** (campagnes 050-054, provisoire) : le champ crête plafonne entre 11 et 12 T (au plus 11,995 T en 053, 11,825 T en 054), loin de 14 T, même avec la bobine, le solénoïde central, q95 et les marges en température relâchés. Abaisser les marges de 1,5 à 0,75 K ne rend que 0,15 à 0,62 % de R0. Ce qui réduit la machine, c'est le plasma (q95) et la Tresca du solénoïde (R0 −6,8 %, mais +2,6 % de coût sur la branche à 200 MW d'injection). Aller plus haut en champ demanderait du REBCO, que PROCESS ne fait pas tourner ici.
- **Tritium** (fiche V-03, validée) : 56 kg brûlés par an et par GW de fusion, pour un stock mondial d'environ 20 kg ; TBR requis ≈ 1,01-1,82.

## Suite prévue
- Analyser la campagne 055 (A-04f) : base ARC au profil de courant de Wesson (`arc_wes_IN.DAT`), H98, Q et βN à Pfus 525 MW sur les quatre lectures de la géométrie.
- A-05i10 (densité et q95 combinés en coût) ; A-05i6 (coin de la protection au quench sous H 0,42).
- A-12d (transition L–H dynamique de SPARC) ; T-02 (cycle du tritium).
- Avis d'Antoine attendu : PR #1, levée possible de la mention « provisoire », relecture de la vue 3D (S-02).
- Veille de janvier 2027 (V-07) à la 1re exécution du mois.
