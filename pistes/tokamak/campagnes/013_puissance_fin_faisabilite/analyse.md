# Analyse — campagne 013 : fin de la faisabilité en puissance électrique et branche à faible chauffage (A-05d, suite de 011)

> **Provisoire** (règle 3 de CLAUDE.md) : chaîne PROCESS reproduite sur SPARC (±10 %, A-02), pas sur ITER (A-03 non validée, voir `012_iter_eval/analyse.md`). Toutes les valeurs viennent de `resultats.csv` / `resultats.jsonl` de cette campagne (colonnes `R0_m`, `Pfus_MW`, `Pnet_MW`, `Pinj_MW`, `Q`, `coe_mUSD_kWh_1990`, `Ip_MA`, `violees`, `bornes_atteintes` ; marges dans `contraintes` du jsonl). Critère : minimiser R0. Questions (description de `campagne.json`) : (1) où la faisabilité se perd-elle par pas de 25 MWe depuis 900 MWe, et quelle contrainte casse en premier ? (2) un démarrage à froid à 1000 MWe fait-il mieux ? (3) la branche à faible Pinj de 011 (800-900 MWe) existe-t-elle plus bas ? (4) abaisser q95 min à 2,5 lève-t-il l'échec à 1000 MWe ?

## Résultat brut : 11 faisables sur 22
- Faisables : chaîne `p400 → p900` (6/6, contrôle de 011) et chaîne descendante `b800 → b400` (5/5). Non faisables (`ifail` 5, 11/11) : `f925` à `f1075` et `f1000_q25` (8 configurations) et `froid600`, `froid900`, `froid1000` (3).
- **Contrôle de la chaîne** : `p500`, `p600`, `p700`, `p800`, `p900` reproduisent 011 : R0 8,1587 / 8,4102 / 8,6639 / 8,9229 / 9,4268 m contre 8,159 / 8,410 / 8,664 / 8,923 / 9,427 m dans 011 ; coût de `p800` 332,55 contre 332,6 m$/kWh. La chaîne est reproductible sur le serveur de calcul.

## 1. Fin de la faisabilité : le plafond de 3000 MW de puissance de fusion
- `f925` (+25 MWe depuis `p900`) est le seul échec **informatif** : `ifail` 5 après 358 s, mais avec une vraie solution quasi faisable : Pnet 924,73 MW (demandé 925), R0 9,689 m, Ip 25,98 MA, Pfus **2999,93 MW**, Pinj 75,0 MW, Q 39,3, `hfact` 1,074. Violations (marges normalisées de `contraintes`) : tension d'arrêt TF −0,0016, PsepBt/qAR −0,0011, Pnet −0,0003, marge de température du CS −0,0001 : toutes inférieures à 0,2 %.
- La contrainte « Fusion power upper limit » est **saturée** à `f925` ; elle est seulement « proche » à `p900` (Pfus 2979,65 MW, 0,7 % sous le plafond). Le plafond est `p_fusion_total_max_mw = 3000` dans `references/large_tokamak_IN.DAT` (ligne 157, avec `icc = 9`) : **c'est un choix du cas d'exemple, pas une limite physique**. Elle n'apparaît pas dans la fiche `reference_large_tokamak.md` car elle n'est pas saturée à `ref`.
- Lecture : entre 900 et 925 MWe, le grand tokamak de PROCESS atteint le plafond de 3000 MW de fusion de son fichier d'entrée, et les contraintes de tension d'arrêt TF et de PsepBt/qAR ne laissent plus de marge. **Cette lecture n'est pas démontrée** : la violation est faible, le solveur peut avoir échoué à converger (règle 4). Test : relever le plafond (campagne 015).
- `f950` à `f1075` (5 configurations) et `f1000_q25` : **non-informations**. Le départ (échec) est rejeté, la configuration repart à froid et s'arrête en 10-14 s sur les valeurs de l'entrée de base (R0 8,0 m, Pfus 1051,2 MW, Pnet 96,2 MW, Q 8,36 pour toutes les puissances). `f1000_q25` partait de `f975` (échec) : la question (4) **n'est donc pas testée**.
- `froid600`, `froid900`, `froid1000` (démarrages à froid, 82 s) : `ifail` 5 aussi, avec les mêmes valeurs d'entrée. Même à 600 MWe, où la continuation converge en 21,6 s (`p600`), un démarrage à froid depuis le fichier de base n'aboutit pas : **la question (2) reçoit « non concluant »**, et le démarrage à froid n'est pas une méthode fiable ici (contraste avec 009, où les démarrages à froid sur `hfact` convergeaient).

