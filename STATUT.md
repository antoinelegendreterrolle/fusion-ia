# Statut du projet

Mis à jour : 2026-12-22 02:30

## Où on en est
- **Couche 0D (PROCESS)** : 58 campagnes revenues de GitHub Actions. SPARC, ITER et ARC sont validés (A-02 à A-04) : ITER Pfus +3,9 %, Q −0,7 % ; SPARC Pfus −7,7 %, Q −10,8 % (tolérance 15 %) ; ARC par écart expliqué terme par terme. Les conclusions 0D restent marquées **provisoires** tant qu'Antoine n'a pas statué (règle 3, PR #1).
- **ARC sur la base Wesson (A-04e à A-04g, campagnes 052 et 055, provisoire)**. Avec le profil de courant de Wesson que PROCESS calcule lui-même, à Pfus 525 MW : Q 12,9 (−5,0 % sur 13,6), 40,6 MW injectés (+5,3 %), bootstrap 0,61 (−3,0 %). Les deux écarts restants sont expliqués à la main (A-04g) : le βN thermique vaut 2,69 (+3,9 %), le reste du βN de PROCESS est la pression des α rapides ; le H98 de 2,01 (publié 1,8) vient de la façon de compter P_loss (rayonnement de cœur soustrait : ×1,06 ; convention : ×1,01) et de la température plus haute qu'il faut à ce volume (×1,04), avec un résidu de 0,999. `arc_wes_IN.DAT` est la base ARC à utiliser.
- **SPARC : A-02 remis en question (provisoire, PR #3 à vérifier par Antoine)**. L'accord de Pfus (−7,7 %) reposait sur une densité plus piquée (ν 1,53) que celles publiées par Creely 2020 (ν_ni 1,33, ν_ne 1,43 [à vérifier sur le PDF]). Avec les piquages publiés, au même Ip (campagne 057) : Pfus −19,3 % / −13,7 %, **Q −26,5 % / −19,1 %, hors de la tolérance de 15 %**. Il faut 4,3 % d'Ip en plus pour y revenir. PROCESS reste 11 à 13 % plus froid (⟨Te⟩ volumique) et son τE 15 % plus long que publié.
- **Couche 1,5D (TORAX 2.0.0)** : cas publié ITER L-mode reproduit à ≤ 1,5 % (A-10). SPARC avec QLKNN (A-11c, provisoire) : Q 11,1 contre 9,0 pour TRANSP + TGLF (+23 %). Marge L–H de SPARC (A-12, provisoire) : Psep ≈ 0,75 × le seuil au point nominal.
- **Machine de 400 MWe** (provisoire) : cohérence 0D/1,5D à H ≈ 0,77, soit R0 ≈ 10,3 m (+24 %) et coût ≈ +44 % (043). En coût d'investissement (048, 056) : densité ×2 : −19 % ; q95 jusqu'à 2,0 : −9 % ; H 1,0 : +13 %. Les deux leviers ne s'additionnent pas : ensemble −21 % (et non −26 %), car à densité ×2 la limite de β arrête q95 à 2,74. Cette limite est βN thermique ≤ 3,6 (règle de Wesson, appliquée par défaut par PROCESS) et non le 3,0 écrit dans nos bases, qui était ignoré (campagne 058) ; à densité nominale, le palier de q95 vient de l'encombrement de la bobine TF (le lever : −10,9 % à q95 2,0).
- **Champ des bobines TF en Nb3Sn : ligne close** (campagnes 050-054, provisoire) : le champ crête plafonne entre 11 et 12 T (au plus 11,995 T en 053, 11,825 T en 054), loin de 14 T, même avec la bobine, le solénoïde central, q95 et les marges en température relâchés. Abaisser les marges de 1,5 à 0,75 K ne rend que 0,15 à 0,62 % de R0. Ce qui réduit la machine, c'est le plasma (q95) et la Tresca du solénoïde (R0 −6,8 %, mais +2,6 % de coût sur la branche à 200 MW d'injection). Aller plus haut en champ demanderait du REBCO, que PROCESS ne fait pas tourner ici.
- **Tritium** (fiche V-03, validée) : 56 kg brûlés par an et par GW de fusion, pour un stock mondial d'environ 20 kg ; TBR requis ≈ 1,01-1,82.

## Suite prévue
- A-02c (P2), suite : portée du piquage pour ITER, ARC et le grand tokamak, profil à piédestal, et critère de reproduction à proposer à Antoine.
- A-05i12 : analyser la campagne 059 (limite de β réellement saisie, 3,6 → 5,0 à densité ×2, et coût d'une limite 3,0) ; A-05i13 : audit de la limite de β dans toutes les bases.
- A-05i6 (quench sous H 0,42) ; A-12d (transition L–H de SPARC) ; T-02 (cycle du tritium).
- Avis d'Antoine attendu : PR #3 (SPARC, piquage publié, A-02 hors tolérance), PR #1, levée possible de la mention « provisoire », relecture de la vue 3D (S-02).
- Veille de janvier 2027 (V-07) à la 1re exécution du mois.
