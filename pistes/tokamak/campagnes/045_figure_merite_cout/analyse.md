# Analyse — campagne 045 (A-05e, A-05i8) : quelle figure de mérite « coût » converge ?

**Provisoire** (grand tokamak : la reproduction d'ARC, A-04, n'est pas faite). Toutes les valeurs viennent de
`resultats.csv` / `resultats.jsonl` de cette campagne ; écarts relatifs à `ref` (R0 8,347724 m, capex 10566,37,
coe 535,52, Pnet 400,00 MWe).

## Contrôles

- `ref` : R0 8,347724027103178 m, capex 10566,369257628878, coe 535,5196284286498 ; 044 donnait
  8,347724027103258 / 10566,369257628901 / 535,5196284286185 : identique à 1e-14 près (pas au bit près,
  différence de dernier chiffre seulement).
- `ref_h` (Pinj 200,00 MW) : coe 603,6072 (cible 603,61), capex +12,88 %, R0 −0,499 %.

## (1) Figure 7 (coût d'investissement) : converge, et choisit la branche Pinj 75 MW

| config | départ | R0 | capex | coe | Pinj | Pnet |
|---|---|---|---|---|---|---|
| `c7` | `ref` | 8,343870 m (−0,046 %) | 10552,59 (−0,13 %) | 534,85 (−0,13 %) | 75,0 | 400,00 |
| `c7_h` | `ref_h` (Pinj 200) | 8,345401 m (−0,028 %) | 10557,64 (−0,08 %) | 535,09 | 75,0 | 400,00 |
| `c7_r085`…`c7_r100` | chaîne | 8,343870-8,343781 m | 10552,59-10552,29 | 534,85-534,83 | 75,0 | 400,00 |

- `ifail` 1 partout, 28,9 à 112,5 s. `Net electric power lower limit` reste active (`resultats.jsonl`, `actives`).
- `c7_h`, parti de la branche Pinj 200 MW, revient sur la branche Pinj 75 MW : capex −11,48 % par rapport à `ref_h`.
  C'est exactement le comportement voulu pour A-05i8 (044 : la figure R0 faisait sauter sur la branche Pinj 200).
- Le minimum du capex est à 0,13 % de celui de R0 sur la branche Pinj 75 MW : à 400 MWe, `ref` est déjà
  presque l'optimum de coût d'investissement.
- La borne de R0 (8,5 à 10 m) ne change rien en figure 7 (`c7_r085`-`c7_r100` à ±0,003 %).

## (2) Figure 6 (coût de l'électricité) : diverge sans borne, et agrandit la centrale avec

- Sans borne utile (R0 ≤ 12 m) : `c6`, `c6_eps6`, `c6_eps5`, `c6_eps4` atteignent tous la limite de 900 s
  (`timeout`) : relâcher `epsvmc` jusqu'à 1e-4 n'aide pas. `c6_h` (depuis `ref_h`) : contrainte 60 = NaN en 22,5 s.
- Avec la borne haute de R0 relevée pas à pas, tout converge (`ifail` 1) :

| config | R0 | coe | capex | Pnet | Pfus |
|---|---|---|---|---|---|
| `c6_r085` | 8,500 m (+1,82 %, borne) | 485,41 (−9,36 %) | +4,35 % | 461,99 MWe | 1788,25 MW |
| `c6_r090` | 9,000 m (+7,81 %, borne) | 400,62 (−25,19 %) | +18,39 % | 623,96 | 2218,58 |
| `c6_r095` | 9,500 m (+13,80 %, borne) | 393,21 (−26,57 %) | +26,05 % | 626,40 | 2232,89 |
| `c6_r100` | 9,529 m (+14,15 %, libre) | 393,45 (−26,53 %) | +26,56 % | 626,58 | 2233,78 |
| `c6_r110` | 9,532 m | 393,69 | +26,66 % | 626,51 | 2233,86 |
| `c6_r120` | 9,537 m | 394,12 | +26,81 % | 626,40 | 2234,01 |

- La contrainte « Net electric power lower limit » n'est plus active dès `c6_r085` (Pnet 461,99 MWe) :
  avec Pnet ≥ 400 MWe en inégalité, minimiser le coe revient à **construire une centrale plus grosse**
  (626 MWe), pas une centrale de 400 MWe moins chère. Capex par MWe net : 26,42 (`ref`) contre 21,26 (`c6_r095`).
- Le minimum est plat : de R0 9,50 à 9,54 m, le coe varie de 393,21 à 394,12 (+0,23 %) ; `c6_r100`…`c6_r120`
  dérivent légèrement au-dessus de `c6_r095` (optimum local non strict, tolérance du solveur).
- Conclusion : la figure 6 ne répond pas à la question de A-05e (« même machine de 400 MWe, critère de coût »)
  avec cette base. Il faudrait fixer Pnet par une égalité (modifier `icc` dans une variante de base), ce qui
  ne se fait pas par `params`.

## (3) R0 imposé par la borne basse : erreur de méthode

`r_min085`…`r_min105` : `ValueError: x is initially in an infeasible region because at least one x is lower than a lower bound`
(pyvmcon, 4,8-8,0 s). Relever `boundl(3)` au-dessus du R0 de départ (8,35 m) sans changer aussi `rmajor` rend le
point de départ hors bornes. Non informatif (CIMETIÈRE).

## Réponses

- **A-05i8** : la méthode qui converge est la figure de mérite 7 (coût d'investissement), en démarrant de `ref`.
  Elle sert à refaire les leviers de 044 : campagne `048_figure7_leviers` (A-05i9).
- **A-05e** (provisoire) : au point de référence de 400 MWe, l'optimum de coût d'investissement est à 0,13 % de
  l'optimum de R0 sur la branche Pinj 75 MW ; l'écart de 6,7-8,6 % noté dans 009 venait du choix de branche
  (Pinj 75 contre 200 MW, ici −11,48 %), pas du critère. L'optimum de coe à Pnet libre est une autre machine
  (626 MWe, R0 +14 %, coe −26,6 %), effet d'échelle à ne pas confondre avec une meilleure conception.
