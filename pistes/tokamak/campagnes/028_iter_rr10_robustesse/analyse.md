# Analyse — 028 ITER, robustesse de la reproduction avec rr = 1,0 (A-03c)
> Note A-05g3 (2026-12-23) : « W 321 MJ » ne figure pas au tableau 1 d'arXiv 2408.14404 ; il est reconstitué par 1,5(⟨ne⟩⟨Te⟩ + ⟨ni⟩⟨Ti⟩)V = 320,8 MJ (327,1 MJ avec la pondération des profils de 027). La justification de rr 1,0 tient (rayonnement retiré implicite 67-71 % de Prad). Voir `../../calculs/a05g3_iter_tau_e/README.md`.


Cible : scénario inductif 2 d'ITER (ITER Technical Basis, IAEA 2002, tableau 1 d'arXiv
[2408.14404](https://arxiv.org/pdf/2408.14404)) : **Pfus 400 MW, Q 10**, W 321 MJ, τE 3,7 s
(W/τE = 86,8 MW), Prad 47 MW. Tolérance du DESK : ±15 % sur Pfus et sur Q.
Toutes les configurations ont `f_p_plasma_core_rad_reduction` (rr) = 1,0 sauf `rr09`.
Les valeurs viennent de `resultats.csv` ; les écarts relatifs sont calculés à partir de ces valeurs.

## 1. Résultat
16/16 configurations calculées (`statut` ok). Le point central `rr10` redonne exactement
`ped_rr10` de 027 : Pfus 415,69 MW, Q 9,927.

| Config | variation | Pfus (MW) | vs 400 | Q | vs 10 | Écart à la figure* |
|---|---|---|---|---|---|---|
| `rr10` | point central | 415,69 | +3,9 % | 9,927 | −0,7 % | Te 0,122 keV |
| `rr10_at13` | alphat 1,3 | 384,16 | −4,0 % | 9,160 | −8,4 % | Te 0,926 keV |
| `rr10_at17` | alphat 1,7 | 442,03 | +10,5 % | 10,556 | +5,6 % | Te 0,908 keV |
| `rr10_tp29` | T_ped 2,9 keV | 436,70 | +9,2 % | 10,490 | +4,9 % | Te 0,366 keV |
| `rr10_tp35` | T_ped 3,5 keV | 394,35 | −1,4 % | 9,361 | −6,4 % | Te 0,390 keV |
| `rr10_tb20` | tbeta 2,0 | 388,52 | −2,9 % | 9,206 | −7,9 % | Te 1,521 keV |
| `rr10_rpt094` | ρ_ped(T) 0,94 | 441,07 | +10,3 % | 10,606 | +6,1 % | Te 0,530 keV |
| `rr10_np90` | n_ped 9,0e19 | 421,45 | +5,4 % | 10,087 | +0,9 % | ne 0,111e19 (central 0,022e19) |
| `rr10_an10` | alphan 0,10 | 412,23 | +3,1 % | 9,626 | −3,7 % | ne 0,116e19 |
| `rr10_q2_95` | q95 2,95 (Ip 15,236 MA) | 450,95 | +12,7 % | 10,730 | +7,3 % | — |
| `rr10_q3_05` | q95 3,05 (Ip 14,736 MA) | 381,55 | −4,6 % | 9,139 | −8,6 % | — |

\* Écart quadratique moyen entre le profil PROCESS de la variante et le profil relevé sur la
figure 3a, à moyenne volumique égale : script `ecart_figure.py` (réutilise
`026_iter_entrees_publiees/ajuste_piedestal.py`).

**Bande de lecture et de calage d'Ip : Pfus de 381,55 à 450,95 MW (−4,6 % à +12,7 %),
Q de 9,139 à 10,730 (−8,6 % à +7,3 %). Tout reste dans ±15 % : critère de A-03c satisfait.**
Le point le plus proche de la limite est le calage q95 = 2,95 (Pfus +12,7 %). L'hypothèse de
027 (effets relatifs de `ped` transposables à rr 1,0) donnait 390-437 MW : la vraie bande est
un peu plus large vers le haut (jusqu'à 442,03 MW pour la lecture, 450,95 avec q95).

## 2. Variations simultanées
Le critère du DESK porte sur des variations une à une. Combiner tous les extrêmes dans le même
sens sortirait de la tolérance (somme en quadrature des écarts relatifs à `rr10` : environ
±13 % pour la lecture seule, ±15 % avec q95, calcul à la main à partir du tableau). Mais ces
combinaisons ne décrivent plus la figure : chaque variante une à une est déjà 3 à 12 fois plus
loin de la figure que le profil ajusté (Te : 0,37 à 1,52 keV contre 0,122 ; ne : 0,111-0,116e19
contre 0,022e19). Les extrêmes de 028 encadrent donc largement l'incertitude de lecture ; un
cumul de plusieurs d'entre eux serait une lecture incompatible avec la figure publiée.

## 3. Hors bande de lecture (hypothèses du modèle, pas de la lecture)
- **hfact ±5 %** : `rr10_hf095` 324,99 MW (−18,8 %), Q 7,369 (−26,3 %) ; `rr10_hf105`
  509,52 MW (+27,4 %), Q 12,850 (+28,5 %). Sortie de tolérance pour ±5 % de confinement, plus
  forte qu'à rr 0,6 en 027 (374,42 / 555,54 MW autour de 464,08, soit −19,3 % / +19,7 %) :
  à rr 1,0 la réponse est asymétrique (−21,8 % / +22,6 % vs `rr10`). H = 1 est l'hypothèse
  publiée ; la reproduction n'est donc valable qu'à confinement IPB98 nominal, et Pfus
  dépend du confinement à peu près comme H⁴-H⁵ dans cette plage (ordre de grandeur, calcul à la main).
- **Ti = Te** (`rr10_tie10`) : 510,97 MW (+27,7 %), Q 12,550. Le rapport publié 0,909 est utilisé ;
  ce n'est pas une incertitude de lecture.
- **rr 0,9** (`rr09`) : 428,57 MW (+7,1 %), Q 10,311 (+3,1 %). Le choix de rr à ±0,1 près coûte ~3 %.
- **Rayon de cœur 0,6** (`rr10_rc06`) : 456,47 MW (+14,1 %), Q 11,160 : à la limite. Le rayonnement
  de cœur soustrait passe de 26,11 à 19,58 MW et celui de bord de 16,66 à 23,92 MW.

## 4. Bilan de puissance et énergie, comparés aux valeurs publiées (`rr10`)
| Grandeur | PROCESS | Publié | Écart |
|---|---|---|---|
| W | 328,17 MJ (`W_J` 328169228) | 321 MJ | +2,2 % |
| Ploss | 95,48 MW | 86,8 MW (W/τE) | +10,0 % |
| τE | 3,437 s | 3,7 s | −7,1 % |
| Palpha | 83,60 MW | 80,0 MW (400 × 3,52/17,59) | +4,5 % |
| Prad total | 42,77 MW | 47 MW | −9,0 % |

Prad soustrait du cœur : 26,11 MW, plus 5 % des alphas non déposés (0,05 × 83,60 = 4,18 MW),
soit 30,3 MW retirés, cohérent avec le chiffre de 027 (71 % de Prad). L'excès de Ploss (+10 %)
vient surtout de Palpha (+4,5 %, donc de Pfus +3,9 %) et d'un rayonnement de bord sous-estimé
(Prad total −9 %) : W et τE restent à moins de 8 %.

## Conclusion (règle 7 : chaque valeur citée de `resultats.csv`, ou de `ecart_figure.py`)
Avec rr = 1,0, la reproduction d'ITER tient ±15 % sur toute la bande de lecture des profils et
de calage d'Ip : Pfus 381,55 à 450,95 MW, Q 9,139 à 10,730. **A-03c validée.** La reproduction
reste conditionnée au confinement nominal (hfact ±5 % fait sortir de la tolérance) et à
Ti/Te = 0,909. Rien de surprenant ni de contradictoire avec la publication : pas de PR.
Le « provisoire » du grand tokamak n'est pas levé pour autant (base à rr 0,6 : A-05f ; ARC : A-04).
