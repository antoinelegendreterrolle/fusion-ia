# Verrous — 085_divertor14_ctf150_rr10

_A-05f6 (provisoire, grand tokamak non publié ; A-04 ARC à faire). Base references/large_tokamak_rr10_IN.DAT (rr 1,0, limite de beta sur le beta total depuis A-05i16). Question : à divertor 14 (PsepBt/qAR <= 14) avec c_tf_turn <= 150 kA (boundu(60)), où se ferme la fenêtre de Psep (Psep > PLH et divertor ensemble à marge nulle) ? En 034 (ancienne base + rr 1,0 en paramètre) : marge Psep > PLH 0,0253 à 1390 MWe et 0,0202 à 1400 MWe, plafond non atteint. Chaînes de 034 refaites sur la nouvelle base à partir d'un démarrage à froid (contrôles : plafond 1296 MWe à divertor 12 avec k12_1296..1300, 1387 MWe à divertor 14 avec le conducteur de la base, k14_1386..1390). Puis c14 : chaîne par 10 MWe de 1400 à 1600 MWe, pas parallèles j14 de +2 à +8 MWe depuis chaque point de la chaîne, et chaîne grossière g14 par 25 MWe jusqu'à 1700 MWe. À l'analyse : dernier faisable à 2 MWe près, contraintes à marge nulle au plafond (Psep > PLH, divertor, autres), comparaison au plafond de 1296 MWe à divertor 12 : le gain du divertor 14 est-il limité par le conducteur TF ou par Psep > PLH ?_

Configurations : 158 · faisables : 74 · saturée : marge normalisée < 0.001 · proche : < 0.02

| Contrainte | Saturée (nb configs) | Proche (nb configs) | Part saturée |
|---|---|---|---|
| TF quench hotspot current density upper limit | 74 | 0 | 100% |
| TF quench dump voltage upper limit | 74 | 0 | 100% |
| (PₛₑₚBₜ / q₉₅AR₀) upper limit | 74 | 0 | 100% |
| Alpha to energy confinement ratio (τ α/τₑ) lower limit | 74 | 0 | 100% |
| CS Tresca yield criterion upper limit | 74 | 0 | 100% |
| TF coil case stress upper limit | 74 | 0 | 100% |
| Electron density upper limit (nₑ<) | 74 | 0 | 100% |
| Net electric power lower limit | 74 | 0 | 100% |
| CS coil BOP current density limit | 70 | 1 | 95% |
| TF coil superconductor critical current density upper limit | 64 | 2 | 86% |
| Burn time lower limit | 64 | 1 | 86% |
| Pₛₑₚ > Pₗₕ consistency | 24 | 24 | 32% |
| CS superconductor temperature margin lower limit | 4 | 0 | 5% |

## Variables bloquées contre leur borne (hypothèses limitantes)

| Variable (borne) | Nb configs |
|---|---|
| q95 (min) | 74 |
| dx_tf_turn_steel (min) | 73 |
| f_nd_alpha_thermal_electron (max) | 71 |
| c_tf_turn (max) | 53 |
| f_a_tf_turn_cable_copper (max) | 21 |
| dr_cs (min) | 12 |
| t_tf_superconductor_quench (max) | 12 |
| hfact (max) | 3 |
| c_tf_turn (min) | 1 |

## Configurations sans solution faisable

- c14_1470
- c14_1480
- c14_1490
- c14_1500
- c14_1510
- c14_1520
- c14_1530
- c14_1540
- c14_1550
- c14_1560
- c14_1570
- c14_1580
- c14_1590
- c14_1600
- g14_1475
- g14_1500
- g14_1525
- g14_1550
- g14_1575
- g14_1600
- g14_1625
- g14_1650
- g14_1675
- g14_1700
- j14_1468
- j14_1472
- j14_1474
- j14_1476
- j14_1478
- j14_1482
- j14_1484
- j14_1486
- j14_1488
- j14_1492
- j14_1494
- j14_1496
- j14_1498
- j14_1502
- j14_1504
- j14_1506
- j14_1508
- j14_1512
- j14_1514
- j14_1516
- j14_1518
- j14_1522
- j14_1524
- j14_1526
- j14_1528
- j14_1532
- j14_1534
- j14_1536
- j14_1538
- j14_1542
- j14_1544
- j14_1546
- j14_1548
- j14_1552
- j14_1554
- j14_1556
- j14_1558
- j14_1562
- j14_1564
- j14_1566
- j14_1568
- j14_1572
- j14_1574
- j14_1576
- j14_1578
- j14_1582
- j14_1584
- j14_1586
- j14_1588
- j14_1592
- j14_1594
- j14_1596
- j14_1598
- k12_1297
- k12_1298
- k12_1299
- k12_1300
- k14_1388
- k14_1389
- k14_1390
