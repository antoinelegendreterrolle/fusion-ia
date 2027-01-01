# Analyse — campagne 091 : prix des verrous à « effort égal » (A-06b, **provisoire**)

**Question** : le classement des verrous de 089 (chaque limite relâchée de 10 %) change-t-il si
chaque limite est déplacée d'un écart **publié** ? Sources des écarts : `campagne.json`
(description) et DESK A-06b. Chiffres : `resultats.csv`, recalculés par `prix.py` → `prix.txt`.
Provisoire (règle 3) : la chaîne PROCESS n'a pas encore reproduit une machine publiée dans la
tolérance (A-02 à A-04).

## Contrôle
`ref` : R0 8,347724 m, coût 535,520 m$/kWh (1990), identiques à `ref` de 089 au bit près
(`prix.txt`, ligne 1). Pinj 75,1 MW pour toutes les faisables (branche à faible chauffage) ;
les 11 contraintes saturées et les 4 bornes atteintes sont les mêmes que `ref` dans les
9 configurations faisables (`prix.txt`, dernière ligne : True).

## Résultats (gain relatif vs `ref`, départ `ref` / à froid)

| Déplacement publié | ΔR0 | Δcoût | 089 pour 10 % (ΔR0 / Δcoût) | 089 extrapolé linéairement |
|---|---|---|---|---|
| hfact 1,2 → 1,38 (+15 %, 1 écart ITPA20) | −5,46 / −5,42 % | −7,57 / −7,48 % | −3,81 / −5,40 % | −5,71 / −8,10 % |
| hfact 1,2 → 1,10 (−8,3 %) | +3,71 % (à froid) | +5,69 % | — | +3,17 / +4,50 % |
| Tension de décharge TF 10 → 20 kV (DEMO A) | −0,78 / −0,74 % | −0,93 / −0,81 % | −0,17 / −0,28 % | −1,72 / −2,83 % |
| Boîtier TF 750 → 660 MPa (DEMO A, plus sévère) | +0,80 / +0,85 % | +1,95 / +2,06 % | −0,61 / −1,46 % | +0,73 / +1,75 % |
| 20 kV et 660 MPa ensemble (`r_demo_a`) | +0,08 % | +1,13 % | | somme des isolés +0,02 % |

Valeurs absolues : `r_h1_38` R0 7,892163 m, coût 494,998 ; `r_v20kv` 8,282494 m, 530,559 ;
`r_boitier660` 8,414769 m, 545,958 ; `r_demo_a` 8,354151 m, 541,586 ; `r_h1_10` 8,657750 m,
565,972 (`resultats.csv`).

## Lecture
1. **Confinement** : un écart publié de la loi d'échelle (+15 %) vaut −5,46 % sur R0 et −7,57 %
   sur le coût, presque la règle de trois de 089 (−5,71 / −8,10 %) : le prix de hfact est à peu
   près linéaire sur cette plage (léger fléchissement du côté favorable). Côté défavorable,
   −8,3 % coûte +3,71 % de R0, un peu plus que le linéaire (+3,17 %).
2. **Tension de décharge** : doubler la limite (effort « DEMO A ») ne rapporte que −0,78 % de R0 :
   très sous-linéaire (le linéaire de 089 prédisait −1,72 %). Aucune contrainte ne se libère
   (mêmes actives) : les autres limites TF, saturées elles aussi, prennent le relais en continu.
3. **Boîtier TF** : la valeur DEMO A est plus sévère que la base (660 au lieu de 750 MPa) ;
   l'appliquer coûte +0,80 % de R0 et +1,95 % de coût, proche du linéaire (+0,73 / +1,75 %).
4. **Les deux choix DEMO A ensemble** se compensent sur R0 (+0,08 %, somme des isolés +0,02 %),
   mais pas sur le coût (+1,13 %).
5. **Classement à effort égal** (sur les limites qui ont un écart publié lu) : le confinement
   domine d'un facteur ≈ 7 sur R0 (−5,46 % contre −0,78 %) ; l'écart avec l'ingénierie TF est
   plus grand qu'avec la règle des 10 % (facteur 22 entre hfact et la tension dans 089, mais pour
   des efforts non comparables). Conclusion de 089 renforcée : le verrou 5 (physique du cœur) est
   celui qui rapporte le plus ; les marges d'ingénierie TF publiées pèsent ≤ 1 % de R0.

## Échecs
`r_h1_15`, `r_h1_05`, `r_h1_02`, `f_h1_02` : `code_1` en 3,7-6,8 s. C'est l'erreur d'entrée déjà
décrite au CIMETIÈRE (2026-12-05, A-05b2) : le `hfact` de départ (1,2 de `ref`, 1,1 de la base ou de
`r_h1_10`) est au-dessus de la nouvelle borne, pyvmcon refuse le point de départ. Pas une
infaisabilité (règle 4). `r_h1_10` a réussi parce que, son départ ayant échoué, il est parti à
froid avec le `hfact` 1,1 de la base (égal à la borne, `ci.log`). Reprise avec le `hfact` de départ
sous la borne : campagne 092.

## Ce qui reste
- Côté bas à −15 % (hfact 1,02) : campagne 092.
- Densité, q95, palier, divertor, Tresca du CS, τα/τE : pas d'écart publié lu (A-06b2).
- La nature du ± de la diapositive ITPA20 (1σ ou autre) n'est pas écrite : l'« écart » reste
  une convention de l'agent (réversible).
