# Analyse — campagne 021 : verrous à 1400 MWe (A-05d5) et test du redémarrage (A-05c5)

> **Provisoire** (règle 3 de CLAUDE.md) : chaîne reproduite sur SPARC (±10 %, A-02), pas sur ITER (A-03 non validée). Toutes les valeurs viennent de `resultats.csv` / `resultats.jsonl` de cette campagne ; les écarts en % sont calculés à partir de ces valeurs.

## Résultat brut : 32 faisables sur 36
- Non faisables (4, tous `ifail` 5) : `b1400_ns`, `s083`, `s0825`, `s080`.
- **Contrôles** : la chaîne puissance redonne 019 : R0 9,553306 m à `g925`, 11,742937 m à `g1200` (019 : 11,7426, écart 0,003 %), 12,405882 m à `h1250`, 13,839210 m à `h1350` (coût 384,506). La chaîne densité redonne 020 : `dnb084` R0 8,564286 m, Pinj 75,06 MW, coût 571,117.

## Partie 1 (A-05d5) : 1400 MWe n'est pas un mur, et la limite de divertor commande la taille

| config (départ `h1350`, sauf `b1450_all`) | borne relâchée | faisable | R0 (m) | vs `h1350` | coût (m$/kWh) | vs `h1350` | B0 (T) | Ip (MA) | ⟨nₑ⟩ (10¹⁹ m⁻³) |
|---|---|---|---|---|---|---|---|---|---|
| h1350 (1350 MWe) | aucune | oui | 13,839 | — | 384,51 | — | 5,882 | 38,32 | 5,40 |
| b1375 | aucune | oui | 14,291 | +3,3 % | 391,48 | +1,8 % | 5,868 | 39,47 | 5,22 |
| b1400_dr | `dr_cs` min 0,3 → 0,2 m | oui | 14,627 | +5,7 % | 402,39 | +4,7 % | 5,857 | 40,33 | 5,09 |
| b1400_qt | quench max 100 → 200 s | oui | 14,718 | +6,3 % | 434,87 | +13,1 % | 5,855 | 40,56 | 5,06 |
| b1400_ct | `c_tf_turn` max 90 → 150 kA | oui | 14,872 | +7,5 % | 492,71 | +28,1 % | 5,850 | 40,95 | 5,00 |
| b1400_ns | `dr_tf_nose_case` min 0,05 → 0,02 m | non (`ifail` 5) | 14,852 | +7,3 % | 480,24 | +24,9 % | 5,851 | 40,91 | 5,01 |
| **b1400_pd** | **PsepBt/qAR max 10 → 12 MW·T/m** | **oui** | **11,934** | **−13,8 %** | **347,56** | **−9,6 %** | 6,377 | 35,82 | 6,79 |
| b1400_all | les 5 ensemble | oui | 11,881 | −14,2 % | 344,48 | −10,4 % | 6,391 | 35,74 | 6,84 |
| b1375_all | les 5 ensemble (1375 MWe) | oui | 11,652 | −15,8 % | 338,23 | −12,0 % | 6,400 | 35,10 | 6,98 |
| b1450_all (départ `b1400_all`) | les 5 ensemble (1450 MWe) | oui | 12,399 | −10,4 % | 361,16 | −6,1 % | 6,371 | 37,18 | 6,53 |

1. **1375 MWe est faisable avec les bornes d'origine** (`b1375` : R0 14,291 m, coût 391,48). Le dernier point faisable connu sans rien relâcher passe de 1350 à 1375 MWe.
2. **1400 MWe n'est pas un mur** : quatre des cinq bornes, relâchées seules, rendent 1400 MWe faisable. L'échec de 019 (`f1400`, `h1400`, violations < 0,7 %) était un coin où plusieurs bornes saturaient en même temps ; n'importe laquelle donne la marge qui manquait. Parmi les relâchements « d'ingénierie », le moins cher est le solénoïde (`b1400_dr` : coût +4,7 %) ; le temps de quench (+13,1 %) et le courant par spire (+28,1 %) sont faisables mais coûteux.
3. **`b1400_ns`** (nez du boîtier TF à 0,02 m) : `ifail` 5 avec le solveur déplacé (R0 14,852 m) et des violations minimes (τα/τE −0,069 %, Psep > PLH −0,019 %, jsonl `contraintes`) : quasi faisable, non concluant (règle 4), sans intérêt pratique vu les quatre autres.
4. **Le résultat principal est `b1400_pd`** : relever de 20 % la seule limite d'évacuation de puissance au divertor PsepBt/(q95·A·R0) (10 → 12 MW·T/m) donne à 1400 MWe un R0 de 11,934 m, soit **−18,4 % par rapport à `b1400_dr`** (14,627 m, meilleur relâchement d'ingénierie) et −13,8 % par rapport à `h1350` qui produit 50 MWe de moins ; le coût tombe à 347,56 (−13,6 % vs `b1400_dr`), au niveau de `g1200` (348,56). Même effet à 1375 MWe : `b1375_all` 11,652 m contre `b1375` 14,291 m (−18,5 %), coût −13,6 %. Le cas « tout relâché » (`b1400_all`) n'apporte que −0,4 % de R0 de plus que `b1400_pd` : **c'est la limite de divertor qui fixe la taille au-dessus de ~1100 MWe**, les bornes du solénoïde et des bobines TF ne font que s'ajouter.
5. Mécanisme lisible dans les colonnes : à PsepBt/qAR plus haut, le solveur prend un champ plus élevé (B0 6,377 contre 5,857 T), une densité plus haute (6,79 contre 5,09 × 10¹⁹ m⁻³) et un plasma plus petit (Ip 35,82 contre 40,33 MA) ; la charge au divertor calculée monte de 6,21 à 7,59 MW/m² (colonne `q_div_MW_m2`). Dans `b1400_pd`, la contrainte Psep > PLH n'est plus active (elle passe en « proches »), et la limite de densité de courant critique TF et la durée de combustion le deviennent.
6. Rappel : la contrainte PsepBt/qAR est active dans **toutes** les configurations de la chaîne, de `p400` à `h1350` (colonne `actives`) ; 021 ne mesure son prix qu'à 1375-1450 MWe.
7. Au-delà : `b1450_all` est faisable (R0 12,399 m, coût 361,16) ; la fin de faisabilité en puissance avec les bornes relâchées n'est pas atteinte.

