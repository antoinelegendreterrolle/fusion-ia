# Analyse — 027 ITER, profils à piédestal ajustés (A-03, reprise 4)
> Note A-05g3 (2026-12-23) : « W 321 MJ » ne figure pas au tableau 1 d'arXiv 2408.14404 ; il est reconstitué par 1,5(⟨ne⟩⟨Te⟩ + ⟨ni⟩⟨Ti⟩)V = 320,8 MJ (327,1 MJ avec la pondération des profils de 027). La justification de rr 1,0 tient (rayonnement retiré implicite 67-71 % de Prad). Voir `../../calculs/a05g3_iter_tau_e/README.md`.


Cible : scénario inductif 2 d'ITER (ITER Technical Basis, IAEA 2002, tableau 1 d'arXiv
[2408.14404](https://arxiv.org/pdf/2408.14404)) : **Pfus 400 MW, Q 10**, Paux 40 MW, W 321 MJ,
τE 3,7 s, Prad 47 MW. Tolérance du DESK (A-02, A-03) : ±15 % sur Pfus et sur Q.
Toutes les valeurs ci-dessous viennent de `resultats.csv` sauf mention contraire.

## 1. Résultat principal
21/21 configurations calculées (`statut` ok). En mode évaluation la colonne `faisable` n'a pas
de sens pour la comparaison (Pnet visée, bobines : contraintes violées sans importance ici).

| Config | rr | Pfus (MW) | écart | Q | écart | ⟨Te⟩ (keV) | τE (s) | Prad (MW) |
|---|---|---|---|---|---|---|---|---|
| `pub` (paraboles, 026) | 0,6 | 598,07 | +49,5 % | 14,605 | +46,0 % | 9,670 | 2,716 | 79,04 |
| `ped` | 0,6 | 464,08 | +16,0 % | 11,397 | +14,0 % | 9,127 | 3,089 | 43,63 |
| `ped_rr08` | 0,8 | 440,89 | +10,2 % | 10,683 | +6,8 % | 8,924 | 3,249 | 43,21 |
| **`ped_rr10`** | **1,0** | **415,69** | **+3,9 %** | **9,927** | **−0,7 %** | 8,702 | 3,437 | 42,77 |

(rr = `f_p_plasma_core_rad_reduction`, part du rayonnement de cœur retirée de la puissance de
perte.) Le passage des profils paraboliques aux profils à piédestal ajustés à la figure 3a
divise l'écart par trois (+49,5 % → +16,0 %) et ramène Prad à 43,6 MW (publié 47) : l'explication
de 026 (forme du profil) est confirmée par le calcul complet.

## 2. Le choix de rr = 1,0 est imposé par la publication
Script `verif_bilan_puissance.py` (valeurs PROCESS lues dans les MFILE de `pub`, `ped`,
`ped_rr10` recalculés en local : Pfus identiques à ce fichier à 1e-12 près).
- Bilan publié : Palpha = 400 × 3,52/17,59 = 80,0 MW ; W/τE = 321/3,7 = 86,8 MW ; donc
  80,0 + 40 + ~1 (Pohm) − 86,8 = **34,3 MW retirés, soit 73 % de Prad (47 MW)**.
- PROCESS retire du transport (alphas non déposés, 5 %, + rayonnement de cœur × rr) :
  `ped` (rr 0,6) 22,9 MW = 52 % de Prad ; **`ped_rr10` 30,3 MW = 71 %** ; `pub` 27,6 MW = 35 %.
- Avec rr = 1,0, W PROCESS = 328 MJ (+2,2 % vs 321) et Ploss = 95,5 MW (+10 % vs 86,8).
La valeur 0,6 de la base est héritée de l'exemple PROCESS (`large_tokamak_IN.DAT`), pas d'ITER ;
la publication elle-même retire ~73 % du rayonnement, ce que seul rr ≈ 1,0 reproduit. Le
défaut de PROCESS v3.4.2 est d'ailleurs 1,0 (commentaire `/1;0/` de la base). Choix retenu :
**rr = 1,0**, justifié par le bilan publié et non par l'ajustement de Pfus.

## 3. Incertitudes (autour de `ped`, rr 0,6)
- Lecture des profils : Pfus de 435,27 (`ped_at13`, −6,2 % vs `ped`) à 487,71 MW
  (`ped_rpt094`, +5,1 %) ; `ped_tp29` 482,94, `ped_tp35` 444,98, `ped_tb20` 440,63,
  `ped_at17` 487,56, `ped_np90` 470,83, `ped_an10` 458,79. Q de 10,695 à 12,072. Bande
  d'environ ±6 %. Transposée à `ped_rr10` (hypothèse d'effets relatifs égaux, **à confirmer
  par 028**) : Pfus 390-437 MW, Q 9,3-10,5, dans la tolérance.
- Calage d'Ip : q95 2,95 (Ip 15,24 MA) → 497,86 MW ; q95 3,05 (14,74 MA) → 431,34 MW (±7 %).
- Rayon de cœur 0,6 (`ped_rc06`) : 485,49 MW ; avec rr 1,0 (`ped_rc06_rr10`) : 456,47 MW.
- Ti = Te (`ped_tie10`) : 557,00 MW (+20 % vs `ped`) ; le rapport publié 0,909 est utilisé.
- hfact ±5 % : 374,42 MW / Q 8,733 (0,95) et 555,54 MW / Q 14,401 (1,05) : ±19-20 % de Pfus.
  La sensibilité au confinement reste le premier terme d'incertitude ; H = 1 est l'hypothèse
  publiée.
- Chauffage 50 MW : `ped_chauf50` 504,54 MW, Q 10,431 ; `ped_rr10_chauf50` 463,03 MW, Q 9,383.

## Conclusion (règle 7 : chaque valeur citée de `resultats.csv`)
Avec des entrées toutes sourcées (géométrie, densité, impuretés, Ti/Te, profils lus sur la
figure publiée) et rr = 1,0 justifié par le bilan de puissance publié, PROCESS v3.4.2 donne
**Pfus 415,69 MW (+3,9 %) et Q 9,927 (−0,7 %)** pour 400 MW et Q 10 : **ITER est reproduit en
0D dans la tolérance de ±15 %**. Avec rr 0,6 (valeur de la base), Pfus serait à +16,0 % (hors
tolérance de 1 point) et Q à +14,0 %. Pas de désaccord avec la publication : pas de PR.
Robustesse à l'incertitude de lecture avec rr 1,0 : campagne 028 (A-03c).
Conséquence pour le grand tokamak : sa base utilise rr 0,6 ; d'après ce cas, cela surestime
Pfus d'environ 10 % à profil égal (`ped` vs `ped_rr10` : +11,6 %). À mesurer (A-05f).
