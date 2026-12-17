# A-12c — Lecture de Hughes et al. 2025 : marge L–H de SPARC (provisoire, relue le 2026-12-17)

Source : J.W. Hughes, P. Rodriguez-Fernandez, A.E. Hubbard, D.J. Battaglia, M.A. Miller, A. Cavallaro,
N.T. Howard, T.M. Wilks, A.J. Creely, « High confinement regimes on SPARC: operational conditions for
access and avoidance », Nucl. Fusion 65 (2025) 052001,
[doi:10.1088/1741-4326/adc3a9](https://doi.org/10.1088/1741-4326/adc3a9) (accès ouvert, CC BY 4.0).
Lu le 2026-12-17 avec l'outil de lecture web (texte HTML d'iopscience ; le PDF et `curl` direct renvoient 403).
Les équations de l'article sont des images non lues : la forme de l'éq. 1 est **déduite** (§ 2 ci-dessous).
Lecture par un résumeur automatique : chaque chiffre de ce fichier doit être relu sur l'article (statut A RELIRE).

## 1. Ce que dit l'article (lecture)
- **Puissance comparée** : P_net = P_loss − P_rad, « la puissance nette qui traverse le bord » (§ 2),
  choisie comme l'approche « la plus conservatrice ». C'est la même définition que notre P_sep de A-12,
  **pas** P_loss comme dans la loi de Martin d'origine.
- **Seuil** : loi ITPA (éq. 1 ; *relecture : le « [6] » du texte HTML est un renvoi, pas forcément une référence bibliographique — non tranché*) avec une dépendance inverse en masse effective
  A_eff = 2,0 (D) et 2,5 (DT 50:50) ; correction de branche basse densité C_LDB (éq. 3) non incluse dans
  le tableau 1 ; seuil doublé en dérive défavorable.
- **Densité du minimum** : n_th,min ≈ 1,9e20 m⁻³ à 12,2 T, 8,7 MA, « environ 60 % » de la densité H-mode
  du scénario de référence (PRD, Q ~ 10).
- **Puissance minimale** : le P_L-H minimal à plein champ est « comparable » aux 25 MW d'ICRF maximum ;
  aucun P_L-H en MW n'est écrit dans le texte (seulement sur les figures 1, 2, 5, 8, non lues).
- **Tableau 1** (8 simulations L-mode PORTALS-CGYRO, DT, 12,2 T, 8,7 MA ; P_in = 8,3 ou 18,3 MW ;
  *relecture : la part ohmique de ces lignes n'est pas écrite ; seul P_in max 28,3 MW = 25 MW ICRF + 3,3 MW ohmiques l'est, « 3,3 MW » par ligne est une déduction*) : P_net/P_L-H de 0,13 à 1,31 ; seuls les cas à 18,3 MW et ⟨n⟩ ≤ 1,4e20
  atteignent ≈ 1 (0,99 ; 0,99 ; 1,31 à 1,0e20). À P_aux ≤ 15 MW, l'accès H-mode n'est pas permis par
  le critère P_net > P_L-H (§ 4).
- **Paroi métallique** (§ 5) : la loi « paroi métallique » (ITPA TC-26) réduirait P_L-H de 7 % à 8 T
  et de 16 % à 12,2 T.
- **Conclusion** (§ 6) : fenêtre d'accès H-mode finie à 12 T / 8,7 MA, typiquement à n ≈ 2e20 m⁻³
  ou moins (près de n_th,min), facilitée par la puissance alpha en DT.
- **Absent du texte** : aucun bilan de puissance du PRD (P_alpha, P_rad, P_net), aucune marge
  P_net/P_L-H chiffrée au PRD. La question « expliquer l'écart de bilan TORAX / Creely 2020
  (P_alpha −6 %, P_rad +6 %) » ne peut pas être tranchée avec cet article.

