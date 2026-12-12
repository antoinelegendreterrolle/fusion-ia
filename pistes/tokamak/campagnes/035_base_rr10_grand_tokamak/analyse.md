# Analyse — campagne 035 : contrôle de la base `large_tokamak_rr10_IN.DAT` (A-05h)

> Statut : **contrôle réussi par continuation, provisoire** (le grand tokamak n'est pas une machine publiée ; A-04 ARC reste à faire). Tous les chiffres viennent de `resultats.csv` (9 configurations, 7 faisables) et de `../029_grand_tokamak_rr10/resultats.csv`.

## Question
La nouvelle base `references/large_tokamak_rr10_IN.DAT` (copie de `large_tokamak_IN.DAT`, seule `f_p_plasma_core_rad_reduction` passe de 0,6 à 1,0) redonne-t-elle les points rr 1,0 obtenus en 029 par continuation rr 0,6 → 0,8 → 1,0 ?

## Continuation en puissance (même branche) : accord
Chaîne `p400` (démarrage à froid) → `c500` → … → `c900`, comparée à la chaîne `p400_rr10` → `r500` → … → `r900` de 029.

| 035 | 029 | R0 (m) 035 | ΔR0 | coût 035 | Δcoût | Pinj 035 / 029 (MW) |
|---|---|---|---|---|---|---|
| `c600` | `r600` | 8,83243 | −0,071 % | 413,820 | −0,270 % | 75,15 / 76,22 |
| `c700` | `r700` | 9,42006 | −0,005 % | 403,455 | −0,029 % | 75,05 / 75,31 |
| `c800` | `r800` | 10,14925 | −0,002 % | 408,360 | −0,005 % | 75,04 / 75,04 |
| `c900` | `r900` | 10,90774 | +0,000 % | 420,668 | +0,000 % | 75,08 / 75,08 |

À partir de 700 MWe, l'accord est meilleur que 0,03 % (critère de la campagne : ≤ 0,1 %) ; à 900 MWe, Pfus 3009,78 MW, Q 39,062, H 0,8775 sont identiques à 029 à 1e-6 près. À 600 MWe l'écart de coût (−0,27 %) vient d'un Pinj un peu différent (75,15 contre 76,22 MW) : même branche, point voisin.

## Démarrage à froid à 400 MWe : l'autre branche de chauffage
`ref` et `p400` (identiques entre eux) démarrent à froid de la nouvelle base et **ne retombent pas** sur `ref_rr10` / `p400_rr10` de 029 :

| | R0 (m) | coût | Pinj (MW) | Pfus (MW) | Q | B0 (T) | Ip (MA) |
|---|---|---|---|---|---|---|---|
| `ref` 035 (à froid) | 8,34772 | 535,520 | 75,08 | 1624,90 | 21,39 | 4,812 | 18,910 |
| `ref_rr10` 029 (continuation) | 8,30607 | 603,607 | 200,00 | 2156,96 | 10,75 | 5,300 | 20,723 |
| écart | **+0,50 %** | **−11,28 %** | −62,5 % | −24,7 % | +99,1 % | −9,2 % | −8,7 % |

- Les deux points sont faisables (`ifail` 1), avec H à sa borne (1,2) : ce sont **deux optima locaux**. Le critère de PROCESS (R0 minimal) préfère celui de 029 (R0 plus petit de 0,50 %), mais celui de 035 coûte 11,3 % de moins. C'est le même phénomène que A-05b3 (009 : démarrages à froid à R0 +0,1 à +1,6 %, coût −6,7 à −8,6 %, Pinj 75 MW au lieu de 200) et que la bascule de branche de 029 (dès `r600`).
- Conséquence : `c500` (8,59331 m, coût 461,43, Pinj 75,1 MW) diffère de `r500` (8,58182 m, 520,10, Pinj 200 MW) de +0,13 % en R0 et −11,28 % en coût ; les chaînes se rejoignent à 600 MWe, où 029 avait déjà basculé.
- Pour toute campagne future sur la nouvelle base, le contrôle `ref` vaut **8,34772 m / 535,520** (démarrage à froid, branche à faible Pinj), et non 8,30607 / 603,607.

## Démarrages à froid à 700 et 900 MWe : échecs sans déplacement
`froid700` et `froid900` : `ifail` 5, R0 8,0 m (valeur initiale de la base), Pnet 96,2 MWe : le solveur n'a fait aucun pas. Ce n'est pas une infaisabilité (règle 4) : `c700` et `c900`, mêmes paramètres atteints par continuation, sont faisables. L'indépendance au chemin n'est donc pas testable par démarrage à froid au-delà de 400 MWe (comme en 011/013, où les démarrages à froid à haute puissance étaient déjà non concluants).

## Conclusion
- La base `large_tokamak_rr10_IN.DAT` est **validée** : par continuation, elle redonne les points de 029 à ≤ 0,07 % en R0 et ≤ 0,27 % en coût (≤ 0,03 % dès 700 MWe).
- Le point de référence à 400 MWe dépend du chemin : deux optima locaux (Pinj 200 ou 75 MW), écart de R0 0,50 %, de coût 11,3 %. Les « prix » à 400 MWe (029 : R0 +4,8 %, coût +6,8 % de rr 0,6 à rr 1,0, sur la branche à Pinj 200 MW) sont donc des comparaisons à branche fixée ; sur la branche à faible Pinj, le coût de `ref` (535,52) est même inférieur à celui de `ref` à rr 0,6 (565,11, Pinj 200 MW, 029) — comparaison entre branches, non interprétable comme un effet de rr. Raison de plus pour A-05e (critère de coût).
