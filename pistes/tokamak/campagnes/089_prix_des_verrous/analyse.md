# Analyse — 089 : prix de chaque verrou (A-06)

> Analyse du 2026-12-31 (exécution de 04:15). Chiffres : `resultats.csv` de cette campagne,
> recalculés par `prix.py` (sortie `prix.txt`). Chaîne 0D validée sur SPARC, ITER et ARC (A-02 à A-04,
> décision S-03) : le **classement relatif** est une tendance utilisable ; les **valeurs** restent
> **provisoires** (base `large_tokamak_rr10_IN.DAT`, hypothèses de la référence hfact 1,2, q95 3, n ≤ n_G).

## Question
Pour chaque limite qui dimensionne la machine de 400 MWe (11 contraintes saturées, 4 bornes atteintes,
plus l'objectif 400 MWe pour l'échelle), combien gagne-t-on en taille (R0) et en coût de l'électricité
(`coe_mUSD_kWh_1990`) si on la relâche de 10 % ?

## Contrôles
- 55 configurations, **55 faisables** (`resultats.csv`, colonne `faisable`), aucune contrainte violée.
- `ref` : R0 8,347724 m, coût 535,520 ; `ref_h` : 8,306071 m, 603,607 (`prix.txt`), égaux à 084
  (8,34772 / 535,52 et 8,30607 / 603,61) aux décimales publiées.
- **Plancher de bruit** : relâcher une limite *non active* doit ne rien changer. `f_c30_chauffage_max`
  (chauffage non saturé sur la branche Pinj 75 MW) redonne `ref` au bit près (8,347724 / 535,519) ;
  depuis `ref`, `r_c30` et `r_c60` donnent tous deux R0 −0,05 %, coût −0,12 % (8,343683 / 534,870) :
  c'est le déplacement du solveur au redémarrage, pas un effet. **Tout gain inférieur à ≈ 0,05 % en R0
  et ≈ 0,12 % en coût est dans le bruit** pour les départs `r_`.

## Résultat : tableau trié par gain de R0 (départ à froid `f_`, base `ref`)
Gain en % pour une limite relâchée de 10 % ; f = à froid, r = depuis `ref` (Pinj 75 MW), h = depuis `ref_h` (Pinj 200 MW).

| Rang | Limite relâchée de 10 % | ΔR0 f | ΔR0 r | ΔR0 h | Δcoût f | Δcoût r | Δcoût h |
|---|---|---|---|---|---|---|---|
| 1 | Confinement : hfact max 1,2 → 1,32 (borne) | −3,76 | −3,81 | −3,91 | −5,30 | −5,40 | −4,65 |
| 2 | Densité : n ≤ 1,0 → 1,1 n_G (c05) | −2,36 | −2,38 | −3,45 | −4,49 | −4,55 | −5,87 |
| 3 | Stabilité : q95 min 3,0 → 2,7 (borne) | −1,54 | −1,58 | −2,50 | −4,00 | −4,11 | −5,30 |
| 4 | Durée de palier 7200 → 6480 s (c13) | −1,34 | −1,39 | −1,10 | **+1,57** | **+1,46** | **+1,94** |
| — | (échelle) objectif 400 → 360 MWe (c16) | −1,29 | −1,31 | −1,33 | +7,63 | +7,55 | +7,72 |
| 5 | Divertor : PsepBt/qAR 10 → 11 (c68) | −1,21 | −1,25 | −0,82 | −1,72 | −1,81 | −1,12 |
| 6 | Solénoïde central : Tresca 750 → 825 MPa (c72) | −0,83 | −0,88 | −0,68 | −0,55 | −0,66 | −0,42 |
| 7 | Bobine TF : boîtier 750 → 825 MPa (c31) | −0,56 | −0,61 | −0,77 | −1,34 | −1,46 | −1,59 |
| 8 | Cendres d'hélium : τα/τE 5 → 4,5 (c62) | −0,38 | −0,42 | −0,79 | −0,91 | −1,00 | −1,47 |
| 9 | Spire TF : courant max 90 → 99 kA (borne) | −0,17 | −0,22 | −0,26 | −0,00 | −0,12 | −0,13 |
| 10 | Spire TF : acier min 8 → 7,2 mm (borne) | −0,16 | −0,20 | −0,21 | −0,02 | −0,13 | −0,07 |
| 11 | Bobine TF : point chaud au quench 150 → 165 K (c35) | −0,15 | −0,20 | −0,21 | −0,26 | −0,38 | −0,33 |
| 12 | Bobine TF : tension de décharge 10 → 11 kV (c34) | −0,12 | −0,17 | −0,18 | −0,16 | −0,28 | −0,23 |
| 13 | Bobine TF : courant critique 0,7 → 0,77 (c33) | −0,02 | −0,07 | −0,02 | −0,09 | −0,21 | −0,06 |
| 14 | Chauffage max 200 → 220 MW (c30, actif sur `h` seulement) | −0,00 | −0,05 | −0,22 | −0,00 | −0,12 | **+1,73** |
| 15 | Solénoïde : marge en température 1,5 → 1,35 K (c60) | +0,00 | −0,05 | +0,00 | +0,00 | −0,12 | +0,00 |
| — | **Tout relâché ensemble** (15 limites, sans c16) | −10,72 | −12,13 | −11,70 | −13,23 | +1,00 | −10,40 |

