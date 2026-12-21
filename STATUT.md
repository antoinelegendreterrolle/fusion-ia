# Statut du projet

Mis à jour : 2026-12-21 02:45

## Où on en est
- **Couche 0D (PROCESS)** : 55 campagnes revenues de GitHub Actions. SPARC, ITER et ARC sont validés (A-02 à A-04) : ITER Pfus +3,9 %, Q −0,7 % ; SPARC Pfus −7,7 %, Q −10,8 % (tolérance 15 %) ; ARC par écart expliqué terme par terme. Les conclusions 0D restent marquées **provisoires** tant qu'Antoine n'a pas statué (règle 3, PR #1).
- **ARC sur la base Wesson (A-04e, A-04f, campagnes 052 et 055, provisoire)**. Avec le profil de courant de Wesson que PROCESS calcule lui-même (sans calage), à Pfus 525 MW : Q 12,9 (−5,0 % sur 13,6), 40,6 MW injectés (+5,3 %), bootstrap 0,61 (−3,0 %). Seuls écarts au-delà de 5 % : H98 ≈ 2,0 (publié 1,8) et le βN de PROCESS (+24 %, dont la pression des α rapides que le βN publié ne compte pas : +3 à +7 % en thermique, estimation). Les quatre lectures de la géométrie ont maintenant une fenêtre à ±15 %. `arc_wes_IN.DAT` est la base ARC à utiliser.
- **Couche 1,5D (TORAX 2.0.0)** : cas publié ITER L-mode reproduit à ≤ 1,5 % (A-10). SPARC avec QLKNN (A-11c, provisoire) : Q 11,1 contre 9,0 pour TRANSP + TGLF (+23 %). Marge L–H de SPARC (A-12, provisoire) : Psep ≈ 0,75 × le seuil au point nominal.
- **Machine de 400 MWe** (provisoire) : cohérence 0D/1,5D à H ≈ 0,77, soit R0 ≈ 10,3 m (+24 %) et coût ≈ +44 % (043). En coût d'investissement (048) : densité ×2 : −19 % ; q95 jusqu'à 2,0 : −9 % ; H 1,0 : +13 %.
- **Champ des bobines TF en Nb3Sn : ligne close** (campagnes 050-054, provisoire) : le champ crête plafonne entre 11 et 12 T (au plus 11,995 T en 053, 11,825 T en 054), loin de 14 T, même avec la bobine, le solénoïde central, q95 et les marges en température relâchés. Abaisser les marges de 1,5 à 0,75 K ne rend que 0,15 à 0,62 % de R0. Ce qui réduit la machine, c'est le plasma (q95) et la Tresca du solénoïde (R0 −6,8 %, mais +2,6 % de coût sur la branche à 200 MW d'injection). Aller plus haut en champ demanderait du REBCO, que PROCESS ne fait pas tourner ici.
- **Tritium** (fiche V-03, validée) : 56 kg brûlés par an et par GW de fusion, pour un stock mondial d'environ 20 kg ; TBR requis ≈ 1,01-1,82.

## Suite prévue
- A-04g : refaire à la main la décomposition du H98 d'ARC et le βN thermique sur la base Wesson.
- Campagne 056 en calcul (A-05i10) : les gains de la densité ×2 et de q95 2,0 en coût s'additionnent-ils, et la taille minimale de la bobine TF arrête-t-elle le levier q95 ? Analyse à l'exécution suivante.
- A-05i6 (coin de la protection au quench sous H 0,42).
- A-12d (transition L–H dynamique de SPARC) ; T-02 (cycle du tritium).
- Avis d'Antoine attendu : PR #1, levée possible de la mention « provisoire », relecture de la vue 3D (S-02).
- Veille de janvier 2027 (V-07) à la 1re exécution du mois.
