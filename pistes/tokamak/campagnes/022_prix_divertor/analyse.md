# Analyse — campagne 022 : prix de la limite de divertor selon la puissance (A-05d6) et densité ×0,82 avec une deuxième contrainte relâchée (A-05c6)

> **Provisoire** (règle 3 de CLAUDE.md) : chaîne reproduite sur SPARC (±10 %, A-02), pas sur ITER (A-03 non validée). Toutes les valeurs viennent de `resultats.csv` / `resultats.jsonl` de cette campagne ; les écarts en % sont calculés à partir de ces valeurs. Les marges citées sont les marges normalisées de la liste `contraintes` du jsonl.

## Résultat brut : 38 faisables sur 42
- Non faisables (4, tous `ifail` 5 en 11,7-12,1 s) : `c082_pd12`, `c082_p390`, `c082_q29`, `c082_all`.
- **Contrôles** : la chaîne redonne 021 : R0 7,92605 m (`p400`), 9,42683 m (`p900`), 11,7429 m (`g1200`), 13,8392 m (`h1350`) ; `dnb084` R0 8,56428 m, Pinj 75,06 MW.
- Les 15 configurations de divertor sont toutes faisables (`ifail` 1, 12,7-329 s), y compris les 3 à limite abaissée (9,5).

## Partie 1 (A-05d6) : le prix du divertor croît fortement avec la puissance

Limite PsepBt/(q95·A·R0) (`p_div_bt_q_aspect_rmajor_max_mw`) modifiée, départ = point de la chaîne à la même puissance (limite 10). Écarts relatifs à ce point.

| Pnet (MWe) | départ (R0 m ; coût m$/kWh) | 9,5 : R0 / coût | 11 : R0 / coût | 12 : R0 / coût | 14 : R0 / coût |
|---|---|---|---|---|---|
| 400 | `p400` (7,926 ; 565,11) | +0,21 % / +0,21 % | −0,66 % / −0,90 % | −1,23 % / −1,62 % | −2,34 % / −3,13 % |
| 900 | `p900` (9,427 ; 330,32) | +0,56 % / +2,09 % | −1,12 % / −2,36 % | −2,21 % / −3,95 % | −4,27 % / −6,93 % |
| 1200 | `g1200` (11,743 ; 348,56) | +5,94 % / +3,32 % | −7,03 % / −3,51 % | −8,11 % / −6,25 % | −10,18 % / −9,63 % |
| 1350 | `h1350` (13,839 ; 384,51) | (non calculé) | −10,54 % / −6,68 % | −15,86 % / −11,18 % | −17,81 % / −14,67 % |

Valeurs absolues (colonnes `R0_m`, `coe_mUSD_kWh_1990`) : à 14, R0 7,740 / 9,024 / 10,548 / 11,375 m et coût 547,40 / 307,43 / 315,00 / 328,09 aux quatre puissances. Le capital baisse plus que le coût de l'électricité à haute puissance (`capex_MUSD1990` : −14,88 % à `g1200_pd14`, −25,59 % à `h1350_pd14`).

1. **À 400 MWe, le divertor coûte peu** : +40 % sur la limite (10 → 14) ne rend que −2,3 % de R0 et −3,1 % de coût. **À 1350 MWe, le même relâchement rend −17,8 % de R0 et −14,7 % de coût**, soit 7,6 fois plus sur R0. La réponse à la question de A-05d6 est donc : la limite de divertor est active à toutes les puissances (colonne `actives`, y compris à 14 dans les 4 séries), mais elle ne **commande** la taille qu'au-dessus d'environ 1100-1200 MWe ; en dessous, c'est un verrou parmi d'autres.
2. **Le prix n'est pas linéaire à haute puissance** : à 1350 MWe, le premier pas (10 → 11) rend déjà −10,5 % de R0, le suivant (11 → 12) −6,0 % de plus, et 12 → 14 seulement −2,3 % de plus. À 400 et 900 MWe, le gain est à peu près proportionnel au relâchement (≈ −0,6 et −1,1 % de R0 par unité de limite).
3. **Mécanisme : la fenêtre de puissance au séparatrice se ferme.** La contrainte Psep > PLH (puissance au séparatrice au-dessus du seuil de mode H) a une marge de 0,539 à `p400`, 0,149 à `p900`, 2,1e-9 à `g1200` et −3,7e-10 à `h1350` (active aux deux plus hautes puissances, colonne `actives`). Au-dessus de ~1200 MWe, Psep est donc coincée entre une borne basse (PLH) et une borne haute (divertor) : les deux sont actives et le solveur n'a plus que R0 (et B0, ⟨nₑ⟩) pour les concilier. Dès que la limite de divertor est relevée, Psep > PLH se détend : marge 0,0197 (`g1200_pd11`), 0,124 (`g1200_pd12`), 0,033 (`h1350_pd12`), 0,208 (`h1350_pd14`) ; à `h1350_pd11` elle reste active (−1,3e-9), ce qui explique que ce pas ne donne « que » −10,5 %. À 400 et 900 MWe, Psep > PLH n'est jamais active : la limite de divertor n'y est qu'une contrainte d'arbitrage, d'où son faible prix.
4. Ce que le solveur fait de la marge (colonnes) : à haute puissance, champ plus élevé et plasma plus dense et plus petit (`h1350` → `h1350_pd14` : B0 5,881 → 6,317 T, ⟨nₑ⟩ 5,40 → 7,06 × 10¹⁹ m⁻³, Ip 38,32 → 33,83 MA) ; la charge au divertor calculée monte de 6,25 à 8,97 MW/m² (`q_div_MW_m2`). À 400 MWe, B0 et ⟨nₑ⟩ bougent à peine (5,173 → 5,158 T ; 8,30 → 8,47 × 10¹⁹ m⁻³). Avec la limite relevée à 1200-1350 MWe, la densité de courant critique TF et la durée de combustion deviennent actives, et `c_tf_turn` passe de sa borne min à sa borne max (colonne `bornes_atteintes`).
5. **Limite abaissée (9,5)** : faisable aux trois puissances calculées (le solveur a bougé depuis un point qui la violait). Pénalité +0,2 % (400), +0,6 % (900) et **+5,9 % de R0 à 1200 MWe** (12,441 m, coût 360,15, 329 s de calcul) : même asymétrie que vers le haut.
6. Conséquence pour la taille optimale : à 14, le coût minimal reste vers 900 MWe (307,43 contre 315,00 à 1200 et 328,09 à 1350), mais l'écart entre 900 et 1350 MWe passe de +16,4 % (limite 10 : 330,32 → 384,51) à +6,7 % : **la remontée du coût au-dessus de ~1000 MWe vue en 015-021 est surtout due à la limite de divertor.**

