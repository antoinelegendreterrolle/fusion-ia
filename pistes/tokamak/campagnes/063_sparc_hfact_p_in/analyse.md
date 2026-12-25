# Analyse — 063_sparc_hfact_p_in (A-02g, question 2)

Chiffres : `resultats.csv` (063) et, pour rr 1,0, `../061_sparc_hfact_convention/resultats.csv` ;
interpolations et conversions : `verif_063.py` (sortie `verif_063.txt`, `python -I verif_063.py`).

## Question
La loi IPB98(y,2) a été ajustée sur une base où le rayonnement du cœur **n'est pas retiré** de la
puissance de perte (ITER Physics Basis 1999 ch. 2, cité par arXiv:2311.05016 p. 6 ; Sips et al. 2018,
Nucl. Fusion 58 126010, p. 2 : citations sous A-02g dans `DESK.md`). Avec `f_p_plasma_core_rad_reduction`
(rr) 0 au lieu de 1,0, quel hfact redonne le point publié de SPARC (Creely 2020 : Pfus 140 MW, Q 11)
aux piquages αn 0,33 et 0,43, q95 3,44 ? Le modèle à la main de A-02d prédisait un rapport
hfact(rr 0)/hfact(rr 1) ≈ 0,985/1,100 = 0,895.

## Résultats
- **Contrôles** : `ctrl_rr1_an33_h1050` et `ctrl_rr1_an43_h1050` sont identiques à `061/an33_h1050` et
  `061/an43_h1050` sur toutes les colonnes sauf le nom et la durée (Pfus 133,298 et 143,987 MW).
- **15/18 calculées.** Échecs (`code_1`) : `rr0_an33_h1050`, `rr0_an43_h1025`, `rr0_an43_h1050`, tous
  **au-delà** de la cible (Pfus déjà 153,27 MW à `rr0_an33_h1025` et 156,24 MW à `rr0_an43_h1000`) ; même
  famille d'échecs que 061 à hfact élevé (`an33_h1125`, `an43_h1100`, contournés par fni 0,25). La cible est
  encadrée par des points calculés : aucune continuation nécessaire (règle 4 sans objet), aucune
  infaisabilité déclarée.
- **hfact qui redonne le point publié à rr 0** (interpolation linéaire) :

| αn | Pfus 140 MW | Q 11 | rr 1,0 (061, même méthode) | rapport rr 0 / rr 1 | prédit (A-02d) |
|---|---|---|---|---|---|
| 0,33 | 0,9927 (`rr0_an33_h0975` 132,85 MW → `h1000` 142,94 MW) | 0,9950 | 1,0657 / 1,0678 | 0,9315 / 0,9318 | 0,895 |
| 0,43 | 0,9639 (`rr0_an43_h0950` 133,84 MW → `h0975` 144,88 MW) | 0,9650 | 1,0416 / 1,0426 | 0,9255 / 0,9256 | 0,895 |

  Pfus 140 MW et Q 11 reviennent encore ensemble (à 0,002 près), comme dans 061. Au même Pfus, l'état du plasma
  est le même dans les deux conventions (⟨Te⟩ 7,176 keV à αn 0,33, 6,806 keV à αn 0,43, Q 10,90 / 10,95) :
  seule l'étiquette de confinement change.

## Pourquoi 0,93 et non 0,895
1. **Le rapport est exactement celui que dicte la loi d'échelle.** Dans PROCESS, W/P_loss = τE = hfact ×
   τ98(P_loss), τ98 ∝ P^−0,69 ; à W égal, hfact ∝ P_loss^(1−0,69) = P_loss^0,31. Au croisement Pfus 140 MW,
   P_loss vaut 36,756 MW (rr 0) et 29,232 MW (rr 1) : (36,756/29,232)^−0,31 = 0,9315, égal au rapport des
   hfact interpolés (0,9315) ; à αn 0,43 : 0,9255 et 0,9255 (`verif_063.txt`). PROCESS ne fait donc rien
   d'autre que la loi d'échelle ; l'écart à 0,895 vient de **ce qui est retiré**, pas du modèle.
