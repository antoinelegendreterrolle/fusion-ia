# Analyse — campagne 095 : prix à effort égal, limites restantes (A-06b2, **provisoire**)

**Question** : que coûte (ou rapporte) chaque limite restée sans écart publié en A-06b, quand on la
place à une valeur **publiée** : Tresca du solénoïde (ITER 667, EU-DEMO 600, fatigue 375, CHSN01
1000 MPa ; base 750), divertor (EU DEMO1 9 MW T/m ; base 10), densité (0,9 n_G ; base 1,0), cendres
(τα/τE 4 ; base 5) ? Sources et citations : `sources_limites.md`. Chiffres : `resultats.csv`,
recalculés par `prix.py` → `prix.txt`. Provisoire (règle 3) : la chaîne PROCESS n'a pas encore
reproduit une machine publiée dans la tolérance (A-02 à A-04). Figure de mérite : R0 (comme 089).

## Contrôle
`ref` : R0 8,3477240267 m, coût 535,519628 m$/kWh (1990), identiques à `ref` de 089 et de 091 aux
dix chiffres imprimés (`prix.txt`, lignes 1-3). 16/18 configurations faisables ; Pinj 75,0-75,1 MW
partout sauf `f_div9` (200 MW, borne haute du chauffage active) (`prix.txt`, tableau des valeurs).

## Résultats (écart relatif vs `ref`, chaîne `r_` / direct `d_` / froid `f_`)

| Limite placée à une valeur publiée | ΔR0 | Δcoût | 089 pour +10 % (r) | 089 extrapolé linéairement |
|---|---|---|---|---|
| Tresca CS 667 MPa (ITER) | +1,35 % | +0,90 % | −0,88 / −0,66 % | +0,97 / +0,73 % |
| Tresca CS 600 MPa (EU-DEMO) | +3,06 / +3,06 / +3,10 % | +2,27 / +2,27 / +2,39 % | | +1,76 / +1,33 % |
| Tresca CS 500 MPa | +7,09 % | +5,76 % | | +2,93 / +2,21 % |
| Tresca CS 450 MPa | +13,72 % | +22,47 % | | +3,52 / +2,65 % |
| Tresca CS 375 MPa (fatigue) | **échec** (chaîne et froid) | | | +4,40 / +3,31 % |
| Tresca CS 1000 MPa (CHSN01) | −1,94 % | −1,23 % | | −2,93 / −2,21 % |
| Divertor 9 MW T/m (EU DEMO1) | +1,19 % (r) / +0,46 % (f) | +1,67 % (r) / **+14,35 %** (f) | −1,25 / −1,81 % | +1,25 / +1,81 % |
| Densité 0,9 n_G | +2,78 / +2,85 % | +5,97 / +6,16 % | −2,38 / −4,55 % | +2,38 / +4,55 % |
| τα/τE min 4 (ITER FDR) | −0,75 / −0,72 % | −1,79 / −1,71 % | −0,42 / −1,00 % | −0,83 / −2,00 % |
| Ensemble prudent : CS 600 + divertor 9 + boîtier TF 660 | +5,50 / +5,55 % | +6,66 / +6,79 % | | somme des isolés +5,05 % |

Valeurs absolues (`resultats.csv`, colonnes `R0_m`, `coe_mUSD_kWh_1990`) : `r_cs667` 8,460294 m / 540,366 ;
`r_cs600` 8,602903 / 547,699 ; `r_cs500` 8,939763 / 566,363 ; `r_cs450` 9,493442 / 655,855 ;
`r_cs1000` 8,185609 / 528,936 ; `r_div9` 8,447449 / 544,463 ; `f_div9` 8,386281 / 612,368 ;
`r_dens090` 8,579830 / 567,516 ; `r_tae40` 8,284926 / 525,920 ; `r_prudent` 8,806666 / 571,171.

