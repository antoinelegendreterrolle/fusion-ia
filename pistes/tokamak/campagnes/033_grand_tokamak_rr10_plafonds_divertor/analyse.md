# Analyse — campagne 033 : plafonds de puissance du grand tokamak à rr = 1,0 selon la limite de divertor (A-05f4)

> **Provisoire** (chaîne non validée sur ARC, A-04). Tous les chiffres viennent de `resultats.csv` et `resultats.jsonl` (78 configurations calculées, 47 faisables, aucun timeout ni plantage : `statut` ok partout). Les tableaux sont produits par `tables_analyse.py` (même dossier), qui lit aussi le jsonl de 032.

## Contrôles
Chaînes refaites à l'identique de 032 : `g1135` R0 14,76055 m / coût 586,317 ; `d12_1275` 13,87291 m / 472,417 ; `d14_1375` 13,63686 m (032 : 13,63685) / 459,687 ; `p400`, `p400_rr10`, `r1100`, `f1130`, `r1100_pd12`, `r1100_pd14` identiques à tous les chiffres affichés. Les points de départ des nouveaux pas sont donc bien ceux de 032.

## Plafonds
| Limite PsepBt/qAR | Dernier faisable | R0 (m) | coût (m$/kWh 1990) | premier échec | nature de l'échec |
|---|---|---|---|---|---|
| 10 (base) | `h1138` : **1138 MWe** | 14,8604 | 615,81 | `h1139` (82,5 s) | `ifail` 5 **près du point** (R0 14,8723 m, Pnet 1139,00) : τα/τE −0,100 % (marge −0,00100), Psep > PLH −0,027 % (−0,00027) |
| 12 | `e12_1295` : **1295 MWe** | 14,1855 | 478,34 | `e12_1300` (47,5 s) | `ifail` 5, le solveur s'éloigne (Pnet 1236,88, divertor −9,4 %, Psep > PLH marge +0,129) |
| 14 | `e14_1385` : **≥ 1385 MWe** | 13,7263 | 463,12 | `e14_1390` (233,9 s) | `ifail` 5, le solveur part sur une autre branche (Pinj 111,46 MW au lieu de 75,01 ; Pnet 1331,22 ; divertor −13,8 %) : **non informatif** |

- **Divertor 10 : plafond 1138 MWe.** `h1136`, `h1137`, `h1138` sont faisables ; `h1139` échoue à 0,1 % près sur les mêmes deux contraintes que `g1140` (032) et `f1140` (030). Trois chemins (pas de 10, 5 et 1 MWe) échouent au même endroit avec les mêmes contraintes : le plafond 1138-1139 MWe est établi dans les bornes de la base (au sens de la règle 4 : continuation par pas de 1 MWe faite). Contrainte qui casse : **la fenêtre de Psep** (Psep > PLH en bas, divertor en haut, actives toutes deux) avec τα/τE.
- **Coût au bord du plafond (divertor 10)** : de `g1135` à `h1138`, +3 MWe donnent R0 +0,68 % (14,7605 → 14,8604 m) mais coût +5,03 % (586,32 → 615,81) et capex +4,79 % (34 646 → 36 306 M$ 1990), soit +9,6 à +10,0 m$/kWh par MWe. `h1138` atteint deux nouvelles bornes du conducteur TF (`f_a_tf_turn_cable_copper` min, `c_tf_turn` max) : le coût monte en falaise juste avant le plafond, comme le saut de +11 % de 030 (`a1125` → `f1130`).
- **Divertor 12 : plafond 1295-1300 MWe.** `e12_1280` à `e12_1295` faisables (R0 13,9500 → 14,1855 m, +0,55 % par 5 MWe ; coût 473,58 → 478,34, +0,3 % par 5 MWe). Psep > PLH reste active sur toute la chaîne. `e12_1300` échoue comme `d12_1300` (032, depuis 1275) : deux chemins échouent à 1300, mais le point d'échec n'est pas près de 1300 MWe (Pnet 1236,88), donc l'infaisabilité stricte de 1300 n'est pas démontrée. Le plafond à divertor 12 est encadré à **[1295, 1300[** sous réserve d'un pas de 1 MWe.
- **Divertor 14 : pas de plafond trouvé.** `e14_1380` et `e14_1385` faisables ; la marge Psep > PLH continue de décroître régulièrement (0,0714 → 0,0688 → 0,0661, soit −0,0026 à −0,0027 par 5 MWe). L'échec de `e14_1390` n'est pas la fermeture de la fenêtre (Psep > PLH à +0,200 dans le point divergé). Au point `e14_1385`, 11 contraintes sont à marge nulle (dont durée de combustion et courant critique TF) et 6 variables sont contre leur borne (`q95` min, `t_tf_superconductor_quench` max, `dx_tf_turn_steel` min, `f_a_tf_turn_cable_copper` max, `c_tf_turn` max, `f_nd_alpha_thermal_electron` max) : c'est un coin, comme ceux de 018 et 021, où le solveur ne trouve plus de pas. Deux échecs numériques consécutifs (`d14_1400` en 032, `e14_1390` ici).
- **Extrapolation de 032 démentie en partie** : la pente de la marge Psep > PLH ralentit (−0,014 à −0,018 par 25 MWe en 032, soit −0,0028 à −0,0036 par 5 MWe ; ici −0,0026 à −0,0027 par 5 MWe). Extrapolée linéairement (**non calculée, indicative**), elle s'annulerait vers 1385 + 0,0661/0,00265 × 5 ≈ 1510 MWe, et non 1475-1500. Ce n'est de toute façon pas cette contrainte qui arrête la chaîne aujourd'hui.

## Chaînes perdues
`h1140`, `e12_1305` à `e12_1325` et `e14_1395` à `e14_1500` (29 configurations) partent d'un échec : départ rejeté, démarrage à froid, valeurs de l'entrée de base (R0 8,0 m, Pnet 96,20 MW, Pfus 1051,2 MW, 12-14 s). **Non informatives.** Une chaîne est encore perdue derrière un premier échec, comme en 011, 013, 015, 019, 020 et 029 (voir CIMETIÈRE) ; la suite doit partir **en parallèle** du dernier point faisable (chaque pas depuis `e12_1295` ou `e14_1385`), pas en chaîne.

## Conclusions (provisoires)
1. À rr 1,0, le grand tokamak plafonne à **1138 MWe** avec la limite de divertor de la base (10), **1295 MWe** (à < 5 MWe près) avec 12, et **≥ 1385 MWe** avec 14. Chaque +2 MW·T/m de limite de divertor rapporte ~157 MWe de plafond entre 10 et 12.
2. Divertor 10 : le plafond est fixé par la fenêtre de Psep (Psep > PLH et divertor actives), avec une falaise de coût juste avant (+5 % pour les 3 derniers MWe).
3. Divertor 14 : la fenêtre de Psep reste ouverte (marge 0,066 à 1385 MWe) ; l'arrêt est un coin du solveur (conducteur TF, durée de combustion), pas une infaisabilité établie.
4. Rien ne contredit une publication (pas de référence publiée à ces puissances) : pas de PR.

## Questions ouvertes → A-05f5
- Pas de 1 MWe **en parallèle** depuis `e12_1295` (1296-1300) et depuis `e14_1385` (1386-1390).
- Divertor 14 : depuis `e14_1385`, relâcher une à une les bornes atteintes du conducteur TF (`c_tf_turn` max, `t_tf_superconductor_quench` max) à 1390 et 1400 MWe pour savoir si le coin vient des bornes de la base ou du solveur.