2. **rr 0 n'est pas « P_in » au sens strict** : PROCESS retire encore le **synchrotron** de P_loss (colonne
   `Prad_coeur_soustrait_MW` : 2,943 MW à rr 0 au croisement, 3,012 MW à `rr0_an33_h1000` ; décomposition
   cœur + synchrotron déjà établie dans `calculs/a02c_sparc_portee/rayonnement_coeur.txt`, 7,571 + 2,337 MW).
   Bilan : Palpha + Pinj + Pohm − P_loss = 4,348 MW à `rr0_an33_h1000`, dont 3,012 MW retirés, le reste
   (1,336 MW, 4,6 % de Palpha 28,746 MW) étant vraisemblablement la part des α non absorbée **[à vérifier]** (même reste à rr 1 : 11,56 − 10,314 = 1,25 MW à `ctrl_rr1_an33_h1050`).
3. **Parts retirées de P_in** au croisement : 7,4 % (rr 0) et 26,4 % (rr 1) à αn 0,33 ; 6,7 % et 27,3 % à
   αn 0,43. Le modèle à la main (Creely 2020) retire **tout** le rayonnement, sans synchrotron : son rapport
   0,895 correspond à 0,895^(−1/0,31) = 1,43, soit ≈ 30 % de P_in retiré.

## H98 dans la convention de la base d'IPB98 (P_in strict)
Même raisonnement : au même état du plasma, H98(P_in) = hfact × (P_in/P_loss)^−0,31 avec
P_in = P_loss + `Prad_coeur_soustrait_MW`. Les deux calculs (depuis rr 0 et depuis rr 1) donnent le même nombre :

| point | hfact PROCESS (rr 1,0) | H98 strict (P_in) | source |
|---|---|---|---|
| SPARC publié, αn 0,33 | 1,0657 | **0,9693** | 063 + 061, croisement Pfus 140 MW |
| SPARC publié, αn 0,43 | 1,0416 | **0,9434** | idem |
| SPARC, entrées publiées à hfact 1 | 1,000 | 0,9042 / 0,9012 | `057/an33_q3_44`, `an43_q3_44` |
| ITER, reproduction (A-03c) | 1,000 | 0,9278 | `028/rr10` (P_loss 95,475, retiré 26,111 MW) |
| ARC, reproduction (A-04) | 1,800 | 1,7122 | `047/q95_5_6` (P_loss 99,791, retiré 17,462 MW) |

Le modèle à la main (A-02d) donnait 0,985 en convention P_in pour SPARC ; corrigé de son biais connu
(≈ −6 % sur Q, `061/analyse.md`), ≈ 0,985 × 0,94^(1/3,4) ≈ 0,967, dans la fourchette 0,943-0,969 de PROCESS.

## Conclusion
- Le point publié de SPARC (140 MW, Q 11) demande dans PROCESS **H98 0,943-0,969 dans la convention de la
  base de données d'IPB98** (rien retiré), et 1,042-1,068 avec la convention calée des reproductions (rr 1,0).
  Dans la convention de la base, SPARC n'a besoin que d'un confinement H-mode moyen (H98 < 1).
- Le passage d'une convention à l'autre est un **facteur exact** (P_in/P_loss)^−0,31, calculable depuis les
  colonnes `Ploss_MW` et `Prad_coeur_soustrait_MW` : il vaut 0,90-0,95 sur les points de référence. Les
  bases à rr 1,0 travaillent donc à un confinement **inférieur** de 5 à 10 % à la moyenne de la base de
  données quand hfact = 1 : elles sont prudentes, pas optimistes.
- La prédiction 0,895 du modèle à la main n'est **pas** retrouvée (0,926-0,932), pour une raison identifiée et
  chiffrée (parts retirées différentes), pas pour un désaccord de modèle. Pas de désaccord avec une
  publication : le sens (H98 plus bas avec P_in) est celui du changement de convention décrit par arXiv:2311.05016
  (p. 6) et du calcul à la main de A-02d. Pas de PR.
- Choix de convention du projet : voir `fiches/sparc_0D.md` (section A-02g) et `DESK.md` (A-02g).
