# Analyse — campagne 092 : confinement dégradé d'un écart publié (A-06b, **provisoire**)

**Question** (`campagne.json`) : que coûte une dégradation du confinement de −15 % (hfact 1,2 → 1,02 ;
écart de la prédiction ITPA20 pour ITER, Hall, Zhang, Verdoolaege, IAEA FEC 2021, diapositive 13) ?
Reprise du côté bas de 091, dont 4 configurations avaient échoué (hfact de départ au-dessus de la borne).
Chiffres : `resultats.csv`, recalculés par `prix.py` → `prix.txt`. Provisoire (règle 3) : la chaîne PROCESS
n'a pas encore reproduit une machine publiée dans la tolérance (A-02 à A-04).

## Contrôle
- `ref` : R0 8,347724027 m, coût 535,519628 m$/kWh (1990), identiques à `ref` de 091 au bit près
  (`prix.txt`, ligne 1 : True).
- 9/9 faisables ; H atteint exactement la borne imposée dans chaque configuration (1,15 ; 1,10 ; 1,05 ;
  1,02 : colonne `H`) ; mêmes 11 contraintes saturées et mêmes 4 bornes atteintes que `ref` partout
  (`prix.txt`, dernière ligne : True) ; Pinj 75,05-75,08 MW.
- La correction d'entrée (hfact de départ = borne − 0,01) suffit : aucun `code_1`.
- Les trois chemins donnent le même point : chaîne vs départ direct depuis `ref` −0,0026 % de R0
  (hfact 1,02) et −0,0023 % (1,05) ; chaîne vs démarrage à froid −0,028 % (1,02) ; hfact 1,10 de la
  chaîne vs celui de 091 (à froid) −0,029 % (`prix.txt`).

## Résultats (chaîne `r_`, gain relatif vs `ref`)

| hfact (H) | R0 (m) | ΔR0 | Δcoût | 089 extrapolé linéairement (ΔR0 / Δcoût) |
|---|---|---|---|---|
| 1,15 (−4,2 %) | 8,49295 | +1,74 % | +2,56 % | +1,59 / +2,25 % |
| 1,10 (−8,3 %) | 8,65522 | +3,68 % | +5,61 % | +3,17 / +4,50 % |
| 1,05 (−12,5 %) | 8,83161 | +5,80 % | +9,06 % | +4,76 / +6,75 % |
| **1,02 (−15 %)** | **8,94632** | **+7,17 %** | **+11,39 %** | +5,71 / +8,10 % |

Pour comparaison, +15 % (091, `r_h1_38`) : −5,46 % de R0, −7,57 % de coût.

## Lecture
1. **Un écart publié de confinement en moins coûte +7,2 % de R0 et +11,4 % de coût** (hfact 1,02),
   contre −5,5 % / −7,6 % pour un écart en plus : le prix du confinement est **asymétrique**,
   1,31 fois plus fort sur R0 et 1,51 fois sur le coût du côté défavorable (`prix.txt`).
2. La courbe est convexe : l'écart au linéaire de 089 croît régulièrement (+0,15 point de R0 à 1,15,
   +1,46 point à 1,02). Rien d'inattendu : à contraintes actives fixées, R0 varie comme une puissance
   négative de H, donc plus vite quand H diminue.
3. Aucune contrainte ne change de statut sur toute la plage 1,02-1,38 (091 et 092) : la machine reste
   sur la même branche et c'est sa taille qui absorbe le confinement manquant.
4. **Classement à effort égal** (limites qui ont un écart publié lu) : l'incertitude du confinement
   pèse −5,5 / +7,2 % de R0, contre ≤ 0,8 % pour les choix d'ingénierie TF de DEMO A (091). Conclusion
   de 089 et 091 renforcée : le verrou 5 (physique du cœur) domine, et le risque (confinement plus
   faible que prévu) coûte plus que la chance ne rapporte. Rien de surprenant : pas de PR.

## Ce qui reste
- Densité, q95, palier, divertor, Tresca du CS, τα/τE : pas d'écart publié lu (A-06b2).
- Au point de 700 MWe, hfact n'est plus en butée (PR #10, A-06c) : ce prix du confinement vaut pour la
  machine de 400 MWe de la base `large_tokamak_rr10_IN.DAT`.
