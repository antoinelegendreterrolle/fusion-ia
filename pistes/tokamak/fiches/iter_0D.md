# ITER en 0D avec PROCESS v3.4.2 (mode évaluation) — unités A-03 et A-03b

> Statut : **comparaison validée dans la tolérance du DESK (±15 %)** pour Pfus et Q, avec
> `f_p_plasma_core_rad_reduction` = 1,0 (justification section 3). Robustesse vérifiée (A-03c,
> `campagnes/028_iter_rr10_robustesse/analyse.md`) : sur toute la bande de lecture des profils et
> de calage d'Ip (q95 2,95-3,05), Pfus 381,55-450,95 MW et Q 9,139-10,730, dans ±15 % ; hfact
> ±5 % en sort (324,99 / 509,52 MW).
> Sources : cible et entrées = scénario inductif 2, ITER Technical Basis (IAEA 2002), reproduit
> dans le tableau 1 et la figure 3a d'arXiv [2408.14404](https://arxiv.org/pdf/2408.14404) ;
> base `references/iter_pub_IN.DAT` ; résultats `campagnes/026_iter_entrees_publiees/` et
> `campagnes/027_iter_profils_piedestal/` (`resultats.csv`, `analyse.md`).

## Valeurs publiées (tableau 1)
R0 6,2 m ; a 2,0 m ; V 831 m³ ; κ95 1,70 ; δ95 0,33 ; Ip 15 MA ; q95 3,0 ; ⟨ne⟩ 10,1·10¹⁹ m⁻³ ;
⟨Te⟩ 8,8 keV ; ⟨Ti⟩ 8,0 keV ; **Pfus 400 MW ; Paux 40 MW ; Q 10** ; τE 3,7 s ; W 321 MJ (non tabulé : 1,5(⟨ne⟩⟨Te⟩+⟨ni⟩⟨Ti⟩)V = 320,8 MJ, 327,1 MJ avec la pondération des profils ; `calculs/a05g3_iter_tau_e/`) ;
fHe 3,2 % ; fBe 2,0 % ; fAr 0,12 % ; Zeff 1,66 ; Prad 47 MW.
Note : l'objectif « 500 MW, Q 10 » souvent cité (Loarte 2025) n'est pas ce scénario documenté ;
la campagne 012 comparait à tort à 500 MW (voir CIMETIÈRE).

## Comparaison
| Étape | Campagne / config | Pfus (MW) | écart vs 400 | Q | écart vs 10 |
|---|---|---|---|---|---|
| v1, entrées partielles, Ip publié | 012 | 649,8 | +30,0 % | 12,48 | +24,8 % |
| entrées publiées, profils paraboliques | 026 `pub` | 598,07 | +49,5 % | 14,605 | +46,0 % |
| profils à piédestal ajustés, rr 0,6 | 027 `ped` | 464,08 | +16,0 % | 11,397 | +14,0 % |
| **idem, rr 1,0** | **027 `ped_rr10`** | **415,69** | **+3,9 %** | **9,927** | **−0,7 %** |

Autres grandeurs de `ped_rr10` : Ip 14,98 MA, V 843 m³ (+1,5 %), Zeff 1,666, ⟨Te⟩ 8,70 keV
(publié 8,8), τE 3,437 s (3,7), Prad 42,77 MW (47), W 328 MJ (321 ; MFILE, voir
`027/verif_bilan_puissance.py`).

## Ce qui a compté
1. **Forme des profils** (026 → 027) : les paraboles de même rapport centre/moyenne surestiment
   la fusion de ~16 % à moyennes égales (calcul à la main, `026/verif_fusion_profils.py`) et
   font trop rayonner le bord (79 MW) ; les profils à piédestal de PROCESS ajustés à la figure
   (écart 0,12 keV, `026/ajuste_piedestal.py`) corrigent les deux.
2. **Rayonnement retiré de la puissance de perte** (rr) : la publication retire 34,3 MW, 73 % de
   Prad (Palpha 80,0 + Paux 40 + Pohm ~1 − W/τE 86,8) ; PROCESS retire 71 % avec rr 1,0 et 52 %
   avec rr 0,6. La valeur 0,6 vient de l'exemple PROCESS `large_tokamak_IN.DAT`.
3. **Sensibilités** (027, autour de `ped`) : hfact ±5 % → Pfus −19 % / +20 % ; Ti = Te → +20 % ;
   q95 ±0,05 → ±7 % ; lecture des profils → −6 % / +5 %.

## Limites
- Ce n'est pas une prédiction indépendante : les profils sont lus sur une simulation publiée
  (pas prédits par PROCESS), et le confinement est imposé par la loi IPB98(y,2) à H = 1 comme
  dans la publication. La reproduction valide la chaîne (géométrie, fusion, rayonnement, bilan),
  pas un modèle de transport.
- Pohm n'est pas dans le tableau publié : valeur PROCESS (0,97 MW) utilisée dans le bilan.
- Les bases du grand tokamak et de SPARC utilisent rr 0,6 : l'effet sur leurs conclusions est à
  mesurer (A-05f).