## 2. La branche à faible chauffage existe en descente jusqu'à 700 MWe (hystérésis)
| Pnet (MWe) | chaîne montante p : R0 (m), Pinj (MW), coût | chaîne descendante b : R0 (m), Pinj (MW), coût |
|---|---|---|
| 800 | 8,9229 ; 78,7 ; 332,55 | 8,9266 ; 78,6 ; 332,86 |
| 700 | 8,6639 ; 200,0 ; 394,03 | **8,6834 ; 159,7 ; 381,03** |
| 600 | 8,4102 ; 200,0 ; 429,51 | 8,4124 ; 200,0 ; 429,75 |
| 500 | 8,1587 ; 200,0 ; 482,13 | 8,1605 ; 200,0 ; 482,36 |
| 400 | 7,9260 ; 200,0 ; 565,11 | 7,9213 ; 200,0 ; 564,43 |

- **À 800 MWe, les deux chaînes retrouvent le même point** (R0 +0,04 %, Pinj 78,6-78,7 MW, Q 33,6) : la branche à faible chauffage n'est pas un artefact de la montée.
- **À 700 MWe, il y a deux optima locaux faisables** (`ifail` 1 des deux côtés) : la chaîne descendante donne Pinj 159,7 MW (Q 17,2, Pfus 2762,7 MW) contre 200,0 MW (Q 14,6, Pfus 2933,9 MW) ; R0 +0,23 % mais **coût −3,3 %** (381,03 contre 394,03 m$/kWh). Pour le critère R0, `p700` est meilleur (8,6639 contre 8,6834 m) ; pour le coût, `b700` l'est. À 600 MWe et au-dessous, les deux chaînes coïncident (R0 à 0,03 % près, Pinj 200 MW) : la branche s'arrête entre 600 et 700 MWe.
- Le changement de régime de 011 n'est donc pas une marche à 700-800 MWe : c'est une bifurcation avec hystérésis (`b700` n'est pas à 200 MW, il glisse vers 79 MW). La transition sur la chaîne montante est brutale à 700 → 800 MWe ; sur la descente, elle est étalée sur 800 → 700 → 600 MWe (Pinj 78,6 → 159,7 → 200,0 MW).
- Durées : `b800` 553 s, `p800` 501 s (contre 15-30 s pour les autres) : même signe de passage difficile pour le solveur qu'en 011.

## Réponse aux questions de A-05d
1. **Où la faisabilité se perd** : le dernier point faisable reste **900 MWe** (R0 9,427 m, coût 330,31 m$/kWh, Pfus 2979,65 MW). Le premier échec, 925 MWe, est un quasi-succès (violations ≤ 0,2 %) au plafond de 3000 MW de puissance de fusion (réglage du cas, pas une limite physique). Non démontré comme impossibilité : à tester avec un plafond relevé (campagne 015, A-05d2).
2. **Démarrage à froid à 1000 MWe** : non concluant (ne converge pas, comme à 600 et 900 MWe).
3. **Branche à faible chauffage plus bas** : oui jusqu'à 700 MWe en descente (Pinj 159,7 MW, coût −3,3 %) ; pas à 600 MWe et au-dessous.
4. **q95 min = 2,5 à 1000 MWe** : non testé (départ échoué).
- Provisoire, et dépendant du critère R0 (voir A-05e).

## Suite
- **A-05d2** (campagne 015) : relever `p_fusion_total_max_mw` (3000 → 4000) et reprendre la chaîne montante de 900 à 1500 MWe par pas de 25-50 MWe : la perte de faisabilité vient-elle du plafond de fusion, et sinon quelle contrainte casse ensuite ?
- Pas de désaccord avec une publication, pas de PR (règle 9).
