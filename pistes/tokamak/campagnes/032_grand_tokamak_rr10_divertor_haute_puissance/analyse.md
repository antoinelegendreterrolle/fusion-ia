# Analyse — campagne 032 : grand tokamak à rr = 1,0, puissance maximale selon la limite de divertor (A-05f3)

> **Provisoire** (chaîne non validée sur ARC, A-04). Tous les chiffres viennent de `resultats.csv` et `resultats.jsonl` (47 configurations calculées, 40 faisables, aucun timeout). Les tableaux sont produits par `tables_analyse.py` (même dossier), qui lit aussi les jsonl de 030 et 022.

## Contrôles
Chaîne refaite à l'identique de 030 : `p400` R0 7,92606 m / coût 565,114 ; `p400_rr10` 8,30607 m / 603,607 ; `r1100` 13,87169 m / 478,183 ; `f1130` 14,60375 m / 541,096 ; `r1100_pd12` 11,95209 m / 424,278 ; `r1100_pd14` 11,44271 m / 392,081 : identiques à 030 à tous les chiffres affichés.

Indépendance au chemin : `f1130_pd12` (depuis `f1130`) R0 12,1992 m, entre `d12_1125` (12,1379) et `d12_1150` (12,3434) ; `f1130_pd14` 11,6700 m, entre `d14_1125` (11,6089) et `d14_1150` (11,7969).

## Dernière puissance faisable selon la limite de divertor PsepBt/(q95 A R0)
| Limite | Dernier faisable | R0 (m) | coût (m$/kWh 1990) | premier échec | nature de l'échec |
|---|---|---|---|---|---|
| 10 (base) | `g1135` : **1135 MWe** | 14,7605 | 586,32 | `g1140` | `ifail` 5 près du point : Psep > PLH −0,34 % (marge −0,00337), τα/τE −0,32 % (−0,00319), Pnet −0,018 % |
| 12 | `d12_1275` : **1275 MWe** | 13,8729 | 472,42 | `d12_1300` | `ifail` 5, le solveur part loin (Pnet 1099,58, divertor −27 %) : **non informatif** (pas de 25 MWe trop grand) |
| 14 | `d14_1375` : **≥ 1375 MWe** | 13,6369 | 459,69 | `d14_1400` | `ifail` 5, solveur divergé (Pnet 222,81, Pinj 335,64 MW, Psep > PLH marge +3,06) : **non informatif** |

- **Divertor 10** : avec des pas de 5 MWe, on gagne un seul pas (`g1135`) sur 030. `g1140`, atteint depuis `g1135`, retombe exactement sur l'échec de `f1140` de 030 (R0 14,8662 m, coût 616,65, mêmes contraintes violées de 0,34 % et 0,32 %). Les deux chemins (pas de 10 et de 5 MWe) butent au même endroit : le plafond **1135-1140 MWe** est très probablement réel dans les bornes de la base, mais l'infaisabilité stricte de 1140 n'est pas démontrée (règle 4 : un pas de 1 MWe reste possible). Le coût monte en flèche à l'approche : 541,10 → 586,32 (+8,4 %) pour +5 MWe.
- **Divertor 12** : Psep > PLH devient active à `d12_1200` (marge 0,0656 à 1100 → 0,0457 → 0,0283 → 0,0117 → 0,000). Ensuite la chaîne avance encore jusqu'à 1275 MWe avec les deux contraintes actives, mais R0 croît plus vite : +1,7 % par 25 MWe avant 1200 (12,1379 → 12,3434), +2,6 à +2,8 % après (13,1206 → 13,4914 → 13,8729). Même mécanisme qu'à divertor 10, décalé de ~140 MWe.
- **Divertor 14** : Psep > PLH n'est jamais active jusqu'à 1375 MWe ; sa marge décroît régulièrement de 0,2665 (1100) à 0,0714 (1375), soit ~0,014-0,018 par 25 MWe. L'échec de `d14_1400` n'est pas la fermeture de la fenêtre (Psep > PLH largement satisfaite dans le point divergé) : c'est un décrochage numérique. Extrapolation linéaire de la marge (**non calculée, indicative**) : fermeture vers 1475-1500 MWe.

## Mécanisme
La fenêtre de Psep (seuil de mode H en bas, divertor en haut) commande la puissance maximale : chaque relèvement de 2 MW·T/m de la limite de divertor recule le plafond d'environ 140 MWe (1135 → 1275 → > 1375). Tant que Psep > PLH n'est pas active, R0 suit une pente régulière (divertor 14 : +1,6 % par 25 MWe, 11,6089 → 11,7969) ; quand les deux bornes de Psep sont actives, R0 doit croître plus vite pour tenir les deux, jusqu'à ce que le solveur ne trouve plus de pas (divertor 10 : 1135 ; divertor 12 : ≥ 1275).

## Comparaison à 022 (rr = 0,6) à 1200 et 1350 MWe
| Pnet | rr 0,6 (022) | R0 / coût | rr 1,0 (032) | R0 / coût | ΔR0 | Δcoût |
|---|---|---|---|---|---|---|
| 1200 | `g1200` (div 10) | 11,7429 / 348,56 | div 10 : non faisable (plafond 1135) | — | — | — |
| 1200 | `g1200_pd12` | 10,7903 / 326,77 | `d12_1200` | 12,7897 / 450,13 | +18,53 % | +37,75 % |
| 1200 | `g1200_pd14` | 10,5481 / 315,00 | `d14_1200` | 12,1815 / 410,63 | +15,49 % | +30,36 % |
| 1350 | `h1350` (div 10) | 13,8392 / 384,51 | div 10 et 12 : non faisables | — | — | — |
| 1350 | `h1350_pd14` | 11,3745 / 328,09 | `d14_1350` | 13,4162 / 451,41 | +17,95 % | +37,59 % |

- Avec rr 1,0, il faut le divertor 14 pour atteindre 1350 MWe, et on obtient alors un R0 proche de celui de rr 0,6 avec le divertor 10 (13,4162 m contre 13,8392, −3,06 %), mais un coût plus élevé de 17,40 % (451,41 contre 384,51).
- À divertor égal, rr 1,0 grossit la machine de +15 à +19 % et la renchérit de +30 à +38 % à 1200-1350 MWe : c'est moins que l'écart à 1100 MWe et divertor 10 de 029 (+31,7 % / +43,0 %), où rr 1,0 est déjà au bord de son plafond (Psep > PLH active aux deux rr : `g1100` de 022 et `r1100`). Relâcher le divertor réduit donc l'effet de rr, sans l'effacer.

## Conclusions (provisoires)
1. Avec rr 1,0 et la limite de divertor de la base (10), le grand tokamak plafonne à **1135 MWe** (R0 14,76 m) ; deux chemins de continuation différents échouent au même point de 1140 MWe, avec Psep > PLH comme contrainte cassée.
2. La puissance maximale est fixée par la limite de divertor : **1135 / ≥ 1275 / ≥ 1375 MWe** pour 10 / 12 / 14. Le divertor est le verrou de la haute puissance ; son « prix » est désormais un prix en puissance accessible, pas seulement en taille.
3. Rien ne contredit une publication (cas d'exemple PROCESS, pas de référence publiée à ces puissances) : pas de PR.

## Questions ouvertes
- `d12_1300` et `d14_1400` sont des échecs numériques avec un pas de 25 MWe : continuation par pas de 5 MWe à faire (règle 4) pour fixer les plafonds à divertor 12 et 14, et un pas de 1 MWe entre 1135 et 1140 à divertor 10 → unité A-05f4.
