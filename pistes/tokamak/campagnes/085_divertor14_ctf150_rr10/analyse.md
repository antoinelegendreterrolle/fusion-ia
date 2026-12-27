# Analyse — campagne 085 : divertor 14 avec `c_tf_turn` ≤ 150 kA sur la base rr 1,0 (A-05f6)

> Statut : **provisoire** (grand tokamak, machine non publiée ; A-04 ARC à faire). Base `references/large_tokamak_rr10_IN.DAT` (β total). Tous les chiffres viennent de `resultats.csv` / `resultats.jsonl` (158 configurations, 74 faisables), extraits par `../../calculs/a05f6_divertor14_rr10/extrait_085.py` → `extrait_085.txt`. Marges : convention du jsonl (négative = violée). « Coût » = `coe_mUSD_kWh_1990`.

## Contrôles : 034 reproduite sur la nouvelle base
- Les 39 configurations faisables communes avec 034 (tronc, divertor 12, divertor 14, `c14_1390`, `c14_1400`) redonnent le même R0 à ≤ 4e-5 près (relatif) dès `r600` ; seuls `p400` (+5,3 %) et `r500` (+0,13 %) diffèrent (point de départ à froid, sans conséquence en aval).
- Divertor 12 : `k12_1296` faisable (R0 14,20531 m, coût 478,802), `k12_1297..1300` non faisables, comme en 034 → **plafond 1296 MWe confirmé**.
- Divertor 14 avec le conducteur de la base (`c_tf_turn` ≤ 90 kA) : `k14_1387` faisable (R0 13,74429 m, coût 463,814), `k14_1388..1390` non → **plafond 1387 MWe confirmé**.
- `c14_1390` (R0 13,59826 m, coût 456,238, marge Psep > PLH 0,0253) et `c14_1400` (13,68435 m, 459,374, marge 0,0202) = 034.

## Divertor 14, `c_tf_turn` ≤ 150 kA : plafond 1466 MWe

| config | faisable | R0 (m) | coût | `c_tf_turn` (kA) | marge Psep > PLH | marge divertor |
|---|---|---|---|---|---|---|
| `c14_1400` | oui | 13,68435 | 459,374 | 150,0 | 0,0202 | 0 |
| `c14_1420` | oui | 13,86124 | 466,348 | 150,0 | 0,0105 | 0 |
| `c14_1440` | oui | 14,04136 | 473,403 | 150,0 | 0,0012 | 0 |
| `j14_1442` | oui | 14,05953 | 474,122 | 150,0 | 0,0003 | 0 |
| `j14_1444` | oui | 14,07947 | 474,893 | 148,7 | 0,0000 | 0 |
| `j14_1446` | oui | 14,10047 | 475,711 | 146,7 | 0,0000 | 0 |
| `c14_1450` | oui | 14,14300 | 477,406 | 142,9 | 0,0000 | 0 |
| `c14_1460` | oui | 14,25193 | 481,837 | 133,9 | 0,0000 | 0 |
| `j14_1464` | oui | 14,29682 | 483,725 | 130,6 | 0,0000 | 0 |
| `j14_1466` | **oui (dernier)** | 14,33615 | 485,551 | 122,7 | 0,0035 | 0 |
| `j14_1468` (depuis `c14_1460`) | non (`ifail` 5) | 14,33525 | — | 124,6 | 0,0220 | **−0,0220** (Pnet 1458,43) |
| `c14_1470` (depuis `c14_1460`) | non (`ifail` 5) | 14,41341 | — | 105,4 | 0,0585 | **−0,0484** (Pnet 1448,52) |
| `g14_1475` (depuis `g14_1450`) | non (`ifail` 5) | 14,39613 | — | 103,9 | 0,1114 | **−0,0916** (Pnet 1434,34) |

- **Fermeture de la fenêtre de Psep à ≈ 1443 MWe.** La marge Psep > PLH baisse régulièrement d'environ 0,0048 par 10 MWe (0,0202 à 1400, 0,0105 à 1420, 0,0012 à 1440, 0,0003 à 1442) et vaut 0 à partir de `j14_1444` : Psep > PLH et la limite de divertor sont alors **toutes deux** à marge nulle, comme aux plafonds à divertor 10 et 12 (033, 034).
- **Au-delà, le conducteur TF n'est plus la borne active.** Jusqu'à 1442 MWe, `c_tf_turn` est sur sa borne de 150 kA (`bornes_atteintes`) ; dès `j14_1446`, il la quitte (146,7 kA) et redescend jusqu'à 122,7 kA à 1466 MWe, pendant que la largeur du bobinage TF (`dr_tf_wp_with_insulation`, solution du jsonl) passe de 0,6939 m (`c14_1440`) à 0,7846 m (`j14_1466`). Le solveur gagne encore 22 MWe en grandissant plus vite : R0 +0,117 m par 10 MWe entre 1444 et 1466, contre +0,090 m entre 1430 et 1440 ; coût +0,91 par MWe de 1464 à 1466 (483,725 → 485,551) contre +0,36 par MWe de 1430 à 1440 (469,841 → 473,403).
- **Plafond : 1466 MWe**, dernier faisable (`j14_1466`). Les échecs au-delà violent d'abord la limite de divertor (−2,2 % à 1468, −4,8 % à 1470, −9,2 % à 1475) avec un Pnet trop faible. `f_a_tf_turn_cable_copper` monte vers sa borne (0,9214 à 1440, 0,931 à 1466 pour une borne de 0,94 ; signalée « atteinte » par le script à `j14_1466`).
- **Règle 4 : infaisabilité au-delà de 1466 MWe non établie au sens strict.** Les deux échecs les plus proches partent de `c14_1460` (pas de 8 et 10 MWe) ; aucun pas de 1-2 MWe n'est parti de `j14_1466`. → campagne 086 (A-05f7).
- **Configurations inutilisables : 74.** `c14_1480..1600`, `g14_1500..1700` et tous les `j14_` partis d'un point non faisable (≥ 1472) ont été lancés **à froid** (`campagne.py` l. 313-317 : départ non faisable → démarrage à froid) et s'arrêtent tous sur le même point (R0 8,0 m, Pnet 96,20 MWe). Ils ne disent rien sur la faisabilité au-delà (→ CIMETIÈRE : ne pas prolonger une chaîne au-delà d'un échec probable sans relais faisable).

## Réponse à la question
- **Le gain du divertor 14 est limité par la fenêtre de Psep, pas par le conducteur TF**, dès que `c_tf_turn` peut monter à 150 kA : la fenêtre se ferme à ≈ 1443 MWe, alors que le conducteur n'est plus sur sa borne au-delà de 1444 MWe ; il ne reste ensuite que ≈ 22 MWe gagnés en agrandissant la machine.
- Plafonds du grand tokamak à rr 1,0 (provisoire) : **1138 MWe** à divertor 10 (033), **1296 MWe** à 12 (034 et 085), **1387 MWe** à 14 avec le conducteur de la base, **1466 MWe** à 14 avec `c_tf_turn` ≤ 150 kA (085, à confirmer par 086).
- Gain du divertor 14 sur le divertor 12 : +170 MWe (+13,1 %), pour un R0 plus grand de 0,92 % (14,33615 contre 14,20531 m) et un coût plus élevé de 1,41 % (485,551 contre 478,802) ; à puissance voisine, le divertor 14 est plus petit et moins cher : `d14_1300` (1300 MWe, conducteur de la base) R0 12,9887 m, coût 436,208, contre `k12_1296` 14,20531 m, 478,802.
- Rien de surprenant ni de contraire à une publication (même mécanisme qu'à divertor 10 et 12) : pas de PR.
