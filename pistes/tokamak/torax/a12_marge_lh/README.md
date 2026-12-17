# A-12 — Marge L–H de SPARC

**Statut : provisoire** (couche 1,5D validée seulement sur le cas à transport constant de A-10 ;
TORAX ne modélise pas la transition L–H : le piédestal est imposé, la densité est prescrite).

## Question
De Lucca et al., *Theory for the power threshold of the L-H transition in tokamaks*,
[arXiv 2605.00624](https://arxiv.org/abs/2605.00624) (v3, source TeX l. 189), prédisent pour SPARC
(Ip 8,7 MA, B 12,2 T) une densité minimale n_min = (2,6 ± 0,4)e20 m⁻³ et une puissance minimale
P_min = (26 ± 7) MW, « peu de marge » sur les 25 MW de chauffage prévus (inquiétude déjà soulevée
par Hughes et al., Nucl. Fusion 65 (2025) 052001, doi:10.1088/1741-4326/adc3a9, non lu ici).
Dans la passerelle TORAX (cas SPARC de A-11c, entrées de Rodriguez-Fernandez 2020, dents de
scie), quelle puissance traverse la séparatrice, et où se place-t-elle par rapport à ce seuil ?

## Méthode
1. `seuils_epfl.py` : éq. (10) et (11) de l'article recodées (K_n 1,21, K_P 0,0213, Λ 15, Zeff 1,5,
   M 2,5 ; R, a non donnés par l'article : ITER 6,2 / 2,0 m (`fiches/iter_0D.md`), SPARC 1,85 / 0,570 m
   (point PROCESS `q3_44` de la campagne 036 : R0 1,85 m, A 3,2456)). Vérification :
   ITER n_min 5,82e19 (+0,37 %), P_min 42,95 MW (−0,12 %) ; SPARC n_min 2,580e20 (−0,75 %),
   **P_min 25,68 MW (−1,22 %)** (`seuils_epfl.json`).
2. `cas_marge.py` : cas A-11c (`cas_rf2020.construire`) avec P_ICRF changé seulement.
   P_loss = P_ICRF + P_ohm + P_alpha ; P_sep = P_loss − P_rad (impuretés + bremsstrahlung +
   cyclotron, tout le volume). Seuil EPFL à la densité du bord : branche haute densité de l'éq. (8),
   P_LH(n) = P_min (n/n_min)^(21/20), évaluée à n_e(ρ 0,95) = 2,807e20 m⁻³ → 28,05 MW. Seuil
   ITPA de Martin 2008 (éq. 1 de l'article, n ligne 3,443e20, S 61,37 m² = g0 de TORAX à la
   séparatrice) : 42,48 MW (D) ; ×2/2,5 pour le DT (scaling en 1/M de Delabie 2026 cité par
   l'article) : 33,99 MW.
3. Cinq calculs locaux de 8 s simulées (19-25 s chacun) : contrôle `scie` à 11 MW (Pfus
   131,8252562589393 MW, identique à A-11c au bit près), 25 MW (pleine capacité) ; piédestal
   dégradé (T_ped × 2/3 et × 1/2, états proches d'une H-mode naissante) à 25 MW, et × 1/2 à 11 MW.

## Résultats (`tableau.md`)
| Cas | P_ICRF | Q | P_sep (MW) | P_sep / P_LH EPFL (28,05) | P_sep / P_min (25,68) | P_loss / Martin DT |
|---|---|---|---|---|---|---|
| nominal (Q ≈ 9 publié) | 11 | 11,11 | 24,00 | **0,856** | 0,935 | 1,125 |
| pleine capacité | 25 | 5,28 | 38,67 | **1,378** | 1,506 | 1,563 |
| T_ped × 2/3 | 25 | 2,30 | 25,91 | 0,924 | 1,009 | 1,144 |
| T_ped × 1/2 | 25 | 1,16 | 20,50 | 0,731 | 0,798 | 0,996 |
| T_ped × 1/2 | 11 | 1,87 | 5,49 | 0,196 | 0,214 | 0,555 |

- **Au point nominal (11 MW), P_sep = 24,0 MW est sous le seuil EPFL** (0,856 à la densité de
  bord du scénario, 0,935 même à la densité optimale), mais dans la barre d'erreur publiée
  (19-33 MW). Avec la définition de Martin (P_loss, rayonnement non soustrait), la marge est
  positive (1,125 en DT) : **la conclusion dépend de la définition de la puissance comparée**.
- Avec le P_sep publié par Creely 2020 pour le même scénario (28,96 MW = 191 × R0/B0, tableau 2,
  reconstitué dans `fiches/sparc_0D.md`), le rapport vaut 1,03 (seuil à la densité de bord) et
  1,13 (P_min) : notre P_sep est plus bas de 17 % (P_alpha 26,37 contre 28,02 MW, P_rad 14,22
  contre 13,4 MW retirés). Marge du nominal : entre −14 % et +13 % selon le bilan et la densité.
- Le rayonnement est presque constant (12,97-14,44 MW) : il consomme 37 % de P_loss au point
  nominal (14,22 / 38,23) et 39 % avec T_ped × 1/2 à 25 MW (13,35 / 33,85).
- À 25 MW, une H-mode installée a de la marge (1,38), mais Q tombe à 5,28 : Pfus ne gagne que
  3,5 % (136,4 contre 131,8 MW) car le transport raide et le piédestal fixe absorbent le chauffage
  (H98 1,087 → 1,001).
- Un piédestal encore faible (T_ped × 1/2) à 25 MW donne P_sep = 20,5 MW < P_min : avec la
  théorie EPFL, les 25 MW ne suffisent pas à cet état ; il faut que le piédestal monte au-delà
  de ~2/3 de sa valeur EPED (P_sep / P_min = 1,009 à 2/3) avant que l'alpha prenne le relais.

## Limites
- Pas de transition L–H dans TORAX : les cas à piédestal dégradé ne sont pas des L-modes ;
  un vrai calcul d'accès (L-mode, densité plus basse proche de n_min) reste à faire (A-12b).
- Densité prescrite au nominal (n_e(ρ 0,95) 2,81e20, 9 % au-dessus de n_min) ; l'article prédit
  la densité **au bord**, la séparatrice est plus basse que ρ 0,95 (si n_sep ≤ n_min, le seuil
  vaut P_min = 25,68 MW, colonne P_sep / P_min).
- Rayonnement : tout le volume confiné compté ; les fractions d'impuretés (O 0,00616, W 1,5e-5)
  sont celles de A-11c ; le cyclotron (3,04 MW au nominal) dépend du modèle de TORAX.
- Géométrie d'ITER hybride remise à l'échelle (q95 4,08 contre ≈ 3,4 publié, A-11d).
- R et a de SPARC et ITER non donnés dans l'article : P_min ∝ a^½ R, une erreur de 5 % sur R
  change P_min de 5 %.
