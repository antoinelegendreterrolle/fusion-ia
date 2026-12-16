# Analyse — campagne 042 : échelle fine de `hfact` 0,70-0,75 sur deux branches (A-11h)

> **Provisoire** (règle 3 de CLAUDE.md) : chaîne 0D reproduite sur SPARC et ITER (±15 %, rr 1,0), pas encore sur ARC (A-04) ; machine = « grand tokamak » d'exemple de PROCESS (base `references/large_tokamak_rr10_IN.DAT`, R0 ≤ 12 m, 400 MWe). Toutes les valeurs viennent de `resultats.csv` (tableaux produits par `tables_analyse.py`, `python -I tables_analyse.py`). Coûts en m$/kWh 1990 (colonne `coe_mUSD_kWh_1990`) : seules les variations relatives ont un sens.

**Question.** En 037, entre `hfact` 0,70 (`h_c070`, Pinj 75 MW) et 0,75 (`h_c075`, Pinj 199 MW), PROCESS change de branche. Où se fait le changement, et quels R0 et coût au pas de 0,01 sur chaque branche ?

## Résultat brut : 30 faisables sur 30
- **Contrôles au bit près avec 037** : `h_c075` R0 10,58759 m, `h_c070` 10,90975 m (attendus 10,58759 et 10,90975) ; `ref` 8,34772 m, coût 535,52.

## 1. Il n'y a pas de « changement de branche » entre 0,70 et 0,75 : la branche Pinj 200 MW de 037 est un optimum local moins bon

| H | config | départ | R0 (m) | coût | Pinj (MW) | Pfus (MW) | ⟨Te⟩ (keV) | B0 (T) |
|---|---|---|---|---|---|---|---|---|
| 0,70 | `h_c070` | `h_c075` | 10,90975 | 859,35 | 75,03 | 1736,2 | 9,886 | 5,541 |
| 0,70 | `d_c070` | `d_c071` | 10,90668 | 858,56 | 75,03 | 1735,9 | 9,885 | 5,542 |
| 0,71 | `m_c071` | `h_c070` | 10,81373 | 843,96 | 75,03 | 1731,2 | 9,959 | 5,518 |
| 0,71 | `d_c071` | `d_c072` | 10,81329 | 843,84 | 75,03 | 1731,1 | 9,958 | 5,518 |
| 0,72 | `m_c072` | `m_c071` | 10,72357 | 829,93 | 75,03 | 1726,6 | 10,032 | 5,494 |
| 0,72 | `d_c072` | `d_c073` | 10,72311 | 829,82 | 75,03 | 1726,6 | 10,032 | 5,494 |
| 0,73 | `m_c073` | `m_c072` | 10,63640 | 816,61 | 75,03 | 1722,2 | 10,107 | 5,471 |
| 0,73 | `d_c073` | `d_c074` | 10,63595 | 816,50 | 75,03 | 1722,2 | 10,106 | 5,471 |
| 0,74 | `m_c074` | `m_c073` | 10,55290 | 804,11 | 75,28 | 1719,1 | 10,184 | 5,448 |
| 0,74 | `d_c074` | `h_c075` | 10,55233 | 803,93 | 75,03 | 1718,1 | 10,181 | 5,448 |
| 0,75 | `h_c075` | `h_c080` | 10,58759 | 870,85 | 199,19 | 2246,1 | 11,700 | 5,584 |
| 0,75 | `m_c075` | `m_c074` | 10,47083 | 791,81 | 75,03 | 1714,1 | 10,256 | 5,426 |

- **La descente depuis `h_c075` quitte la branche Pinj 200 MW dès le premier pas** : `d_c074` (départ `h_c075`, Pinj 199,19 MW) arrive à Pinj 75,03 MW, R0 10,55233 m. Les deux chaînes `d_c` (descendante) et `m_c` (montante) donnent ensuite la même solution à 0,005 % près en R0 et 0,023 % près en coût de 0,71 à 0,74 (écarts imprimés par `tables_analyse.py`).
- **À 0,75, deux solutions coexistent** : `m_c075` (Pinj 75,03 MW, R0 10,47083 m, coût 791,81, Pfus 1714,1 MW) et `h_c075` (Pinj 199,19 MW, R0 10,58759 m, coût 870,85, Pfus 2246,1 MW). La branche basse est **meilleure** : R0 −1,10 %, coût −9,08 %.
- Sur la branche basse, R0 et coût décroissent de façon monotone avec `hfact` : 10,90975 → 10,47083 m et 859,35 → 791,81 de 0,70 à 0,75 ; Pfus PROCESS presque constant (1736,2 → 1714,1 MW).
- Conséquence : la non-monotonie du coût notée en A-11g (859,35 à 0,70, 870,85 à 0,75) venait de ce que la chaîne de 037 descendait sur un optimum local moins bon. **À 0,75, `m_c075` (791,81) est même moins cher que `h_c080` de 037 (816,54, colonne `coe_mUSD_kWh_1990`)** : la branche Pinj 200 MW de 037 n'est peut-être pas l'optimum global au-dessus de 0,75 non plus. C'est la question de la campagne 043.

## 2. Point de cohérence 0D/1,5D (passerelle TORAX, `../../torax/a11h_coherence/tableau.md`)

Passerelle A-11g (dents de scie, rayonnement piloté) avec f_imp recalé (fraction rayonnée PROCESS − 0,203 : fractions TORAX 0,543-0,548 contre 0,546-0,550 PROCESS), 4 calculs locaux :

| Point | H | R0 (m) | coût | Pfus PROCESS / TORAX (MW) | écart |
|---|---|---|---|---|---|
| `h_c070` | 0,70 | 10,9098 | 859,35 | 1736,2 / 2068,1 | +19,1 % |
| `m_c073` | 0,73 | 10,6364 | 816,61 | 1722,2 / 1895,3 | +10,0 % |
| `m_c075` | 0,75 | 10,4708 | 791,81 | 1714,1 / 1793,2 | +4,6 % |
| `h_c075` (Pinj 200 MW) | 0,75 | 10,5876 | 870,85 | 2246,1 / 2047,9 | −8,8 % |

- Le recalage de f_imp ne change la fusion TORAX de `h_c070` que de −0,6 % (2079,8 → 2068,1 MW ; A-11g, `../../torax/a11g_cartographie_h/tableau.md`).
- Sur la branche basse (la bonne), **l'écart ne s'annule pas avant 0,75**. Extrapolation linéaire entre `m_c073` et `m_c075` : écart nul à H ≈ 0,767, R0 ≈ 10,33 m (**+23,7 %** contre `ref` 8,3477 m), coût ≈ 771 (**+43,9 %** contre 535,52). À confirmer par 043 (points 0,76-0,85 sur la branche basse) et 1-2 calculs TORAX.
- Le chiffre de A-11g (R0 +28 %, coût +62 %) interpolait entre deux branches : il est **remplacé** par l'estimation ci-dessus (CIMETIÈRE 2026-12-16, A-11h).

## Conclusion (provisoire)
1. Entre `hfact` 0,70 et 0,75, le grand tokamak de 400 MWe reste sur une seule branche (Pinj ≈ 75 MW) ; la solution Pinj 200 MW de 037 à 0,75 est un optimum local plus cher de 9,1 %.
2. Le point où TORAX retrouve la fusion de PROCESS est au-delà de 0,75 sur cette branche (extrapolé ≈ 0,767) : machine cohérente ≈ +24 % en R0 et ≈ +44 % en coût par rapport au point H = 1,2.
3. Question ouverte : la cartographie A-05i (037) au-dessus de 0,75 a-t-elle suivi le bon optimum ? → campagne 043.
