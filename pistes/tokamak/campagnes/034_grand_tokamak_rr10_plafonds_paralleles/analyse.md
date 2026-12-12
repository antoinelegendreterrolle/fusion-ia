# Analyse — campagne 034 : plafonds de puissance à divertor 12 et 14, pas parallèles (A-05f5)

> Statut : **provisoire** (grand tokamak, machine non publiée ; A-04 ARC à faire). Ancienne base `large_tokamak_IN.DAT` + `f_p_plasma_core_rad_reduction` = 1,0 en paramètre (équivalente à la nouvelle base `large_tokamak_rr10_IN.DAT` par continuation, voir `../035_base_rr10_grand_tokamak/analyse.md`). Tous les chiffres viennent de `resultats.csv` / `resultats.jsonl` (56 configurations, 48 faisables). Marges : convention du jsonl (négative = violée).

## Contrôles
Les 40 configurations communes avec 033 (chaînes `p400` → `e12_1295` et → `e14_1385`) redonnent exactement les mêmes R0 (écart relatif maximal 0) : `e12_1295` R0 14,18546 m, coût 478,335 ; `e14_1385` R0 13,72630 m, coût 463,119.

## Divertor 12 (PsepBt/qAR ≤ 12) : plafond à 1296 MWe
| config (depuis `e12_1295`) | faisable | R0 (m) | coût | violations au point d'arrêt |
|---|---|---|---|---|
| `k12_1296` | oui | 14,20531 | 478,802 | — (Psep > PLH et divertor à marge ≈ 0 : 5,7e-9) |
| `k12_1297` | non (`ifail` 5) | 14,21704 | — | divertor −0,51 %, Pnet −0,16 % |
| `k12_1298` | non | 14,21680 | — | divergé : Pinj 242,65 MW, Pnet 1029,13 |
| `k12_1299` | non | 14,21656 | — | Psep > PLH −0,21 %, Pnet −0,23 % |
| `k12_1300` | non | 14,10205 | — | loin du point : Pnet 1236,88 (−4,9 %) |

- À 1295-1296 MWe, Psep > PLH et la limite de divertor sont **toutes deux** à marge nulle : la fenêtre de Psep est fermée, comme au plafond à divertor 10 (1138 MWe, 033). Les échecs à 1297 et 1299 s'arrêtent tout près du point, en violant l'une ou l'autre borne de cette fenêtre (≤ 0,51 %).
- **Plafond à divertor 12 : 1296 MWe** (dernier faisable), à 1 MWe près ; infaisabilité au-delà non établie au sens strict (règle 4 : seul un pas de 1 MWe depuis `k12_1296` resterait à tenter), mais le mécanisme est identifié.
- Coût +0,10 % de 1295 à 1296 MWe.

## Divertor 14 : le coin vient du conducteur TF
Pas de 1 MWe depuis `e14_1385` (bornes de la base : `c_tf_turn` ≤ 90 kA, `t_tf_superconductor_quench` ≤ 100 s, défaut PROCESS, la base n'ayant pas de `boundu(56)`) :

| config | faisable | R0 (m) | coût | Psep > PLH (marge) | remarque |
|---|---|---|---|---|---|
| `k14_1386` | oui | 13,73529 | 463,466 | 0,0656 | |
| `k14_1387` | oui | 13,74429 | 463,813 | 0,0651 | quench 99,996 s, `c_tf_turn` 90 kA |
| `k14_1388` | non | 13,74625 | — | 0,0741 | divertor −0,83 %, Pnet −0,25 % |
| `k14_1389` | non | 13,75075 | — | 0,0710 | divertor −0,58 %, tension de décharge TF −0,12 % |
| `k14_1390` | non | 13,68365 | — | 0,1996 | divergé (Pinj 111,46 MW), comme `e14_1390` de 033 |

Relâchement des bornes du conducteur TF (depuis `e14_1385`) :

| config | bornes relâchées | faisable | R0 (m) | coût | Psep > PLH | quench (s) / `c_tf_turn` (kA) |
|---|---|---|---|---|---|---|
| `q14_1390` | quench ≤ 200 s | oui | 13,77134 | 464,862 | 0,0636 | 100,60 / 90,0 |
| `q14_1400` | quench ≤ 200 s | **erreur d'entrée** | — | — | — | voir ci-dessous |
| `c14_1390` | `c_tf_turn` ≤ 150 kA | oui | 13,59825 | 456,237 | 0,0253 | 59,63 / 150,0 |
| `c14_1400` | `c_tf_turn` ≤ 150 kA | oui | 13,68434 | 459,374 | 0,0202 | 60,80 / 150,0 |
| `qc14_1390` | les deux | oui | = `c14_1390` | = | 0,0253 | 59,63 / 150,0 |
| `qc14_1400` | les deux | oui | = `c14_1400` | = | 0,0202 | 60,80 / 150,0 |

- **Le coin à 1385-1387 MWe vient des bornes du conducteur TF, pas du solveur** : dès que `c_tf_turn` peut monter à 150 kA, 1390 et 1400 MWe sont faisables, avec un R0 plus petit (`c14_1390` −1,26 % en R0 et −1,86 % en coût par rapport à `q14_1390` à la même puissance ; `c14_1400` à 1400 MWe a encore un R0 inférieur de 0,31 % et un coût inférieur de 0,81 % à `e14_1385` à 1385 MWe). Une fois `c_tf_turn` relâché, le temps de quench redescend à ~60 s : la borne de quench n'est plus active (`qc14` = `c14`).
- Relâcher seulement le quench ne donne qu'un pas (`q14_1390` faisable, quench 100,60 s). **`q14_1400` n'a pas été calculé** : PROCESS v3.4.2 refuse à la lecture du fichier d'entrée `t_tf_superconductor_quench` = 100,600 s (« not on the prescribed range (0.1, 100.0) », `resultats.jsonl`). Le redémarrage `depart_de` écrit la valeur de la solution précédente dans le fichier d'entrée, qui est validée contre la plage admise par PROCESS : relâcher `boundu(56)` au-delà de 100 s n'est donc **pas utilisable en chaîne**. Limite de l'outil, pas de la physique (→ CIMETIÈRE).
- Avec `c_tf_turn` 150 kA, la marge Psep > PLH baisse (0,0661 à 1385 MWe avec 90 kA ; 0,0253 à 1390 et 0,0202 à 1400 avec 150 kA) : la fenêtre de Psep se referme ; le plafond à divertor 14 n'est pas encore atteint à 1400 MWe.

## Conclusion (provisoire)
- Plafonds de puissance du grand tokamak à rr 1,0 selon la limite de divertor PsepBt/qAR : **1138 MWe** à 10 (033), **1296 MWe** à 12, **1387 MWe** à 14 avec le conducteur TF de la base (`c_tf_turn` ≤ 90 kA), **≥ 1400 MWe** à 14 avec `c_tf_turn` ≤ 150 kA.
- À 10 et 12, le plafond est la fermeture de la fenêtre de Psep (Psep > PLH et divertor ensemble à marge nulle). À 14, c'est d'abord le conducteur TF qui arrête ; une fois relâché, la fenêtre de Psep se referme à son tour (marge 0,020 à 1400 MWe).
- Aucun désaccord avec une publication, pas de limite inattendue au sens de la règle 9 : pas de PR.
