# Analyse — campagne 086 : le plafond de 1466 MWe à divertor 14 tient-il par pas de 1 MWe ? (A-05f7)

> Statut : **provisoire** (grand tokamak, machine non publiée ; A-04 ARC à faire). Base `references/large_tokamak_rr10_IN.DAT`, limite de divertor 14, `c_tf_turn` ≤ 150 kA. Tous les chiffres viennent de `resultats.csv` / `resultats.jsonl` (47 configurations, 34 faisables), extraits par `../../calculs/a05f7_plafond_div14_pas1/extrait_086.py` → `extrait_086.txt`. Marges : convention du jsonl (négative = violée). « Coût » = `coe_mUSD_kWh_1990`.

## Contrôle : la chaîne de 085 est reproduite à l'identique
- Les 32 configurations communes avec 085 (de `p400` à `j14_1466`) redonnent exactement le même R0 et le même coût (écart maximal 0,0 dans `resultats.csv`) et le même verdict de faisabilité.
- `j14_1466` : faisable, R0 14,33615 m, coût 485,551, `c_tf_turn` 122,7 kA, marge Psep > PLH 0,0035 = valeurs de contrôle annoncées.

## Pas de 1 MWe au-delà de 1466 MWe

| config | départ | faisable | R0 (m) | Pnet (MWe) | coût | marge divertor | marge Jc TF | marge tension de décharge TF |
|---|---|---|---|---|---|---|---|---|
| `j14_1466` | `c14_1460` | oui | 14,33615 | 1466,00 | 485,551 | 0,0000 | 0,0000 | 0,0000 |
| `h14_1465` | `j14_1464` | oui | 14,30813 | 1465,00 | 484,203 | 0,0000 | 0,0000 | 0,0000 |
| `h14_1466` | `h14_1465` | oui | 14,33612 | 1466,00 | 485,549 | 0,0000 | 0,0000 | 0,0000 |
| `m14_1467` | `j14_1466` | **non** (`ifail` 5) | 14,33571 | 1463,63 | — | −0,0062 | −0,0125 | −0,0267 |
| `n14_1468` | `j14_1466` | non (`ifail` 5) | 14,30859 | 1454,70 | — | −0,0280 | −0,0209 | −0,0463 |
| `n14_1469` | `j14_1466` | non (`ifail` 5) | 14,30420 | 1448,29 | — | −0,0447 | −0,0218 | −0,0485 |
| `n14_1470` | `j14_1466` | non (`ifail` 5) | 14,41488 | 1457,97 | — | −0,0246 | −0,0318 | −0,0704 |

- **Plafond confirmé à 1 MWe près : 1466 MWe.** Le pas de +1 MWe depuis le dernier faisable (`m14_1467`) échoue, comme les pas de +2, +3 et +4 MWe (`n14_1468..1470`). La règle 4 est satisfaite : continuation par le plus petit pas utile depuis une solution faisable.
- **Deux chemins mènent au même point.** `h14_1466` (via `j14_1464` puis `h14_1465`, pas de 1 MWe) arrive à R0 14,33612 m et coût 485,549, contre 14,33615 m et 485,551 pour `j14_1466` (via `c14_1460`, pas de 6 MWe) : écart relatif 2e-6 en R0. Le plafond ne dépend pas du chemin.
- **Ce qui casse à 1467 MWe.** `m14_1467` viole surtout la tension de décharge de la bobine TF (−2,67 %), puis la densité de courant critique du supraconducteur TF (−1,25 %), la limite de divertor (−0,62 %), la densité de courant de point chaud TF (−0,29 %) et Pnet (1463,63 MWe, −0,23 %) (`resultats.jsonl`, contraintes de `m14_1467`). À `j14_1466`, toutes ces contraintes sont à marge nulle en même temps (tableau ci-dessus ; `bornes_atteintes` : `dr_cs` au minimum, `f_a_tf_turn_cable_copper` au maximum) : le point est un coin où le solveur n'a plus de degré de liberté. La marge Psep > PLH reste positive (0,0035 à 1466, 0,0088 à `m14_1467`) : la fenêtre de Psep n'est pas ce qui casse au dernier MWe ; ce sont la bobine TF et le divertor ensemble.
- **Configurations inutilisables : 9.** `m14_1468..1476` partent d'un départ non faisable, sont lancées à froid (`campagne.py` : départ non faisable → démarrage à froid) et s'arrêtent toutes sur le même point (R0 8,0 m, Pnet 96,20 MWe), comme les 74 de 085. C'était attendu (entrée déjà au CIMETIÈRE) ; elles ne disent rien de la faisabilité au-delà de 1467.

## Réponse à la question
- Le plafond du grand tokamak à rr 1,0, divertor 14 et `c_tf_turn` ≤ 150 kA est **1466 MWe** (provisoire), confirmé par pas de 1 MWe depuis le dernier faisable et retrouvé par un second chemin.
- Au dernier MWe, la limite vient de la bobine TF (tension de décharge, Jc, point chaud) et du divertor saturés ensemble, avec `dr_cs` et la fraction de cuivre du câble TF sur leurs bornes ; la fenêtre de Psep s'est fermée plus tôt (≈ 1443 MWe, 085) mais n'est plus la contrainte violée en premier.
- Rien de surprenant ni de contraire à une publication : pas de PR. Ligne « plafond à divertor 14 » close.
