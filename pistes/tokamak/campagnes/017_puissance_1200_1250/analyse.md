# Analyse — campagne 017 : de 1200 à 1250 MWe, pas fins (A-05d3, R0 libre)

> **Provisoire** (règle 3 de CLAUDE.md) : chaîne PROCESS reproduite sur SPARC (±10 %, A-02), pas sur ITER (A-03 non validée). Toutes les valeurs viennent de `resultats.csv` / `resultats.jsonl` de cette campagne (colonnes `R0_m`, `B0_T`, `Ip_MA`, `Pfus_MW`, `Pnet_MW`, `Pinj_MW`, `Q`, `H`, `ne_m3`, `coe_mUSD_kWh_1990`, `capex_MUSD1990`, `bornes_atteintes`, `proches` ; marges dans `contraintes` du jsonl). Critère : minimiser R0, puissance électrique nette visée variable, plafond de fusion 4000 MW, **borne R0 max = 15 m** (12 m dans 015).

## Résultat brut : 22 faisables sur 22
- Les 22 configurations sont faisables (`ifail` 1) : la chaîne de contrôle p400 → g1200, les cinq pas de 10 MWe (`e1210` à `e1250`), `s1225`, `r1250` et `r1250_cond`.
- **Contrôle** : `p400` (R0 7,926 m, coût 565,11 m$/kWh), `p900` (R0 9,427 m, coût 330,32) et `g1200` (R0 11,743 m, Pfus 3791,0 MW) redonnent 015 : R0 à moins de 0,01 %, coût de `g1200` 348,31 contre 348,6 dans 015 (−0,08 %).

## Tableau
| config | départ | Pnet (MW) | R0 (m) | B0 (T) | Ip (MA) | Pfus (MW) | Pinj (MW) | Q | H | nₑ (m⁻³) | coût (m$/kWh) | capex (M$) | durée (s) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| p400 | — | 400 | 7,9261 | 5,173 | 19,30 | 2143 | 200 | 10,68 | 1,200 | 8,296e19 | 565,11 | 11168 | 101,8 |
| p900 | p800 | 900 | 9,4268 | 5,732 | 25,44 | 2979,7 | 84,09 | 34,93 | 1,096 | 7,729e19 | 330,32 | 14400 | 39,8 |
| g1100 | g1050 | 1100 | 10,529 | 6,004 | 29,76 | 3495,3 | 75 | 45,57 | 0,9346 | 7,248e19 | 334,38 | 17752 | 99,4 |
| g1200 | g1150 | 1200 | 11,743 | 5,955 | 32,91 | 3791 | 75 | 49,30 | 0,8588 | 6,446e19 | 348,31 | 21381 | 148,2 |
| e1210 | g1200 | 1210 | 11,873 | 5,950 | 33,25 | 3822,2 | 75 | 49,69 | 0,8515 | 6,370e19 | 349,82 | 21787 | 246,2 |
| e1220 | e1210 | 1220 | 12,005 | 5,945 | 33,59 | 3853,7 | 75 | 50,08 | 0,8442 | 6,294e19 | 351,74 | 22205 | 301,9 |
| e1230 | e1220 | 1230 | 12,137 | 5,940 | 33,94 | 3885,1 | 75 | 50,48 | 0,8371 | 6,221e19 | 353,37 | 22630 | 78,4 |
| e1240 | e1230 | 1240 | 12,271 | 5,935 | 34,28 | 3916,8 | 75 | 50,88 | 0,8300 | 6,148e19 | 355,44 | 23070 | 136,0 |
| e1250 | e1240 | 1250 | 12,406 | 5,930 | 34,63 | 3948,7 | 75 | 51,28 | 0,8230 | 6,076e19 | 357,65 | 23521 | 82,2 |
| s1225 | g1200 | 1225 | 12,071 | 5,942 | 33,76 | 3869,4 | 75 | 50,28 | 0,8407 | 6,258e19 | 352,39 | 22414 | 325,9 |
| r1250 | g1200 | 1250 | 12,406 | 5,930 | 34,63 | 3948,7 | 75 | 51,28 | 0,8230 | 6,076e19 | 357,67 | 23522 | 116,6 |
| r1250_cond | g1200 | 1250 | 12,391 | 5,931 | 34,59 | 3945,2 | 75 | 51,23 | 0,8238 | 6,084e19 | 361,53 | 23565 | 506,7 |

