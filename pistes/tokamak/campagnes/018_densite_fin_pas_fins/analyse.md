# Analyse — campagne 018 : limite de densité, pas fins sous ×0,84 (A-05c3, R0 libre)

> **Provisoire** (règle 3 de CLAUDE.md) : chaîne PROCESS reproduite sur SPARC (±10 %, A-02), pas sur ITER (A-03 non validée). Toutes les valeurs viennent de `resultats.csv` / `resultats.jsonl` de cette campagne (colonnes `R0_m`, `B0_T`, `Ip_MA`, `Pfus_MW`, `Pinj_MW`, `Q`, `ne_m3`, `coe_mUSD_kWh_1990`, `ifail`, `bornes_atteintes` ; marges dans `contraintes` du jsonl). Critère : minimiser R0, Pnet = 400 MWe, facteur `f_nd_plasma_electron_limit_max` (base 1,0).

## Résultat brut : 6 faisables sur 12
- Faisables : la chaîne `ref`, `dnb0_95`, `dnb0_90`, `dnb088`, `dnb086`, `dnb084`. Non faisables (6, tous `ifail` 5, 11,8 à 21,5 s) : `dnb0835`, `dnb083`, `dnb0825`, `dnb082` (branches parallèles depuis `dnb084`) ; `dnb082_ne`, `dnb080_ne` (densité de départ abaissée).
- **Contrôle** : `ref` (R0 7,926 m), `dnb0_90` (8,341 m) et `dnb084` (8,564 m ; Pfus 1637,1 MW ; Pinj 75,06 MW ; coût 571,12) redonnent 016 (R0 à 0,01 % près).

## Les quatre pas fins sortent tous du même point
| config | facteur | R0 (m) | Pfus (MW) | Pinj (MW) | nₑ (m⁻³) | coût (m$/kWh) | `ifail` | violation de la limite de densité | boîtier TF | durée (s) |
|---|---|---|---|---|---|---|---|---|---|---|
| dnb084 | 0,84 | 8,5643 | 1637,1 | 75,06 | 6,7156e19 | 571,12 | 1 | — | — | 147,0 |
| dnb0835 | 0,835 | 8,5643 | 1637,1 | 75,06 | 6,7156e19 | 570,42 | 5 | −0,0060 | −0,0084 | 21,3 |
| dnb083 | 0,83 | 8,5643 | 1637,1 | 75,06 | 6,7156e19 | 570,42 | 5 | −0,0120 | −0,0084 | 21,5 |
| dnb0825 | 0,825 | 8,5643 | 1637,1 | 75,06 | 6,7156e19 | 570,42 | 5 | −0,0182 | −0,0084 | 21,5 |
| dnb082 | 0,82 | 8,5643 | 1637,1 | 75,06 | 6,7156e19 | 570,42 | 5 | −0,0244 | −0,0084 | 21,3 |

- **Même sans déplacement du solveur**, même pour un pas de seulement −0,005 (−0,6 %) : R0, Pfus, Pinj et nₑ sont identiques à `dnb084` aux chiffres donnés. La violation de la limite de densité est celle de la limite abaissée (−0,60 % à ×0,835, soit 1 − 0,835/0,84 = 0,0060 ; −2,44 % à ×0,82). Les autres violations sont les mêmes pour les quatre pas : boîtier TF −0,0084, densité de courant critique TF −0,0016, durée de combustion −9e-5, marge de température du CS −9e-6.
- Les 4 pas échouent donc de la même façon, quelle que soit la taille du pas : l'impossibilité de les résoudre ne vient pas du pas mais du point `dnb084` lui-même. Le fait que la solution de `dnb084` ait des marges ≈ 0 sur 11 contraintes (jsonl) et que quatre bornes soient atteintes (`hfact` max, `q95` min, `dx_tf_turn_steel` min, `c_tf_turn` max) en fait un coin dont le solveur ne sort pas. **Hypothèse (non testée ici)** : sur la branche à faible chauffage, la borne `hfact` max de la référence (1,2) bloque ; elle est testée par la campagne 020.
- **Pas d'infaisabilité établie** (règle 4) : on a un solveur immobile, pas une contrainte qui casse.

## Départs à densité abaissée
| config | facteur | nₑ départ (m⁻³) | R0 (m) | Pfus (MW) | Pinj (MW) | `ifail` | violations principales |
|---|---|---|---|---|---|---|---|
| dnb082_ne | 0,82 | 6,4e19 | 8,5643 | 1408,5 | 85,84 | 5 | puissance nette −0,274 ; nₑ₀ > nₑ pedestal −0,103 ; durée −0,030 |
| dnb080_ne | 0,80 | 6,2e19 | 8,5643 | 1273,4 | 92,13 | 5 | puissance nette −0,436 ; nₑ₀ > nₑ pedestal −0,169 ; durée −0,050 |

- R0 (8,5643 m) et B0 (5,14 T) sont encore ceux de `dnb084` ; seules la densité (imposée par le départ) et donc Pfus (1637 → 1408 → 1273 MW) changent : le solveur n'a pas bougé. Partir d'une densité abaissée d'ordre 5 à 8 % sous celle de `dnb084` donne une puissance nette trop faible (−27 % et −44 %) : la densité plus basse, à champ et courant inchangés, fait perdre de la puissance de fusion, que le solveur ne compense pas ; ce départ n'aide pas.

## Réponses aux questions de A-05c3
1. **Où commence réellement l'infaisabilité de la limite de densité ?** Non établi. Dernier point faisable : ×0,84 ; jusqu'à ×0,835 (pas de −0,6 %) les calculs échouent sans bouger ; le seuil physique reste à trouver, en débloquant le solveur (campagne 020 : borne `hfact` max et `c_tf_turn` max relâchées).
2. **Le départ abaissé aide-t-il ?** Non : `dnb082_ne` et `dnb080_ne` ne déplacent pas R0 ni B0.
3. **Contrainte qui casse :** aucune identifiable : les violations résiduelles sont la limite de densité abaissée elle-même (−0,6 % à −2,4 %), le boîtier TF (−0,84 %) et la densité de courant critique TF (−0,16 %), toutes petites ; l'« échec » est une immobilité du solveur (VMCON `ifail` 5).

## Conclusion
- Sur la branche à faible chauffage (Pinj 75 MW), la limite de densité ne peut être abaissée de ne serait-ce que 0,6 % sous ×0,84 avec les bornes de la référence : soit un vrai mur (hfact max = 1,2, `c_tf_turn` max = 90 kA, bornes atteintes), soit un coin non résolu par le solveur. La campagne 020 teste le premier cas en relâchant ces bornes.
- Rien de surprenant au sens de la règle 9 : pas de PR.
