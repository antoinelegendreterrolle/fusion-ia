# Analyse — campagne 043 : branche Pinj 75 MW de `hfact` 0,76 à 0,85 (A-11h)

> **Provisoire** (règle 3 de CLAUDE.md) : chaîne 0D reproduite sur SPARC et ITER (±15 %, rr 1,0), pas encore sur ARC (A-04) ; machine = « grand tokamak » d'exemple de PROCESS (base `references/large_tokamak_rr10_IN.DAT`, R0 ≤ 12 m, 400 MWe). Toutes les valeurs viennent de `resultats.csv` (tableaux et écarts imprimés par `tables_analyse.py`, `python3 -I tables_analyse.py`). Coûts en m$/kWh 1990 (colonne `coe_mUSD_kWh_1990`) : seules les variations relatives ont un sens.

**Question.** La branche « Pinj 75 MW » trouvée en 042 (`m_c075`, R0 10,47083 m, coût 791,81) se prolonge-t-elle au-dessus de 0,75, à quels R0 et coût, et où la fusion TORAX (passerelle A-11h) égale-t-elle celle de PROCESS ?

## Résultat brut : 35 faisables sur 35
- **Contrôles** : les 25 configurations communes avec 042 (`ref`, `ref_h`, chaîne `h_c118` … `h_c070`, `m_c071` … `m_c075`) ont le même R0 et le même coût **au bit près** (0 différence, `tables_analyse.py`), dont `h_c070` 10,909753921593568 m et `m_c075` 10,470834055285923 m.

## 1. La branche Pinj 75 MW se prolonge jusqu'à 0,85 et y est moins chère de 9-10 % que celle de 037

| H | `m_c` R0 (m) | `m_c` coût | `m_c` Pinj (MW) | `m_c` Pfus (MW) | `h_c` R0 (m) | `h_c` coût | `h_c` Pinj (MW) | ΔR0 | Δcoût |
|---|---|---|---|---|---|---|---|---|---|
| 0,75 | 10,47083 | 791,81 | 75,03 | 1714,1 | 10,58759 | 870,85 | 199,19 | −1,10 % | −9,08 % |
| 0,76 | 10,39191 | 780,25 | 75,03 | 1710,2 | – | – | – | – | – |
| 0,77 | 10,31544 | 769,17 | 75,03 | 1706,5 | – | – | – | – | – |
| 0,78 | 10,24132 | 758,60 | 75,03 | 1703,0 | – | – | – | – | – |
| 0,79 | 10,16946 | 748,46 | 75,03 | 1699,6 | – | – | – | – | – |
| 0,80 | 10,09962 | 738,77 | 75,03 | 1696,4 | 10,19643 | 816,54 | 200,00 | −0,95 % | −9,52 % |
| 0,81 | 10,03179 | 729,48 | 75,03 | 1693,2 | – | – | – | – | – |
| 0,82 | 9,96590 | 720,53 | 75,03 | 1690,2 | – | – | – | – | – |
| 0,83 | 9,90185 | 711,97 | 75,03 | 1687,3 | – | – | – | – | – |
| 0,84 | 9,83959 | 703,71 | 75,03 | 1684,5 | – | – | – | – | – |
| 0,85 | 9,77902 | 695,81 | 75,03 | 1681,8 | 9,85356 | 771,75 | 200,00 | −0,76 % | −9,84 % |

- Les 10 pas restent tous sur Pinj 75,03 MW ; R0 et coût décroissent régulièrement (−0,6 à −0,8 % de R0 et −1,1 à −1,5 % de coût par 0,01 de `hfact`).
- À chaque `hfact` commun, la branche basse a un R0 plus petit (−0,76 à −1,10 %) et un coût nettement plus bas (−9,08 à −9,84 %) que la branche Pinj 200 MW suivie par 037/A-05i. À H = 1,2, le même écart existait déjà entre `ref` (Pinj 75,08 MW, coût 535,52) et `ref_h` (Pinj 200,00 MW, coût 603,61) : −11,28 % (connu depuis A-05h).
- **Conséquence pour A-05i** : la cartographie de `hfact` de 037 (chaîne `h_c`, départ `ref_h`) donne bien des solutions faisables, mais elles sont sur l'optimum local le plus cher sur toute la plage 0,75-1,2 où les deux branches ont été calculées. Les écarts *relatifs* publiés par A-05i (à `ref_h`) restent cohérents au sein de la branche, mais les coûts absolus et la forme de la courbe coût(`hfact`) sont à relire sur la branche basse → nouvelle unité **A-05i7**.

