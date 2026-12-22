# Analyse — campagne 060 : SPARC avec des profils à piédestal (A-02c, question 2)

> **Note de correction (2026-12-22, A-02c question 2b)** : l'attribution du § 2-3 (« PROCESS est plus froid parce qu'il retire ≈ 9-10 MW de rayonnement de cœur ; le verrou est le bilan de puissance ») n'est pas confirmée. Le modèle de rayonnement publié (2,25 × bremsstrahlung, Creely 2020 § 4) donne 11,5-12,3 MW, tous retirés de P_loss, soit plus que PROCESS ; et PROCESS a la même énergie stockée que le point publié (22,755 MJ contre 22,0-22,6 MJ). Voir `calculs/a02c_sparc_portee/README.md`, section Question 2b, et `rayonnement_coeur.txt`. Les chiffres ci-dessous restent justes.


Date : 2026-12-22. Chaîne : PROCESS v3.4.2, mode évaluation, base `references/sparc_IN.DAT`, rr 1,0. Conclusions
**provisoires** (règle 3 : aucune machine n'est reproduite sans réserve). Chiffres : `resultats.csv`, relus par
`verif_060.py` (sortie `verif_060.txt`). Publié (Creely 2020, [doi:10.1017/S0022377820001257](https://doi.org/10.1017/S0022377820001257),
voir `fiches/sparc_0D.md`) : Pfus 140 MW, Q 11, τE 0,77 s, ⟨T⟩ 7,3 keV.

## Question
Le calcul à la main (`calculs/a02c_sparc_portee/profils_piedestal.txt`) trouvait, à ⟨T⟩ 7,3 keV **imposé**, des formes à
piédestal qui donnent à la fois H98 ≈ 1 et Pfus ≈ 140 MW. PROCESS, qui calcule ⟨T⟩ par son bilan de puissance,
retrouve-t-il 140 MW et Q 11 avec six de ces formes (`calculs/a02c_sparc_portee/choix_060.txt`) au calage d'Ip ?

## 1. Contrôles
- 27/27 configurations faisables.
- `ctrl_an33_q3_44` = `057/an33_q3_44` au bit près (Pfus 112,9924 MW).
- **Effet du contournement de CD** (`f_c_plasma_non_inductive`, fni, relevé de 0,2 à 0,25 / 0,30 car le bootstrap des
  formes à piédestal dépasse 0,2, `test_local.md`) : sur le contrôle parabolique, Pinj 12,45 → 14,58 → 16,75 MW et
  Pfus 112,99 → 123,65 → 133,25 MW (+9,4 % et +17,9 %), Q 8,083 → 7,763 → 7,425. Ce chauffage ajouté n'existe pas
  dans SPARC : **les valeurs brutes à fni 0,25 / 0,30 surestiment Pfus.**
- Correction retenue : extrapolation linéaire X(0,2) ≈ 2 X(0,25) − X(0,30). Sur le contrôle : Pfus 114,06 contre
  112,99 calculé (+0,94 %), Q +0,23 %, ⟨Te⟩ +0,49 %, τE −1,97 %. Second contrôle : `r90_t37_q3_44` calculé à fni 0,2 en
  test local (86,67 MW, `test_local.md`) contre 88,79 MW extrapolé (+2,4 %). L'extrapolation est donc bonne à ≈ 2 %.

## 2. Résultat : aucune forme ne retrouve SPARC au calage d'Ip
Extrapolé à fni 0,2 (`verif_060.txt`, partie 3) :

| Forme | q95 3,44 (Ip 8,705 MA) : Pfus / Q | q95 3,3 (Ip 9,075 MA) : Pfus / Q |
|---|---|---|
| `r90_t18` | 93,45 MW (−33,2 %) / 7,308 (−33,6 %) | 114,50 (−18,2 %) / 8,946 (−18,7 %) |
| `r90_t22` | 86,94 (−37,9 %) / 6,793 (−38,2 %) | 108,32 (−22,6 %) / 8,476 (−22,9 %) |
| `r90_t37` | 88,79 (−36,6 %) / 6,663 (−39,4 %) | 113,58 (−18,9 %) / 8,521 (−22,5 %) |
| `r94_t15` | 94,45 (−32,5 %) / 7,063 (−35,8 %) | 115,09 (−17,8 %) / 8,569 (−22,1 %) |
| `r94_t22` | 94,32 (−32,6 %) / 7,395 (−32,8 %) | 115,84 (−17,3 %) / 9,077 (−17,5 %) |
| `r94_t37` | 100,88 (−27,9 %) / 7,125 (−35,2 %) | 126,16 (−9,9 %) / 8,853 (−19,5 %) |

- Au calage d'Ip, les formes à piédestal donnent **moins** de fusion que le profil parabolique αn 0,33 de 057
  (112,99 MW) : Pfus −28 % à −38 %, Q −33 % à −39 %. Même à Ip +4,3 % (q95 3,3), Q reste hors de ±15 % pour les six
  formes (−17,5 % au mieux).
- À fni égal (0,25, q95 3,44), Pfus des formes / Pfus du contrôle parabolique : 0,795 à 0,913 ; Pfus PROCESS / Pfus
  prévu à la main (≈ 140 MW) : 0,703 à 0,804 (`verif_060.txt`, partie 2).
- **Pourquoi** : PROCESS est plus froid que les 7,3 keV supposés à la main : ⟨Te⟩ extrapolé 6,25-6,67 keV à q95 3,44
  (×0,86 à ×0,91) ; τE 0,897-1,004 s (+16,5 % à +30,4 % sur 0,77 s). Le rayonnement de cœur retiré de la puissance
  perdue vaut 9,06-9,37 MW à fni 0,25 et q95 3,44 (colonne `Prad_coeur_soustrait_MW`), alors que le calcul à la main
  n'acceptait que 0,7-4,6 MW de rayonnement de cœur implicite. Avec moins de puissance perdue, IPB98 allonge τE ; la
  température d'équilibre que PROCESS trouve dépend donc de son modèle de rayonnement et ne correspond pas à ⟨T⟩ 7,3 keV.
- Les formes à piédestal relèvent le bootstrap : fBS 0,173-0,205 à fni 0,25 contre 0,175 pour le contrôle.

## 3. Conclusion (provisoire)
- La réconciliation trouvée à la main (piédestal + quelques MW de rayonnement de cœur) **ne tient pas dans PROCESS** :
  avec les six formes retenues, Pfus et Q au calage d'Ip sont plus loin de SPARC (−28 % à −39 %) qu'avec le profil
  parabolique aux piquages publiés (057 : −19,3 % / −26,5 %). Échec noté au CIMETIÈRE.
- Le verrou se déplace du profil vers le **bilan de puissance** : à profils proches de ceux publiés, l'écart vient de la
  puissance rayonnée au cœur que PROCESS retire (≈ 9-10 MW) et donc de ⟨T⟩. La comparaison nécessaire, à faire à la
  main, est le rayonnement de cœur de PROCESS face au bilan publié (Palpha 28,02 + P_RF 11,1 + P_ohm 1,7 = 40,82 MW,
  W/τE 27,44 MW reconstitué, `fiches/sparc_0D.md`), ce qui laisse 13,4 MW pour tout le rayonnement.
- Cela confirme la direction de la PR #3 (Q hors ±15 % au calage d'Ip avec les piquages publiés) sans constituer un
  désaccord nouveau : aucune nouvelle PR.
- Limites : PROCESS n'a qu'un profil de densité (forme ionique ici) ; seulement 6 formes ; correction de fni par
  extrapolation linéaire (≈ 2 %).
