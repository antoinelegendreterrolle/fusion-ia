# Analyse — campagne 011 : puissance électrique du grand tokamak, jusqu'à la perte de faisabilité (A-05d, R0 libre)

> **Provisoire** (règle 3 de CLAUDE.md) : chaîne PROCESS reproduite sur SPARC (±10 %, A-02), pas sur ITER (A-03, voir `012_iter_eval/analyse.md` : non validée). Toutes les valeurs viennent de `resultats.csv` / `resultats.jsonl` de cette campagne. Critère de la référence : minimiser R0 (`i_figure_merit = 1`). Question : à quelle puissance la faisabilité se perd-elle, quelle contrainte casse en premier, le prix de la puissance suit-il l'économie d'échelle de 001 ?

## Résultat brut : 17 faisables sur 39
- Faisables : série d (350 → 100 MWe, 6/6), série p (400 → 900 MWe, 6/6), série L (500 → 900 MWe, 5/5). Non faisables : p1000 à p2000 et L1000 à L2000 (22 configurations).
- **Contrôle de la chaîne** : p500, p600 et p700 reproduisent 001 : R0 8,1587 / 8,4102 / 8,6639 m (011) contre 8,1590 / 8,4102 / 8,6639 m (001), coût 482,14 / 429,52 / 394,03 contre 482,18 / 429,52 / 394,03 m$/kWh. `p400` diffère de 001 (R0 7,926 m contre 8,000 m ; coût 565,1 contre 555,2) : c'est voulu, la borne basse de R0 (8 m) était saturée en 001 et 011 la relâche à 5 m ; 7,926 m est la valeur de `ref` de 005, 007, 008 et 009. (Correction : le journal du 2026-12-06 disait « p400 identique à 001/p400 », ce n'est vrai que pour la chaîne p500-p700.)
- Les séries p et L donnent les **mêmes** points faisables (par ex. R0 9,4268 m à 900 MWe dans les deux) : la limite de taille imposée (R0 ≤ 12 m) n'est jamais atteinte ; R0 est à 9,43 m à 900 MWe.

## 1. Le prix de la puissance (faisables seulement)
| Pnet (MWe) | R0 (m) | B0 (T) | Pfus (MW) | Q | Pinj (MW) | capex (M$ 1990) | coût (m$/kWh) |
|---|---|---|---|---|---|---|---|
| 100 (d100) | 7,102 | 4,646 | 1355 | 6,8 | 200 | 9103 | 1798 |
| 200 (d200) | 7,388 | 4,810 | 1617 | 8,1 | 200 | 9767 | 975,1 |
| 300 (d300) | 7,667 | 4,993 | 1880 | 9,4 | 200 | 10452 | 701,0 |
| 400 (p400) | 7,926 | 5,173 | 2143 | 10,7 | 200 | 11168 | 565,1 |
| 500 (p500) | 8,159 | 5,359 | 2406 | 12,0 | 200 | 11851 | 482,1 |
| 700 (p700) | 8,664 | 5,715 | 2934 | 14,6 | 200 | 13458 | 394,0 |
| 800 (p800) | 8,923 | 5,534 | 2682 | 33,6 | 78,7 | 12913 | 332,6 |
| 900 (p900) | 9,427 | 5,732 | 2980 | 34,9 | 84,1 | 14400 | 330,3 |

- **R0 dépend peu de la puissance** : de 100 à 900 MWe, la puissance est multipliée par 9, R0 par 1,33 (7,102 → 9,427 m) ; le capex par 1,58 (9103 → 14400). D'où l'économie d'échelle : le coût de l'électricité passe de 1798 (100 MWe) à 565 (400) puis à 330 m$/kWh (900). Au-delà de 700-800 MWe le gain s'essouffle (332,6 → 330,3 de 800 à 900 MWe, −0,7 %).
- **Dans tout le bas de la plage, la puissance injectée est à sa limite de 200 MW** (contrainte « Plasma injected power upper limit » saturée de d100 à p700, 13 configurations sur 17) : une machine de 100 MWe, avec Pfus = 1355 MW et Q = 6,8, injecte quand même 200 MW. C'est un effet du critère (minimiser R0 pousse le chauffage au maximum), pas une nécessité physique : voir 009, où un démarrage à froid trouve un optimum à 75 MW injectés et un coût plus bas de 7-9 %. Le coût élevé à basse puissance est donc une borne supérieure du coût d'une machine de cette taille, pas son minimum (**A-05e**).
- Mêmes contraintes saturées (10 dans les 17 faisables, `verrous.md`) de d100 à p700, plus τα/τE et Pinj (densité, marge de température du CS, Pnet, point chaud, tension d'arrêt, contrainte du boîtier et courant critique TF, durée d'impulsion, PsepBt/qAR, Tresca du CS, τα/τE et Pinj) ; variables bloquées : q95 (min), `dx_tf_turn_steel` (min), `c_tf_turn` (max), `hfact` (max = 1,2). Un seul changement de régime sous 700 MWe : à 150 MWe et au-dessous (d100, d150), τα/τE ≥ 5 cesse d'être saturé et `f_nd_alpha_thermal_electron` est sur sa borne basse (colonne `bornes_atteintes`).

