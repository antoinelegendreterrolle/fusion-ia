# Analyse — campagne 008 : bas de plage de `hfact` (A-05b2, Nb3Sn, R0 libre)

> **Provisoire** (règle 3 de CLAUDE.md) : chaîne PROCESS reproduite sur SPARC (±10 %, A-02) mais pas sur ITER (A-03). Toutes les valeurs viennent de `resultats.csv` / `resultats.jsonl` de cette campagne, sauf mention explicite du test local. Question posée : où commence l'infaisabilité réelle quand on baisse la borne haute de `hfact` (`boundu(10)`) de 1,2 à 0,8, et l'échec de 007 vient-il d'un mauvais départ ou d'une limite ?

## Résultat brut : 4 faisables sur 18, 14 en échec `code_1` en 2,6-5,2 s

| Config | borne `hfact` | départ | statut | durée (s) | R0 (m) | coût (m$/kWh) |
|---|---|---|---|---|---|---|
| ref | 1,20 | froid (base : hfact initial 1,1) | ok | 60,3 | 7,926 | 565,1 |
| h118 | 1,18 | ref | code_1 | 3,0 | — | — |
| h116 | 1,16 | froid (h118 non faisable) | ok | 29,3 | 8,053 | 576,0 |
| h114 | 1,14 | h116 (faisable) | code_1 | 2,6 | — | — |
| h112 | 1,12 | froid (h114 non faisable) | ok | 28,5 | 8,188 | 588,0 |
| h110 … h80 (10 configs de la chaîne) | 1,10 → 0,80 | config précédente | code_1 | 2,6-2,9 | — | — |
| froid_h115 | 1,15 | froid | ok | 60,4 | 8,086 | 578,9 |
| froid_h100, froid_h80 | 1,0 ; 0,8 | froid | code_1 | 5,2 ; 5,0 | — | — |

Les 4 points faisables sont cohérents avec la série de 007 (R0 8,260 m à 1,10 ; 7,926 m à 1,20) : R0 = 8,188 (1,12), 8,086 (1,15), 8,053 (1,16), décroissant avec `hfact`, `hfact` obtenu exactement sur la borne, 12 contraintes saturées comme pour `ref` (colonnes `bornes_atteintes` et `actives` de `resultats.csv`).

## Le motif des échecs n'a rien de physique
- **Tous** les échecs ont la même signature : durée 2,6-5,2 s, aucune solution, alors que les points faisables durent 28-60 s.
- Règle qui prédit les 18 résultats : **la configuration échoue exactement quand la valeur de départ de `hfact` dépasse la nouvelle borne**. Le départ vaut la valeur de la solution précédente en continuation (1,2 pour `ref` → échec de `h118`, borne 1,18 ; 1,16 pour `h116` → échec de `h114`, borne 1,14 ; etc.) ou 1,1 (valeur de la base) à froid : `froid_h115` (1,1 ≤ 1,15) converge, `froid_h100` (1,1 > 1,0) et `froid_h80` (1,1 > 0,8) échouent ; de même `h1_15` et `h1_1` de 007.
- **Test local confirmant le mécanisme** (une config, PROCESS v3.4.2, 2026-12-05) : borne 1,0 avec `hfact` de départ 1,1 → `ValueError: x is initially in an infeasible region because at least one x is greater than an upper bound` (pyvmcon `vmcon.py` ligne 137), 7,5 s. Même borne avec `hfact` de départ 0,95 → faisable (R0 8,792 m, Pfus 1641 MW, Q 21,5, coût 577,6, 149 s ; essai local, hors campagne).
- La chaîne de 008 (par pas de 0,02 en continuation) n'a donc pas pu tester la continuation vers le bas : la cause des échecs de 007 **et** de 008 est une erreur d'entrée (départ hors bornes), pas une limite de la machine. La règle 4 de CLAUDE.md est respectée : aucune infaisabilité n'est déclarée.

## Réponse à la question
1. **Où commence l'infaisabilité ?** Non déterminé : aucune configuration de cette campagne n'a atteint une vraie limite. Le test local à 1,0 est faisable, donc l'infaisabilité (si elle existe) est en dessous de 1,0.
2. **La continuation depuis `ref` par pas de 0,02 fonctionne-t-elle vers le bas ?** Non testé, pour la raison ci-dessus.
3. **Fait nouveau, à confirmer par la campagne 009 (pas encore une conclusion)** : à 1,0 en démarrage à froid, Pfus vaut 1641 MW (contre 2143 MW pour `ref`) et Q 21,5 (contre 10,7), avec 11 contraintes saturées au lieu de 12 (la limite de puissance injectée n'est plus saturée) : c'est un autre optimum local que la tendance de 007, avec un coût de 577,6 inférieur à celui de `h1_1` (594,4, R0 8,260 m) malgré un R0 plus grand (8,792 m). La série n'est donc peut-être pas continue ; à vérifier avec la continuation.

## Suite
- Campagne `009_hfact_bas_continuation` (A-05b3) : `hfact` de départ placé sous la borne, chaîne de 1,18 à 0,6 et 5 démarrages à froid pour comparer les optima.
- `campagne.py` : la colonne `erreur` est désormais renseignée aussi quand PROCESS plante après avoir écrit un MFILE partiel (c'était le cas ici : `erreur` vide dans `resultats.jsonl`).
