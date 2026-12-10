# Analyse — campagne 026 (ITER, entrées du plasma publiées) · A-03 reprise 2 · **provisoire**

Analysée le 2026-12-10. Cible : scénario inductif 2 d'ITER (ITER Technical Basis, IAEA 2002,
reproduit dans arXiv 2408.14404, tableau 1) : **Pfus 400 MW, Q 10 avec 40 MW**, ⟨Te⟩ 8,8 keV,
τE 3,7 s, Prad 47 MW. Tolérance de A-03 : ±15 % sur Pfus et Q. Toutes les valeurs PROCESS
ci-dessous viennent de `resultats.csv` (Q = Pfus / (Pinj + Pohm)).

## 1. Résultat principal : hors tolérance avec des profils paraboliques
25/26 configurations calculées (`alphan_0_00` : code_1 en 6,2 s, cause non diagnostiquée ;
pas d'information).

| Config | Pfus (MW) | écart | Q | écart | ⟨Te⟩ (keV) | τE (s) | Prad (MW) |
|---|---|---|---|---|---|---|---|
| `pub` (base v2) | 598,07 | +49,5 % | 14,605 | +46,0 % | 9,670 | 2,716 | 79,04 |
| publié (IAEA 2002) | 400 | | 10 | | 8,8 | 3,7 | 47 |

`pub` redonne exactement le test local du 2026-12-09 (Pfus 598,065, Ip 14,9816 MA, Zeff 1,667,
V 843,1 m³). Chauffage injecté 40,12 MW (cible 40) : le calage du chauffage est bon.

## 2. Attribution terme par terme (retour d'une entrée à sa valeur v1 de 012)
Écart à `pub` (598,07 MW) :

| Config | Entrée changée | Pfus (MW) | vs `pub` | Prad (MW) |
|---|---|---|---|---|
| `alphat_v1` | alphat 1,57 → 1,0 | 464,13 | −22,4 % | 48,14 |
| `prof_v1` | alphat 1,0 et alphan 0,1 | 500,72 | −16,3 % | 46,50 |
| `alphan_v1` | alphan 0,03 → 0,1 | 647,51 | +8,3 % | 68,21 |
| `he_v1` | He 3,2 % → 6 % | 491,10 | −17,9 % | 78,91 |
| `geom_v1` | κ 1,85, δ 0,49 (i_plasma_geometry 0) | 512,70 | −14,3 % | 75,59 |
| `imp_v1` | Be, Ar → O 0,55 % + W | 706,76 | +18,2 % | 77,27 |
| `tie_v1` | Ti/Te 0,909 → 1,0 | 696,59 | +16,5 % | 78,94 |
| `w_v1` | W 1,5e-5 ajouté | 579,47 | −3,1 % | 100,93 |
| `ne_v1` | ⟨ne⟩ 1,01e20 → 1,0e20 | 588,78 | −1,6 % | 77,66 |
| `ctrl_v1` | toutes les entrées v1 | 545,43 | −8,8 % | 46,97 |

`ctrl_v1` = 012/q95_3_0 (Pfus 545,43 MW, Ip 14,3058 MA) : la chaîne est reproductible.
Les entrées v2 sont plus justes une par une (Zeff 1,667 contre 1,469 en v1 ; publié 1,66),
mais leurs effets se compensaient en v1. **Le profil de température est le terme dominant**
(−22,4 % pour alphat 1,0) ; c'est aussi le seul qui fasse bouger Prad de 79 à 48 MW.

## 3. Incertitudes et leviers sans source
- Lecture du profil : alphat 1,30 → 1,85 donne Pfus 543,19 → 640,49 MW (−9,2 % à +7,1 %) :
  l'incertitude de lecture ne suffit pas à expliquer +49,5 %.
- Rayonnement soustrait de la puissance de perte (`f_p_plasma_core_rad_reduction`, non
  publié ; la base a 0,6) : 0,4 → 614,30 MW, 0,8 → 580,98 MW.
- Calage d'Ip : q95 2,95 (Ip 15,24 MA) → 627,04 MW ; q95 3,05 (14,74 MA) → 569,99 MW.
- Chauffage 50 MW (`chauf50`, Pinj 48,05 MW) : 628,32 MW, Q 12,86.
- hfact (mesure de la décote nécessaire, pas une hypothèse) : 0,95 → 518,52 MW, Q 12,11 ;
  0,90 → 441,18 MW (+10,3 %), Q 9,882 (−1,2 %) ; 0,85 → 367,82 MW, Q 7,917. Interpolation
  linéaire : Q = 10 vers hfact ≈ 0,903, Pfus = 400 MW vers hfact ≈ 0,872. Il faudrait donc
  ~10 % de confinement en moins que la loi IPB98(y,2) avec H = 1 publiée : **non retenu**
  tant que le profil n'est pas représenté correctement (section 4).

## 4. Explication : la forme parabolique du profil
Script `verif_fusion_profils.py` (réactivité de Bosch & Hale 1992, géométrie cylindrique en
ρ = r/a, dilution complète, D:T 50:50) :
- profils lus sur la figure : ⟨Te⟩ 9,053 keV, ⟨ne⟩ 10,061e19, **Pfus 447,0 MW** ;
- paraboliques de la base (alphat 1,57, alphan 0,03) aux mêmes moyennes : **519,6 MW (+16 %)** ;
  aux moyennes du tableau (8,8 keV ; 10,1e19) : 496,9 MW.
- PROCESS à ⟨Te⟩ = 8,8 keV (interpolation linéaire entre `hf_0_90`, 8,203 keV / 441,18 MW, et
  `hf_0_95`, 8,929 keV / 518,52 MW) : ≈ 505 MW, soit 2 % du calcul à la main (496,9) : PROCESS
  calcule bien la fusion pour le profil qu'on lui donne ; c'est **le profil parabolique qui
  surestime la fusion de ~16 % à moyennes égales** (le choix « même rapport centre/moyenne »
  de `profils_iter.py` concentre trop la température au milieu du rayon) et qui place un bord
  froid et dense qui rayonne trop (Prad 79 MW).
- Puis le bilan d'énergie amplifie : plus de puissance alpha → plus chaud à H = 1. Contrôle
  IPB98(y,2) (même script) : τE 3,7 s ⇔ puissance de perte 83,7 MW ; l'énergie thermique du
  tableau (321 MJ) / 3,7 s = 86,7 MW, cohérent. τE 2,716 s de `pub` ⇔ 131,0 MW. τE publié et
  τE PROCESS suivent donc la même loi ; l'écart de τE est une conséquence de la puissance plus
  élevée, pas une différence de définition.

## 5. Vérification par un test local (3 configurations) et suite
Profils à piédestal de PROCESS (`i_plasma_pedestal` 1) ajustés à la figure par
`ajuste_piedestal.py` (Te : ρ_ped 0,96, T_ped 3,2 keV, T_sep 1,0 keV, alphat 1,5, tbeta 1,5,
écart quadratique 0,12 keV ; ne : ρ_ped 0,97, n_ped 9,3e19, n_sep 6,5e19, alphan 0,26 ;
Pfus recalculée 445,2 MW contre 447,0 MW avec les profils lus). Test local (non versionné,
à confirmer par la campagne 027) : Pfus 464,1 MW (+16,0 %), Q 11,40, ⟨Te⟩ 9,13 keV, τE 3,09 s,
Prad 43,6 MW ; avec `f_p_plasma_core_rad_reduction` 1,0 (défaut PROCESS) : Pfus 415,7 MW
(+3,9 %), Q 9,93 (−0,7 %), ⟨Te⟩ 8,70 keV, τE 3,44 s, Prad 42,8 MW.

## Conclusion (provisoire)
L'écart de +49,5 % n'est pas un désaccord entre PROCESS et la publication : il vient de notre
représentation parabolique des profils (−22,4 % rien qu'en changeant alphat ; +16 % de fusion
à moyennes égales d'après le calcul à la main), amplifiée par le bilan d'énergie. Pas de PR
(règle 9). A-03 reste ouverte en attente de la campagne 027 (profils à piédestal ajustés).