## 2. Changement de régime entre 700 et 800 MWe
- De p700 à p800, la puissance injectée tombe de 200 à 78,7 MW, Q monte de 14,6 à 33,6 et Pfus **baisse** (2934 → 2682 MW) alors que Pnet monte de 100 MWe et R0 de +3,0 % (8,664 → 8,923 m). Le coût baisse de 15,6 % (394,0 → 332,6), le capex de 4,1 %. B0 baisse aussi (5,715 → 5,534 T).
- À p800 la limite de 200 MW n'est plus saturée, `hfact` reste à 1,2, et la borne **haute** de `f_nd_alpha_thermal_electron` est atteinte ; à p900 `hfact` quitte sa borne (1,096) : le confinement supposé n'est plus saturé.
- La durée est de 690 s contre 25-40 s pour les autres points de la chaîne : le solveur a cherché longtemps. Hypothèse (non testée ici) : c'est le même type d'optimum local à faible puissance injectée que celui des démarrages à froid de 009 (Pinj 75 MW, Q ≈ 22), atteint ici parce que l'optimum à 200 MW n'est plus le meilleur. **Question ouverte : cette branche existe-t-elle aussi à 400-700 MWe ?** (campagne 013, remontée de p900 à p400 et démarrages à froid).

## 3. Perte de faisabilité : entre 900 et 1000 MWe (non démontrée comme impossibilité)
- p1000 et L1000 : même point (R0 9,9375 m dans les deux, Pfus 2947 MW, Pinj 75,0 MW, hfact 1,007), `ifail` = 5, `faisable` = False, 34 s. La limite n'est donc pas la borne R0 ≤ 12 m (L1000 a R0 max = 20 m).
- Contraintes **violées** à p1000 (marges de `resultats.jsonl`) : PsepBt/qAR −0,309 (la plus grande), Pnet −0,103 (Pnet = 897 MW pour 1000 demandés), marge de température du CS −0,059, densité de courant BOP du CS −0,043, courant critique TF −0,011, tension d'arrêt TF −0,007. Saturées (|marge| < 0,001) : point chaud TF, Tresca du CS, boîtier TF, durée d'impulsion ; proches : densité, puissance de fusion. Variables sur borne : q95 (3,0), `dx_tf_turn_steel`, `c_tf_turn`, `f_nd_alpha_thermal_electron` (max 0,1). Flux au divertor : q_div 8,57 MW/m² contre 6,50 à p900.
- **Pas une preuve d'infaisabilité (règle 4)** : p1000 est un échec de convergence (`ifail` 5) après un seul pas de +100 MWe depuis p900, alors que la chaîne a besoin de 690 s pour passer de 700 à 800 MWe. Les pas de 25 MWe ou un démarrage à froid n'ont pas été essayés : campagne 013.
- p1100 à p2000 (et L1100 à L2000) sont des **non-informations** : le départ (échec) est rejeté, la configuration repart à froid et s'arrête en 12-13 s avec exactement les valeurs de l'entrée de base (R0 8,0 m, B0 5,7 T, hfact 1,1, Pnet 96,2 MW, Pfus 1051,2 MW pour toutes les puissances demandées, `actives` vide). Ne rien en conclure.

## Réponse aux questions de A-05d
1. Perte de faisabilité : le dernier point faisable testé est **900 MWe** (R0 9,43 m, coût 330,3 m$/kWh) ; le premier échec est 1000 MWe (`ifail` 5), non confirmé (013).
2. À 1000 MWe, la contrainte la plus violée est PsepBt/qAR (−0,309), puis Pnet ; la taille imposée (R0 max) n'est pas en cause.
3. Économie d'échelle : confirmée jusqu'à 700-800 MWe (coût ÷ 4,6 entre 100 et 700 MWe : 1798 → 394,0), puis plate (−0,7 % de 800 à 900) ; l'optimum du coût n'est pas atteint dans la plage : le point à 900 MWe est à peu près au plateau, au sens de ce critère. Provisoire, et dépendant du critère R0 (la branche à faible chauffage de p800 est meilleure en coût que la branche à 200 MW de p700 de 15,6 % : le critère de R0 ne classe pas les machines par coût).

## Limites
- Mono-référence (grand tokamak Nb3Sn), chaîne non validée sur ITER (A-03).
- Optimum local de VMCON : le résultat dépend du point de départ (009) ; un seul démarrage à froid dans 011 (inutilisable, p1100+). Pas de réplique de la branche à faible Pinj à 400-700 MWe.
- Le coût (m$/kWh de 1990) est celui du modèle de coût de PROCESS, non calibré ici.
