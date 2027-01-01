# Analyse — campagne 090 : prix des verrous au point de coût minimal, 700 MWe (A-06c, **provisoire**)

**Question** (`campagne.json`) : le classement des verrous de 089 (machine de 400 MWe) tient-il au point où
l'électricité coûte le moins dans la même base (`r700` de 086 : 700 MWe) ? Chaque limite est relâchée de 10 %
dans le sens favorable (mêmes valeurs que 089). Chiffres : `resultats.csv`, recalculés par `prix.py` → `prix.txt`.
Provisoire : valeurs de la couche 0D, à la convention de la base (règle 3 ; tendances relatives seulement, S-03).

## Contrôles
- `r700` (chaîne p400 → r500 → r600 → r700 copiée de 086) : R0 9,42005951762363 m, coût 403,4546497815705,
  **identiques au bit près** à `r700` de 086 (`prix.txt`, ligne 1). `p400` = `ref` de 089 (R0 8,347724 m, coût 535,520).
- À `r700`, hfact vaut 1,0907 (**sous** sa borne 1,2) et la borne `f_nd_alpha_thermal_electron` (fraction
  d'hélium thermique, max 0,10) est atteinte (`resultats.csv`, colonnes `H` et `bornes_atteintes`).
- Les 17 démarrages à froid `f_` rendent `ifail` 5 aux valeurs d'entrée (R0 8,0 m, Pnet 96,2 MW) : aucun pas,
  comme `froid700` en 035 (A-05h). Pas d'infaisabilité (règle 4 : la continuation `s_` est faisable pour les 17).

## Prix pour 10 % (départ `r700`), trié par coût

| Limite | ΔR0 | Δcoût | H | 089 à 400 MWe (ΔR0 / Δcoût) |
|---|---|---|---|---|
| Densité (Greenwald 1,0 → 1,1) | −5,96 % | −10,75 % | 1,1808 | −2,38 / −4,55 % |
| q95 min (3,0 → 2,7) | −3,82 % | −8,34 % | 1,1327 | −1,58 / −4,11 % |
| **τα/τE min (5 → 4,5)** | **−4,45 %** | **−7,24 %** | 1,2000 | −0,42 / −1,00 % |
| **Fraction d'hélium max (0,10 → 0,11)** | **−3,63 %** | **−5,09 %** | 1,2000 | (borne inactive à 400 MWe) |
| Divertor PsepBt/qAR (10 → 11) | −2,08 % | −3,21 % | 1,1210 | −1,25 / −1,81 % |
| Boîtier TF (750 → 825 MPa) | −0,83 % | −2,05 % | 1,0919 | −0,61 / −1,46 % |
| Tresca CS | −1,29 % | −1,06 % | 1,0904 | −0,88 / −0,66 % |
| 6 autres limites TF/CS | ≤ −0,21 % | ≤ −0,39 % | 1,088-1,091 | ≤ −0,22 / ≤ −0,38 % |
| **hfact max (1,2 → 1,32)** | **−0,00 %** | **−0,01 %** | 1,0907 | **−3,81 / −5,40 %** |
| Palier (7200 → 6480 s) | −1,45 % | **+1,49 %** | 1,0903 | −1,39 / +1,46 % |
| Tout (15 limites, sans c16) | −16,60 % | −12,94 % | 1,3185 | −12,13 / +1,00 % |
| Échelle : Pnet 700 → 630 MWe | −5,14 % | +0,40 % | 1,1900 | −1,31 / +7,55 % |

## Lecture
1. **Le confinement n'est plus un verrou au point de coût minimal** : relâcher hfact max ne rapporte rien
   (−0,00 % de R0, −0,01 % de coût, H inchangé à 1,0907), alors qu'il était le verrou n° 1 à 400 MWe
   (−3,81 / −5,40 %).
2. **Ce qui plafonne le confinement utile, ce sont les cendres d'hélium** : relâcher τα/τE min (5 → 4,5) ou la
   fraction d'hélium max (0,10 → 0,11) fait remonter H jusqu'à sa borne (1,2000) et rapporte −4,45 / −7,24 %
   et −3,63 / −5,09 % ; dans les deux cas la borne hfact (max) redevient active (`prix.txt`, colonne relais).
   Lecture de l'agent (à contre-expertiser) : dans PROCESS, la contrainte 62 impose τα* ≥ 5 τE ; un
   meilleur confinement allonge τE, donc exige plus d'hélium retenu, et la fraction d'hélium est plafonnée
   à 0,10 : l'optimiseur préfère s'arrêter à H ≈ 1,09. À 400 MWe, cette paire pesait −0,42 / −1,00 %.
3. **Densité et q95 gagnent en prix** : −5,96 / −10,75 % et −3,82 / −8,34 % (2,5 fois et 2,4 fois leur
   gain en R0 de 089) ; divertor −2,08 / −3,21 %.
4. **Aimants TF : inchangé** : chaque limite TF pèse au plus −0,83 % de R0, comme à 400 MWe (≤ −0,61 %) ;
   le faible prix des limites TF n'est pas propre au point de 400 MWe.
5. **Tout relâché** : −16,60 % de R0 (somme des isolés −24,29 %) ; relais : β, chauffage max (Pinj 200 MW),
   marge en température du supraconducteur TF.
6. **Palier** : comme à 400 MWe, raccourcir le palier réduit R0 (−1,45 %) mais renchérit l'électricité (+1,49 %).

## Conséquence pour le projet
Le classement de 089 (« le confinement domine ») dépend du point de fonctionnement : au point de coût minimal
de la même base, le verrou physique qui commande est l'**évacuation des cendres d'hélium** (τα/τE et fraction
d'hélium), avec la densité et q95, et un meilleur confinement seul ne rapporte rien. C'est un changement de
conclusion : il passe par une PR `[À VÉRIFIER PAR ANTOINE]` et une contre-expertise (règle 9). À vérifier par
celle-ci : l'équation de la contrainte 62 de PROCESS v3.4.2 (`ext/`), l'origine des valeurs 5 et 0,10 de la
base, et si la même bascule apparaît à 400 MWe en abaissant la fraction d'hélium max.
