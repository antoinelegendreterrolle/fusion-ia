# Analyse — campagne 010 : bornes du conducteur TF à plafond de champ 20 T (A-05a4, Nb3Sn, R0 libre)

> **Provisoire** (règle 3 de CLAUDE.md). Toutes les valeurs viennent de `resultats.csv` / `resultats.jsonl` de cette campagne. Question : le plateau de la campagne 005 (R0 −0,08 % de 14 à 20 T ; B_pk = 12,2 T) vient-il du conducteur ou des bornes de la référence (`c_tf_turn` max 90 kA, `dx_tf_turn_steel` min 8 mm) ?

## Résultat brut : 17 faisables sur 17 (10-23 s, `ifail` = 1)
| config | bornes relâchées | R0 (m) | ΔR0 vs b20 | B0 (T) | Pfus (MW) | coût (m$/kWh) | dr_tf_wp (m) | c_tf_turn (kA) |
|---|---|---|---|---|---|---|---|---|
| ref (plafond 14 T, base) | — | 7,9261 | +0,08 % | 5,173 | 2143,0 | 565,11 | 0,5606 | 90 |
| b15 | plafond 15 T | 7,9195 | 0 | 5,176 | 2142,7 | 564,17 | 0,5585 | 90 |
| b20 | plafond 20 T | 7,9195 | — | 5,176 | 2142,7 | 564,17 | 0,5586 | 90 |
| i100 | c_tf_turn max 100 kA | 7,8962 | −0,29 % | 5,191 | 2147,9 | 563,42 | 0,5285 | 100 |
| i120 | 120 kA | 7,8628 | −0,72 % | 5,216 | 2158,9 | 563,11 | 0,4823 | 120 |
| i170 | 170 kA | 7,8230 | −1,22 % | 5,264 | 2187,9 | 566,26 | 0,4125 | 170 |
| i200 | 200 kA | 7,8179 | −1,28 % | 5,275 | 2195,8 | 567,56 | 0,4000 | 183,3 |
| e7 | dx_tf_turn_steel min 7 mm | 7,8975 | −0,28 % | 5,184 | 2141,9 | 563,52 | 0,5219 | 90 |
| e4 | min 4 mm | 7,8390 | −1,02 % | 5,206 | 2140,0 | 562,14 | 0,4231 | 90 |
| ie120_7 | 120 kA et 7 mm | 7,8463 | −0,92 % | 5,223 | 2158,4 | 562,77 | 0,4536 | 120 |
| ie120_5 | 120 kA et 5 mm | 7,8160 | −1,31 % | 5,234 | 2157,4 | 562,28 | 0,4003 | 120 |
| ie120_4 | 120 kA et 4 mm | 7,8158 | −1,31 % | 5,234 | 2157,4 | 562,27 | 0,4000 | 120 |

(b15/b20 égaux à 5 chiffres : reproduit le plateau de 005 ; `ref` de 010 = `ref` de 005/007/009 à 7,926 m.)

## Ce que disent les chiffres
1. **Relâcher les bornes du conducteur donne au plus −1,3 % de R0** (ie120_4 : 7,8158 m ; i200 : 7,8179 m ; vs 7,9195 m à 20 T avec les bornes de référence). Le plateau de 005 n'est donc **pas** dû principalement à ces deux bornes : c'est un verrou structurel du modèle de bobine (courant critique, quench, boîtier), pas de la valeur des bornes.
2. **Les deux relâchements se recouvrent** : 200 kA seul → −1,28 % ; 4 mm seul → −1,02 % ; 120 kA + 5 mm → −1,31 %. Les deux se traduisent par une épaisseur de bobinage (`dr_tf_wp_with_insulation`) plus petite (0,5586 → 0,40 m) : interprétation (non testée) : ils libèrent la même marge de géométrie du bobinage.
3. **Une autre borne prend le relais** : à i200, ie120_5 et ie120_4, `dr_tf_wp_with_insulation (min)` (0,40 m) est atteinte (colonne `bornes_atteintes`). Elle est la prochaine à relâcher. Dans i200, `c_tf_turn` finit à 183,3 kA, sous sa borne de 200 kA.
4. **Les 12 contraintes saturées sont les mêmes** dans b20, i200, e4 et ie120_4 (courant critique TF, tension d'arrêt, point chaud, boîtier TF, etc.). Aucune ne se libère : le gain vient uniquement du déplacement des variables.
5. **Le coût ne suit pas R0** : minimum à e4 (562,14, −0,36 % vs b20 564,17), mais i200 est à 567,56 (+0,6 % malgré R0 −1,28 %) : un gros courant par spire coûte plus que le gain de taille. Les écarts de coût sont inférieurs à 1 % : à lire avec prudence.
6. B_pk ne figure ni dans `resultats.csv` ni dans la solution de `resultats.jsonl` : je ne peux pas, avec cette campagne seule, citer la valeur de B_pk (12,2 T de 005 non revérifiée).

## Réponse
Le plateau vient du modèle de conducteur et d'ingénierie de la bobine, pas des bornes de référence : leur levée ne rend que 1,3 % de R0 (avant que l'épaisseur minimale de bobinage, 0,4 m, bloque). Le champ n'est donc pas le levier de la référence Nb3Sn ; passer au HTS demande une nouvelle référence (A-05a2).

## Limites
- Provisoire (A-03 non fait). La levée de `dr_tf_wp_with_insulation` min n'a pas été testée.
- B_pk à ajouter aux colonnes de `campagne.py` pour confirmer le plateau (unité A-05a5).