## 2. Point de cohérence 0D/1,5D (passerelle TORAX, `../../torax/a11h_coherence/tableau.md`)

Même passerelle que 042 (dents de scie, rayonnement piloté, f_imp = fraction rayonnée PROCESS − 0,203), 3 nouveaux calculs locaux de 100 s simulées (24-25 s chacun), tous stationnaires (ΔW/W sur les 10 % finaux ≤ 2,4e-4), fractions rayonnées TORAX/PROCESS égales à ≤ 0,002 près :

| Point | H | R0 (m) | coût | Pfus PROCESS / TORAX (MW) | écart | H98 TORAX |
|---|---|---|---|---|---|---|
| `m_c073` (042) | 0,73 | 10,6364 | 816,61 | 1722,2 / 1895,3 | +10,0 % | 0,661 |
| `m_c075` (042) | 0,75 | 10,4708 | 791,81 | 1714,1 / 1793,2 | +4,6 % | 0,671 |
| `m_c077` | 0,77 | 10,3154 | 769,17 | 1706,5 / 1700,9 | −0,3 % | 0,680 |
| `m_c078` | 0,78 | 10,2413 | 758,60 | 1703,0 / 1658,1 | −2,6 % | 0,685 |
| `m_c080` | 0,80 | 10,0996 | 738,77 | 1696,4 / 1579,6 | −6,9 % | 0,694 |

- **L'écart change de signe entre 0,75 et 0,77** ; interpolation linéaire entre `m_c075` (+4,62 %) et `m_c077` (−0,33 %) : **H ≈ 0,769**, R0 ≈ 10,33 m (**+23,7 %** contre `ref` 8,34772 m), coût ≈ 770,6 (**+43,9 %** contre 535,52). L'extrapolation de 042 (H ≈ 0,767, R0 ≈ 10,33 m, coût ≈ 771) est confirmée à 0,002 de `hfact` près.
- `m_c077` est déjà, à −0,3 % près, un point cohérent 0D/1,5D calculé (pas une interpolation).
- La pente de l'écart est régulière (−2,7 points par 0,01 de 0,73 à 0,75, −2,5 de 0,75 à 0,77, −2,3 de 0,77 à 0,78, −2,1 de 0,78 à 0,80) : pas de second changement de signe en vue jusqu'à 0,80.

## Conclusion (provisoire)
1. Sur la branche Pinj 75 MW, la machine de 400 MWe du cas d'exemple PROCESS dont la fusion est confirmée par TORAX (avec dents de scie, rayonnement à la fraction de PROCESS) est à `hfact` ≈ 0,77 : **R0 ≈ 10,3 m (+24 %) et coût ≈ +44 %** par rapport au point de référence à H = 1,2.
2. Entre 0,75 et 0,85, la branche Pinj 75 MW est moins chère de 9-10 % que la branche Pinj 200 MW cartographiée en 037 : les coûts absolus de A-05i (chaîne `h_c`) sont ceux d'un optimum local → A-05i7.
3. Ce n'est pas un désaccord avec une publication (cas d'exemple PROCESS, deux optima déjà signalés par A-05h) : pas de PR.

> **Note A-11p (2026-12-28, provisoire, PR à contre-expertiser)** — les écarts TORAX/PROCESS de ce fichier viennent de calculs TORAX avec le facteur 200 de diffusion du courant (dents de scie déclenchées à chaque pas). Avec la diffusion physique, le point de cohérence passe à H ≈ 0,813-0,817, R0 ≈ 9,99-10,01 m (+19,6 à +19,9 % contre `ref` 8,34772 m), coût ≈ 723-727 (+35,0 à +35,7 % contre 535,52), interpolés dans le `resultats.csv` de cette campagne (`../../torax/a11p_audit_facteur200/tableau.txt`).