## 2. Vérification : le seuil du tableau 1 est Martin 2008 × 2/A_eff à ⟨n⟩
`convention_hughes.py` → `resultats.json`. Seuil implicite = P_net / (P_net/P_L-H) du tableau 1,
comparé à 0,0488 ⟨n⟩^0,717 B^0,803 S^0,941 × 2/2,5 (B 12,2 T, S 61,37 m² de A-12) :
écarts de −6,9 % à +1,9 %, moyenne −4,3 % sur les 6 lignes à rapport ≥ 0,5 (les rapports publiés
n'ont que 2 chiffres). Surface équivalente moyenne 58,6 m² (contre 61,37 m² pour la géométrie TORAX
d'ITER remise à l'échelle, voir A-11d). Conclusion : l'éq. 1 de Hughes 2025 est, à l'arrondi près,
la loi de Martin 2008 corrigée en 2/A_eff et évaluée à la **densité volumique moyenne** (déduction,
pas lecture de l'équation).

## 3. Les cas A-12 dans la convention de Hughes 2025
**Corrigé à la relecture (§ 5)** : ce tableau évalue le seuil à la densité **de ligne** TORAX (3,443e20), alors que
la légende du tableau 1 de l'article précise une densité **volumique moyenne**. Les valeurs à retenir sont celles du § 5.
P_net = P_sep TORAX de A-12, seuil Martin DT (× 2/2,5) à la densité de ligne TORAX 3,443e20
(`resultats.json`, clé `a12`) :

| Cas A-12 | P_ICRF (MW) | P_net (MW) | P_L-H DT (MW) | P_net / P_L-H | idem, paroi métal (−16 %) |
|---|---|---|---|---|---|
| nominal `m_scie_p11` | 11 | 24,00 | 33,99 | **0,706** | 0,841 |
| `m_scie_p25` | 25 | 38,67 | 33,99 | 1,138 | 1,355 |
| `m_scie_ttop23_p25` | 25 | 25,91 | 33,99 | 0,762 | 0,908 |
| `m_scie_ttop12_p25` | 25 | 20,50 | 33,99 | 0,603 | 0,718 |
| `m_scie_ttop12_p11` | 11 | 5,49 | 33,99 | 0,162 | 0,192 |

À la densité PRD déduite de l'article (1,9e20 / 0,60 = 3,17e20) : P_L-H DT = 32,01 MW, d'où
P_net/P_L-H = 0,750 (P_net TORAX 24,00 MW) et 0,905 (P_sep Creely 2020, 28,96 MW).
À n_th,min (1,9e20) : P_L-H DT = 22,19 MW, cohérent avec « comparable à 25 MW ».

## 4. Conclusion (provisoire)
- Avec la convention de l'équipe SPARC elle-même (P_net = P_loss − P_rad face à Martin DT à ⟨n⟩_vol), le point
  nominal est **sous** le seuil : **0,75** avec le bilan TORAX (⟨n⟩_vol 3,19e20, § 5), 0,90 avec celui de
  Creely 2020, 0,89-1,07 avec la loi paroi métallique (`relecture.json`). Le 1,125 de A-12 (P_loss / Martin)
  n'est donc pas la convention de la publication ; la fourchette de marge de A-12 (−14 % à +13 %) devient
  **−25 % à −10 %** dans cette convention (+7 % au plus avec la loi paroi métallique et le bilan Creely).
  *(Version avant relecture, à la densité de ligne : 0,71 et −29 % à −9 %.)* À 25 MW d'ICRF : 1,20.
- Ce n'est pas un désaccord avec l'article : Hughes 2025 place l'accès à basse densité
  (n ≈ 2e20, ~60 % du PRD) avec l'ICRF et l'alpha, pas au PRD. La H-mode du PRD est donc maintenue
  au-dessus de la densité d'accès ; sa tenue sous le seuil d'entrée repose sur l'hystérésis
  H → L (non modélisée ici) ou sur la loi paroi métallique. Pas de PR.
- Pour A-12b, le bon critère est celui de l'article : P_net > P_L-H ITPA DT à ⟨n⟩, avec n autour de
  1,9-2,2e20, P_in jusqu'à 25 MW ICRF + ohmique ; comparer aussi au tableau 1 (P_net 13-17,5 MW à
  18,3 MW de P_in, PORTALS-CGYRO) : TORAX + QLKNN en L-mode doit retrouver ces P_net.

## 5. Relecture (2026-12-17, exécution différente de celle de 03:30)
Relu sur la page HTML d'iopscience (outil de lecture web ; PDF toujours bloqué, équations 1 et 3 toujours en image).
- **Confirmé** : les 8 lignes du tableau 1 (P_in, ⟨n⟩, P_net, P_rad, P_net/P_L-H) utilisées par
  `convention_hughes.py` sont identiques à l'article ; légende : P_net/P_L-H évalué avec l'éq. 1
  « without the C_LDB correction included » ; densité « volume averaged ». P_net = P_loss − P_rad, approche
  « plus conservatrice » ; A_eff 2,0 (D) / 2,5 (DT 50:50) ; seuil × 2 en dérive défavorable ; n_th,min ≈ 1,9e20
  ≈ 60 % de la densité H-mode du PRD ; ICRF jusqu'à 25 MW ; à P_aux ≤ 15 MW le critère n'est pas atteint ;
  loi paroi métallique −7 % à 8 T et −16 % à 12,2 T (§ 5) ; fenêtre d'accès à n ≈ 2e20 ou moins (§ 6) ;
  aucun bilan de puissance du PRD ni P_L-H en MW dans le texte ; liste des auteurs exacte ; R 1,85 m, a 0,57 m.
- `python -I convention_hughes.py` rend `resultats.json` au bit près.
- **Correction 1 (de fond)** : le § 3 évaluait le seuil à la densité de ligne. Densité volumique du cas TORAX :
  n0 4,241e20 (profil prescrit de la fig. 3b) / ν_ne 1,33 = **3,188e20** (contrôle : moyenne pondérée en ρ
  circulaire 3,104e20 ; moyenne de ligne du profil 3,427e20 contre 3,443e20 dans TORAX). Script
  `relecture_densite_vol.py` → `relecture.json` :

| Cas A-12 | P_net (MW) | P_L-H DT à 3,19e20 (MW) | P_net / P_L-H | paroi métal (−16 %) | idem à 3,10e20 |
|---|---|---|---|---|---|
| nominal `m_scie_p11` | 24,00 | 32,17 | **0,746** | 0,888 | 0,761 |
| `m_scie_p25` | 38,67 | 32,17 | 1,202 | 1,431 | 1,226 |
| `m_scie_ttop23_p25` | 25,91 | 32,17 | 0,805 | 0,959 | 0,821 |
| `m_scie_ttop12_p25` | 20,50 | 32,17 | 0,637 | 0,759 | 0,650 |
| `m_scie_ttop12_p11` | 5,49 | 32,17 | 0,171 | 0,203 | 0,174 |
| P_sep Creely 2020 | 28,96 | 32,17 | 0,900 | 1,072 | — |

  La densité volumique TORAX (3,19e20) coïncide à +0,6 % avec la densité PRD déduite de l'article (3,17e20) :
  les deux évaluations du § 3 se rejoignent ; la conclusion qualitative ne change pas.
- **Correction 2** : la part ohmique de 3,3 MW des lignes du tableau 1 est une déduction (§ 1).
- **Correction 3** : le renvoi « réf. [6] » n'est pas sûr (renvoi d'équation dans le HTML).
- **Non relu** : la forme exacte de l'éq. 1 (image) ; elle reste une **déduction vérifiée numériquement**
  (tableau 1 reproduit à −4,3 % en moyenne), pas une lecture.