Valeurs absolues (R0, coût, Pinj) : `resultats.csv`, lignes de même nom (préfixe `f_`, `r_`, `h_`).

## Lecture
1. **Les trois hypothèses de physique du plasma dominent** : confinement (hfact), densité (Greenwald)
   et q95 valent ensemble −7,66 % de R0 et −13,79 % de coût à froid (somme des rangs 1-3), contre
   **−1,18 % de R0 pour les six limites de la bobine TF réunies** (c31, c33, c34, c35 et les deux bornes
   de spire : −0,56 −0,02 −0,12 −0,15 −0,17 −0,16). Le classement est le même depuis les trois départs.
2. **Saturé ne veut pas dire cher.** c60 (marge du solénoïde) est saturée dans les 55 configurations
   (`verrous.md`) mais la relâcher ne change rien au bit près (`f_c60` = `ref`, `h_c60` = `ref_h` à 1e-6 m) :
   son prix est nul à la résolution du solveur. c33 (courant critique TF) vaut −0,02 % : dès qu'on la
   relâche, la **marge en température du supraconducteur TF** prend le relais (`actives` de `f_c33`).
3. **Taille et coût ne vont pas toujours dans le même sens.** La figure de mérite est R0 : raccourcir le
   palier (c13) réduit R0 de 1,34 % mais **renchérit l'électricité de 1,57 %** ; plus de chauffage
   (c30 sur la branche `h`) : R0 −0,22 %, coût +1,73 %. Ce ne sont pas des verrous au sens du coût.
4. **Non-additivité et relais.** Tout relâcher donne −10,72 % de R0 à froid, contre −12,61 % pour la somme
   des gains isolés (−11,70 % contre −15,12 % depuis `h`). Les relais sont la **limite de β** et la marge en
   température du supraconducteur TF (+ l'épaisseur minimale du bobinage TF à froid) ; q95 et le courant
   critique TF ne sont plus actifs (`actives`, `bornes_atteintes` de `f_tout`, `h_tout`).
5. **Le choix de branche pèse autant qu'un verrou.** Tout relâché depuis `ref`, le solveur part sur la branche
   Pinj 220 MW : R0 −12,13 % mais coût **+1,00 %** ; à froid il reste à Pinj 75 MW : R0 −10,72 %, coût
   −13,23 % (`r_tout`, `f_tout`). Même constat qu'en A-05e : la branche, pas le critère.

## Réserves
- **10 % n'est pas le même effort partout** : 10 % de confinement (hfact 1,32 ≈ H98 1,16 dans la convention
  de la base, facteur 0,88 de A-02h) est une hypothèse de physique ambitieuse ; 10 % de contrainte admissible
  sur un acier ou 1 kV de tension de décharge est un choix d'ingénierie. Le tableau mesure la **sensibilité**
  de la machine, pas le coût de R&D pour obtenir le relâchement.
- Les modèles d'aimant TF de PROCESS supposent du Nb₃Sn (`fiches/reference_large_tokamak.md`, contrainte 4) :
  le faible prix des limites TF vaut pour cette technologie et cette base, pas pour une machine HTS compacte.
- Petits gains (< 0,2 %) à lire avec le plancher de bruit ci-dessus.

## Conclusion
Sur la machine de 400 MWe, le classement chiffré est : **confinement > densité > q95 > divertor ≈ durée de
palier (taille seulement) > solénoïde central > boîtier TF > cendres d'hélium ≫ le reste de la bobine TF**.
Rien d'inattendu par rapport aux leviers déjà mesurés (A-05c, A-05i16 : densité ×2 −14,6 % de R0, q95 2,0
−5,6 %, hfact 1,5 −7,9 %) ; pas de PR. Confrontation au tableau qualitatif : `fiches/prix_des_verrous.md`.