## Partie 2 (A-05c6) : relâcher une deuxième contrainte ne débloque pas la densité sous ×0,84

| config (départ `dnb084`, densité ×0,82) | contrainte relâchée en plus | `ifail` | R0 (m) | marge densité | marge de la contrainte relâchée |
|---|---|---|---|---|---|
| c082_pd12 | PsepBt/qAR max 10 → 12 | 5 | 8,56428 | −0,0244 | +0,1667 |
| c082_p390 | Pnet visée 400 → 390 MWe | 5 | 8,56428 | −0,0244 | Pnet +0,0258 |
| c082_q29 | q95 min 3,0 → 2,9 | 5 | 8,56428 | −0,0244 | q95 = 3,0000 (borne non atteinte) |
| c082_all | les trois | 5 | 8,56428 | −0,0244 | +0,1667 et +0,0258 |

- Dans les quatre cas, le vecteur solution est **identique** à celui de `dnb084` (écart relatif maximal 0,0 sur toutes les variables d'itération, jsonl `solution`) : le solveur n'a fait aucun pas. Les relâchements ont bien été pris en compte (marges positives de la contrainte relâchée ; q95 sort de `bornes_atteintes` dans `c082_q29` et `c082_all`), mais ils ne sont pas utilisés.
- Violations au point de départ (identiques dans les 4) : densité −2,44 %, boîtier TF −0,84 %, courant critique TF −0,16 % ; les deux dernières sont l'écart de redémarrage déjà relevé en 020-021 (dans `dnb084` lui-même : +2,6e-11 et +2,9e-10).
- **Hypothèse de A-05c6 réfutée** : le blocage sous ×0,84 ne vient pas d'un manque de degré de liberté sur les contraintes PsepBt/qAR, Pnet ou q95. Avec 021 (`rep084` faisable), on sait maintenant que le solveur repart bien de `dnb084` quand la densité ne change pas, et ne fait aucun pas dès qu'elle est abaissée, quoi qu'on relâche d'autre. La limite de densité sous ×0,84 reste **non établie** (règle 4).
- Piste nouvelle (A-05c7) : changer de branche avant de descendre en densité, en partant d'un point où la fenêtre de puissance est large : chaîne de densité depuis `p400_pd12` (PsepBt/qAR 12, Psep > PLH marge 0,848) et depuis `p900` (branche à faible chauffage, Pinj 84 MW). Si ces chaînes passent sous ×0,84, le mur de `dnb084` est propre à ce point ; sinon, il devient plus probable qu'il soit réel (ou propre à VMCON depuis un point qui viole la densité).

## Réponses aux questions
1. **Le divertor commande-t-il la taille à toutes les puissances ?** Non. Il est actif partout, mais son prix est faible à 400-900 MWe (R0 −2,3 à −4,3 % pour +40 % de limite) et devient dominant au-dessus de ~1200 MWe (−10,2 % à 1200, −17,8 % à 1350), quand la contrainte Psep > PLH devient active à son tour et ferme la fenêtre de Psep.
2. **Le solveur fait-il enfin un pas sous ×0,84 de la limite de densité ?** Non, aucun des quatre relâchements ne le fait bouger.

## Conclusion (provisoire)
Dans ce modèle 0D, la limite de divertor PsepBt/qAR (10 MW·T/m, choix du cas) est le verrou dominant d'un grand tokamak de puissance au-dessus de ~1200 MWe, parce qu'elle s'y combine avec le seuil de mode H ; à 400 MWe elle pèse 8 fois moins sur R0. C'est cohérent avec `docs/VERROUS.md` (divertor ★★★), et précise **à quelle puissance** ce verrou devient dominant ; pas de désaccord avec une publication, donc pas de PR (règle 9). Pour A-06 (relâcher chaque limite de 10 % à la référence de 400 MWe), cela veut dire que le divertor y sortira probablement dans le bas du classement (+10 % ≈ −0,7 % de R0 d'après `p400_pd11`), alors qu'il serait en tête à 1350 MWe : le classement des verrous dépend de la puissance visée.
