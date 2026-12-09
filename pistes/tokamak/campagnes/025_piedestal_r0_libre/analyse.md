# Analyse — campagne 025 : piédestal 0,65 avec R0 ≤ 12 m (A-05c9)

> **Provisoire** (règle 3 de CLAUDE.md) : chaîne reproduite sur SPARC (±10 %, A-02), pas sur ITER (A-03 non validée). Toutes les valeurs viennent de `resultats.csv` / `resultats.jsonl` de cette campagne ; les écarts en % sont calculés à partir de ces valeurs. f_ped = `f_nd_plasma_pedestal_greenwald`, f_lim = `f_nd_plasma_electron_limit_max`. Vérification numérique : `python -I verif_seuil_piedestal.py` (dans ce dossier ; copie du script de 024, qui ignore les f_ped à un seul point).

## Résultat brut : 27 faisables sur 30
- Non faisables : `fp65_064` (`ifail` 5, seule la densité violée de −1,56 %, vecteur identique à `fp65_065` : R0 10,33298 m) ; `fp75_074` (`ifail` 5, densité seule violée, vecteur identique à `fp75_745` : R0 8,949635 m) ; `fp65_076` (`ifail` 5 après 525 s, solution détruite : Pnet −115,5 MW, 9 contraintes violées).
- Aucun timeout (024 en avait deux).
- **Contrôles** : `dnb084` R0 8,564208 m (024 : 8,564286, écart −0,0009 %) ; `fp75_075` 8,923932 m (024 : 8,9239, +0,0004 %). `fp75_074` reste infaisable, comme prévu par le seuil analytique 0,7425.

## 1. Le seuil prédit est atteint à f_ped 0,65 : 0,6455
- `fp65_066` (f_lim 0,66) et `fp65_065` (0,65) faisables, `fp65_064` (0,64) infaisable : exactement la prédiction de A-05c8.
- Marge de con081 linéaire en f_lim sur les 10 points faisables à f_ped 0,65 (résidu 1,7e-10), zéro en **0,64550** pour un seuil analytique 0,94 × 0,65 + 0,06 × (0,65 + 0,5)/2 = 0,6455 (écart +1,8e-12). Même vérification à f_ped 0,75 (6 points, zéro 0,74250) et 0,85 (5 points, zéro 0,83950).
- Le plancher f_lim ≥ 0,97 f_ped + 0,015 est donc vérifié à trois valeurs de f_ped ; `fp65_065` garde une marge con081 de 0,01105, et c'est la limite de densité (con005) qui est active.

## 2. Prix d'une limite de densité basse (f_ped 0,65)

| Point | f_lim | R0 (m) | vs `ref` | capital (M$1990) | coût (m$/kWh) | vs `ref` | Ip (MA) | H |
|---|---|---|---|---|---|---|---|---|
| `ref` (f_ped 0,85) | 1,00 | 7,9261 | — | 11 168 | 565,1 | — | 19,30 | 1,200 |
| `fp65_084` | 0,84 | 8,5525 | +7,90 % | 11 249 | 570,7 | +1,0 % | 20,79 | 1,200 |
| `fp65_080` | 0,80 | 8,6969 | +9,73 % | 11 697 | 593,8 | +5,1 % | 21,84 | 1,200 |
| `fp65_074` | 0,74 | 9,0056 | +13,62 % | 12 706 | 645,6 | +14,2 % | 23,92 | 1,200 |
| `fp65_070` | 0,70 | 9,4679 | +19,45 % | 14 042 | 714,3 | +26,4 % | 26,27 | 1,107 |
| `fp65_066` | 0,66 | 10,1279 | +27,78 % | 16 149 | 823,0 | +45,6 % | 29,43 | 0,994 |
| `fp65_065` | 0,65 | 10,3330 | +30,37 % | 16 849 | 859,3 | +52,1 % | 30,40 | 0,964 |

- **À 0,66 n_GW : R0 10,128 m, coût de l'électricité 823,0 (+45,6 % vs `ref`, +30,7 % vs `fp75_075` à 0,75 n_GW, 629,9).**
- La pente dR0/df_lim se raidit : −10,5 m par unité de f_lim entre 0,74 et 0,72, −15,0 entre 0,70 et 0,68, −20,5 entre 0,66 et 0,65. Le coût croît plus vite que R0 (+52 % contre +30 % à 0,65).
- La borne R0 ≤ 9 m de la base était bien la cause du blocage de 024 : `fp65_074` est à 9,0056 m, juste au-dessus. Avec 12 m, aucune configuration n'atteint la borne (max 10,333 m).

## 3. Changement de régime sous f_lim ≈ 0,72
- Jusqu'à `fp65_074`, `hfact (max)` est atteinte (H = 1,2). Dès `fp65_072`, H quitte la borne (1,1602) et descend jusqu'à 0,9640 à `fp65_065` ; la borne `f_nd_alpha_thermal_electron (max)` devient atteinte à la place (colonne `bornes_atteintes`), et `CS coil BOP current density limit` devient active à `fp65_066` et `fp65_065`.
- Lecture : quand la densité est plafonnée, le solveur grandit la machine (R0 et Ip, n_GW ∝ Ip/a²) pour garder Pnet = 400 MW ; une machine plus grande a plus de confinement qu'il n'en faut, et ce sont alors la dilution par les alphas thermalisés et la contrainte τα/τE (active partout) qui fixent le point. Le confinement n'est plus le verrou de ce régime : c'est la densité elle-même.

## 4. À limite de densité égale, f_ped reste sans effet
- f_lim 1,0 : `ref_fp65` 7,8859 → `ref` 7,9261 m (0,51 %) ; f_lim 0,84 : 0,14 % ; 0,80 et 0,78 : 0,01 % (sortie de `verif_seuil_piedestal.py`). Confirme 024.
- La continuation `ref` → `ref_fp80` → … → `ref_fp65` par pas de 0,05 réussit en 8 à 11 s par point (timeout à 900 s en 024 avec un saut de 0,20 en un pas).

## 5. Échec de convergence (règle 4)
`fp65_076` (pas de 0,02 depuis `fp65_078`, faisable) échoue, alors que `fp65_074`, parti à froid faute de départ faisable, est faisable à R0 9,0056 m. f_lim 0,76 est encadré par deux points faisables (0,78 et 0,74) : **c'est un échec du solveur, pas une infaisabilité**. Noté au CIMETIÈRE.

## Conclusions (provisoire)
- Le plancher de densité imposé par le piédestal (ρ_ped f_ped + (1 − ρ_ped)(f_ped + f_sep)/2) est confirmé à f_ped 0,65, 0,75 et 0,85 (écarts < 1e-10) : la série A-05c (016 à 025) est close sur ce point.
- Dans ce modèle 0D, le grand tokamak de 400 MWe supporte une limite de densité de 0,65 n_GW, mais au prix de **+30 % sur R0 et +52 % sur le coût de l'électricité** par rapport à la limite de Greenwald nominale ; le prix croît de plus en plus vite sous ~0,75 n_GW. La limite de densité est un verrou à part entière, le piédestal n'en fixe que le plancher.
- Pas de désaccord avec une publication (propriétés du cas d'entrée et du modèle), rien de surprenant au sens de la règle 9 : pas de PR.