## Réponses aux questions de A-05d3
1. **Où commence la perte de faisabilité ?** Pas avant 1250 MWe : `e1210` à `e1250` et `s1225` sont tous faisables, y compris `e1250` qui avait échoué dans 015 (`g1250`). R0 croît d'environ 0,13 m par pas de 10 MWe (+1,1 % de R0 par +10 MWe de 1200 à 1210, +1,1 % de 1240 à 1250), le coût de 0,4 à 0,6 % par pas ; de 1200 à 1250 MWe : R0 +5,6 % (11,743 → 12,406 m), coût +2,7 % (348,31 → 357,65).
2. **Pourquoi `g1250` avait échoué dans 015 ?** `g1250` de 015 avait `boundu(3)` = 12 m (R0 max) ; dès `e1220` ici, R0 = 12,005 m dépasse 12 m, et `e1250` est à 12,406 m. **L'échec de 015 était donc dû à la borne R0 max du cas, pas à la physique ni au solveur** (015 : `boundu(3)` = 12,0 dans `campagnes/015_plafond_fusion/campagne.json`). `r1250` (un seul pas de 50 MWe depuis `g1200`, R0 max 15 m) est faisable et coïncide avec `e1250` (chaîne de 5 pas de 10 MWe) à 0,001 % près sur R0 (12,40593 contre 12,40589 m) : la solution ne dépend pas du chemin, et le pas de 50 MWe suffisait dès que la borne était levée.
3. **Les bornes du conducteur TF sont-elles le verrou ?** `r1250_cond` (`c_tf_turn` min 65 → 40 kA, cuivre max 0,94 → 0,96) est faisable mais n'apporte presque rien : R0 12,391 m (−0,12 % vs `r1250`), coût 361,53 (+1,1 %), 506,7 s. La solution utilise `c_tf_turn` = 56,5 kA et cuivre 0,946 (sous leurs anciennes bornes) ; la borne `t_tf_superconductor_quench` (max, atteinte : 100,0) prend le relais. Les bornes `c_tf_turn` min et cuivre max de la référence ne limitent donc pas R0 de façon sensible à 1250 MWe.

## Contraintes qui saturent à 1250 MWe (`e1250`, jsonl)
- Saturées (marge < 1e-5) : PₛₑₚBₜ/(q95·A·R0) limite haute, puissance nette, densité (limite de densité de la base, ×1,0), contrainte du boîtier TF, τα/τE, densité de courant du point chaud de quench TF, tension de décharge du quench TF, rapport Pₛₑₚ/Pₗₕ, contrainte de Tresca du CS, densité de courant BOP du CS (1,5e-6) : 10 au total, `actives` de `resultats.csv`. À `g1200`, la densité de courant critique du TF s'y ajoute (marge 1,8e-8).
- **Fusion power upper limit** devient « proche » à `e1250` : marge 1,28e-2 (Pfus 3948,7 MW pour un plafond de 4000 MW), contre 5,22e-2 à `g1200` ; la densité de courant critique du TF a une marge de 4,2e-2 à `e1250` (saturée à `g1200`, 1,8e-8). Le plafond de fusion du cas (choix du fichier d'entrée, non physique) sera donc atteint peu après 1250 MWe : il faut le relever pour aller plus loin (A-05d4, campagne 019).
- Variables contre leur borne (`bornes_atteintes`) à `e1250` : q95 min, `dx_tf_turn_steel` min, `f_a_tf_turn_cable_copper` max, `c_tf_turn` min, `f_nd_alpha_thermal_electron` max. Tendance : hfact baisse de 0,859 (`g1200`) à 0,823 (`e1250`) ; la machine n'a donc pas besoin de confinement supérieur à H = 1 à ces puissances, tandis que B0 reste ~5,93-5,96 T et que le courant monte (Ip 32,9 → 34,6 MA).

## Conclusion
- Dans ce modèle, **aucune perte de faisabilité jusqu'à 1250 MWe** ; l'échec de 015 à 1250 MWe venait de la borne R0 max = 12 m du cas. L'économie d'échelle est épuisée (le coût minimal reste vers 900-925 MWe, 330,3-330,8 m$/kWh ; +8,3 % à 1250 MWe : 357,65 contre 330,32 à `p900`).
- Le prochain verrou visible est le plafond de fusion de 4000 MW (marge 1,3 %) puis la densité de courant critique du TF ; la fin réelle de faisabilité n'est pas atteinte : A-05d4 (campagne 019).
- Rien de surprenant au sens de la règle 9 (pas de désaccord avec une publication) : pas de PR.
