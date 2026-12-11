# Analyse — campagne 030 : grand tokamak à rr = 1,0 au-dessus de 1100 MWe (A-05f2)

> **Provisoire** (chaîne non validée sur ARC, A-04). Tous les chiffres viennent de `resultats.csv` et `resultats.jsonl` (41 configurations calculées, 21 faisables, aucun timeout).

## Contrôles
`p400` R0 7,9261 m, coût 565,11 ; `p400_rr10` R0 8,3061 m, coût 603,61 ; `r1100` R0 13,8717 m, coût 478,18 : identiques à 029. Le chemin alternatif par pas de 25 MWe depuis `r1050` donne le même `a1100` (R0 13,87167 m contre 13,87169, coût 478,178 contre 478,183).

## Dernière puissance faisable
| Config | Pnet (MWe) | R0 (m) | coût (m$/kWh 1990) | H | statut |
|---|---|---|---|---|---|
| `r1100` | 1100 | 13,872 | 478,18 | 0,726 | faisable |
| `f1110` | 1110 | 14,083 | 481,54 | 0,718 | faisable |
| `f1120` | 1120 | 14,322 | 487,29 | 0,709 | faisable |
| `a1125` | 1125 | 14,453 | 498,83 | 0,704 | faisable |
| `f1130` | 1130 | 14,604 | 541,10 | 0,699 | faisable (dernier) |
| `f1140` | 1140 | 14,866 | 616,65 | 0,691 | `ifail` 5, le solveur a bougé |
| `a1150` | 1150 | 14,453 | 499,81 | 0,704 | `ifail` 5, aucun pas (R0 = `a1125`) |
| `f1150` à `f1375`, `a1175`, `a1200`, divertor à 1200 et 1350 | — | 8 | 2604 | 1,1 | démarrés à froid (départ non faisable) : **non informatifs** |

- **Dernier point faisable : 1130 MWe** (R0 14,604 m). R0 croît de plus en plus vite : +1,70 % de 1110 à 1120 MWe, +1,97 % de 1120 à 1130 (6,6 % par 50 MWe de 1050 à 1100).
- `f1140` : `ifail` 5 avec **Psep > PLH violée de 0,34 %** (marge −0,00337) et **τα/τE ≥ 5 violée de 0,32 %** (−0,00319), Pnet −0,018 % ; `a1150` : Pnet violée de 2,2 % sans aucun pas. Infaisabilité **non établie** (règle 4) : la continuation par pas de 5 MWe est lancée dans 032.
- Saut de coût à `f1130` (+11,0 % pour +1,97 % de R0, capital +10,7 %) : la borne atteinte change (`f_a_tf_turn_cable_copper` max → `dr_tf_nose_case` min, colonne `bornes_atteintes`) ; `a1125` (5 MWe plus bas) coûte 498,83 : le saut ressemble à un changement de branche de la bobine TF, pas à une marche physique.

## Mécanisme : la fenêtre de Psep se ferme
À `r1100` et `f1130`, la limite de divertor PsepBt/qAR ≤ 10 et Psep > PLH ont toutes deux une marge nulle (jsonl) ; à `f1140`, c'est Psep > PLH qui casse. C'est le mécanisme vu en 022 avec rr 0,6, mais il intervient vers 1100 MWe au lieu de ~1200.

## Prix du divertor à 1100 MWe (depuis `r1100`)
| Config | R0 (m) | ΔR0 | coût | Δcoût | marge Psep > PLH |
|---|---|---|---|---|---|
| `r1100` (10) | 13,872 | — | 478,18 | — | 0,000 |
| `r1100_pd12` | 11,952 | −13,84 % | 424,28 | −11,27 % | 0,066 |
| `r1100_pd14` | 11,443 | −17,51 % | 392,08 | −18,01 % | 0,267 |

Avec rr 1,0, relâcher le divertor à 14 rend à 1100 MWe autant de taille qu'à 1350 MWe avec rr 0,6 (022 : −17,81 % / −14,67 %) et rouvre la fenêtre de Psep (marge 0,267). Les variantes divertor à 1200 et 1350 MWe sont non informatives (départ à froid).

## Conclusion
Avec rr = 1,0, le grand tokamak est faisable jusqu'à 1130 MWe dans les bornes de la base ; au-delà, la fenêtre de Psep (seuil de mode H en bas, divertor en haut) se ferme : `f1140` viole Psep > PLH de 0,34 %. Le divertor est donc **le** verrou de la haute puissance, et il commande dès ~1100 MWe. Rien de contraire à une publication (cas d'exemple PROCESS) : pas de PR. Suite : campagne 032 (continuation fine depuis `f1130`, chaînes divertor 12 et 14 jusqu'à 1350-1400 MWe).