## Lecture
1. **Le solénoïde central est un verrou convexe, à effet de seuil.** La pente de R0 par MPa retiré
   passe de 0,136 cm/MPa (750 → 667) à 0,213, 0,337 puis 1,107 cm/MPa (500 → 450) (`prix.txt`,
   « Chaîne CS »). Jusqu'à 600 MPa, le prix est 1,4 à 1,7 fois l'extrapolation linéaire de 089
   (+3,06 % contre +1,76 %) ; à 450 MPa, 3,9 fois (+13,72 % contre +3,52 %). Dès 667 MPa, la densité
   de courant du solénoïde (« CS coil BOP current density limit ») devient active et la marge en
   température du solénoïde se libère (`prix.txt`, « Relais »). À 450 MPa, la machine change de
   régime : q95 quitte sa borne basse, l'épaisseur du solénoïde `dr_cs` atteint sa borne basse,
   B0 passe de 4,578 T (500 MPa) à 5,575 T et le coût fait +22,47 %. Ce saut peut être un changement
   de branche de l'optimiseur : à vérifier (campagne 096).
2. **Le relâchement sur le solénoïde rapporte peu** : le conducteur CHSN01 à 1000 MPa (+33 %) ne
   gagne que −1,94 % de R0, moins que la règle de trois (−2,93 %). Le solénoïde est donc un verrou
   quand on durcit, pas un levier quand on relâche.
3. **Les trois autres limites sont presque linéaires.** Divertor 9 : +1,19 % contre +1,25 % prédits ;
   densité 0,9 : +2,78 % contre +2,38 % (×1,17) ; τα/τE 4 : −0,75 % contre −0,83 %. Aucune contrainte
   active ne change (`prix.txt`, « Relais » : « aucun »). La densité reste la plus chère des trois,
   comme en 089.
4. **Deux solutions pour le divertor à 9 MW T/m.** La chaîne depuis `ref` donne R0 8,447449 m,
   Pinj 75,1 MW ; le départ à froid donne un R0 **plus petit** (8,386281 m) avec Pinj 200 MW (borne
   haute), B0 5,309 T, Pfus 2162 MW et un coût +14,35 % (`prix.txt`, ligne « Divertor 9 »). Le
   minimum de R0 n'est donc pas unique : la chaîne s'est arrêtée sur un minimum local. C'est la même
   dualité de branches (chauffage faible / fort) que dans 089 (`r_tout` Pinj 220 contre `f_tout` 75,1,
   `089_prix_des_verrous/prix.txt`). La campagne 096 ramène cette branche à 10 MW T/m pour voir si
   elle bat `ref`.
5. **Aligner la base sur les choix d'EU-DEMO coûte ≈ 5,5 % de R0 et 6,7 % de coût**
   (`r_prudent`), un peu plus que la somme des trois effets isolés (+5,05 %). Ordre de grandeur :
   autant qu'un écart publié de confinement (−5,46 %, campagne 091). La base
   `large_tokamak_rr10_IN.DAT` est donc optimiste sur l'ingénierie du solénoïde et du divertor par
   rapport à EU-DEMO (valeurs de `sources_limites.md`).
6. **Classement à effort publié (R0, provisoire)** : confinement ±15 % (−5,46 / +7,17 %, 091-092) ;
   solénoïde à la limite de fatigue (375 MPa, > +13,7 %, non convergé) ; solénoïde EU-DEMO 600
   (+3,06 %) ; densité 0,9 (+2,78 %) ; divertor 9 (+1,19 %) ; boîtier TF 660 (+0,80 %, 091) ;
   tension de décharge 20 kV (−0,78 %, 091) ; τα/τE 4 (−0,75 %). q95 min et durée de palier : aucun
   écart publié lu, non classés.

## Échecs
- `r_cs375` (depuis `r_cs450`, pas de 75 MPa) : `ifail` 5 après 12,2 s, resté au point de départ
  (Tresca violée de 20,0 %, `resultats.jsonl`) : pas trop grand, pas une infaisabilité (règle 4).
- `f_cs375` (à froid) : `ifail` 5 au point initial (R0 8,0 m, Pnet 96 MWe), pas de descente.
- Reprise : campagne `096_cs_pas_fins` (25 configurations : chaîne de 095 reproduite ; descente
  500 → 375 par pas de 12,5 MPa ; 450 → 375 par pas de 25 ; chemins directs et à froid à 500 et
  450 ; branche divertor ramenée à 10 MW T/m).

## Surprise ?
Rien ne contredit une publication : les valeurs publiées sont des choix de conception plus
sévères que la base, et leur prix va dans le sens attendu. La convexité du solénoïde est forte
mais c'est une propriété du modèle sous une hypothèse plus dure, pas une limite inattendue ; elle
reste à confirmer par 096 (branche ou pente). Pas de PR.