## Partie 2 (A-05c5) : le redémarrage n'est pas en cause ; le blocage sous ×0,84 tient aux deux branches

- **`rep084`** (mêmes paramètres que `dnb084`, départ `dnb084`) est **faisable** (`ifail` 1, 16,7 s) : R0 8,561776 m (−0,029 % vs `dnb084`), Pfus 1636,95 MW, coût 570,69 (−0,07 %). Le solveur a un peu bougé (`dr_tf_nose_case` +1,6 %, `dr_tf_wp_with_insulation` −0,16 %, autres variables < 0,07 %) et il a reconverge. **L'hypothèse « le redémarrage `depart_de` est un artefact » est réfutée** : les échecs sans déplacement de 014 à 020 ne viennent pas d'un redémarrage cassé.
- Nuance : le redémarrage ne reconstruit pas exactement l'état. À vecteur solution **identique** (écart relatif 0,0 sur les 19 variables entre `s083` et `dnb086`), la marge du boîtier TF vaut +9,3e-12 dans `dnb086` et +4,4e-4 dans `s083`, celle du courant critique TF +4,3e-10 et +1,0e-4 (jsonl `contraintes`). Une partie de l'état ne passe donc pas par les variables d'itération. L'écart est petit ici (dans le sens favorable), mais il explique l'« anomalie » de 020 (boîtier TF à −0,84 % pour les descendants de `dnb084`).
- **`s083`, `s0825`, `s080`** (départ `dnb086`, branche à 200 MW de chauffage) : `ifail` 5 en 12,1-12,2 s, solution identique à `dnb086` (R0 8,543999 m, Pinj 199,86 MW), seule violation la limite de densité (−3,61 %, −4,24 %, −7,50 %). Comme depuis `dnb084` (016, 018, 020), **le solveur ne fait aucun pas dès que la limite de densité est abaissée sous ×0,84**, quelle que soit la branche de départ.
- Conclusion de A-05c5 : la limite de densité sous ×0,84 reste **non établie** (règle 4), mais le problème n'est ni le pas (018), ni `hfact` ou `c_tf_turn` (020), ni le redémarrage (021), ni la branche de départ (021). Idée nouvelle à tester (voir A-05c6) : relâcher en même temps une contrainte d'égalité qui fige le point (la puissance nette visée de 400 MWe, ou q95 min), ou partir d'un point à plus forte puissance où la densité a de la marge.

## Réponses aux questions
1. **Quelle borne fait passer 1400 MWe ?** Quatre sur cinq, seules : `dr_cs` min (la moins chère, R0 +5,7 %, coût +4,7 % vs 1350 MWe), temps de quench max, `c_tf_turn` max, PsepBt/qAR max ; `dr_tf_nose_case` seule laisse un point quasi faisable.
2. **Laquelle fait le mur ?** Aucune seule. Mais **la limite de divertor PsepBt/qAR est de loin la plus chère** : +20 % sur cette limite = −18 % de R0 et −14 % de coût à 1400 MWe.
3. **Le redémarrage est-il en cause dans les échecs de densité ?** Non (`rep084` faisable).

## Conclusion (provisoire)
Dans ce modèle 0D, la taille d'un grand tokamak de puissance (≥ 1375 MWe) est fixée d'abord par la limite d'évacuation de puissance au divertor (PsepBt/qAR = 10 MW·T/m dans le cas de référence ; choix du cas, voir `fiches/reference_large_tokamak.md`). C'est cohérent avec le classement qualitatif de `docs/VERROUS.md` (divertor ★★★) : pas de désaccord avec une publication, donc pas de PR (règle 9). Ce résultat ne vaut qu'au-dessus de 1350 MWe : son prix à 400 et 900 MWe est à mesurer (A-06, nouvelle unité A-05d6).
