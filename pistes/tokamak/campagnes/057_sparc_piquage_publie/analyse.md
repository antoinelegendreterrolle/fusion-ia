# Analyse — campagne 057 : SPARC avec les piquages de densité publiés (A-02c, question 1)

> Statut : **provisoire**. Question : la reproduction 0D de SPARC (A-02 ; 031 à rr 1,0 : Pfus −7,7 %, Q −10,8 %)
> tient-elle dans ±15 % avec les piquages de densité publiés ? Source publiée : Creely et al., J. Plasma Phys. 86,
> 865860502 (2020), [doi:10.1017/S0022377820001257](https://doi.org/10.1017/S0022377820001257) : Pfus 140 MW, Q 11,
> Ip 8,7 MA, τE 0,77 s, ⟨T⟩ 7,3 keV (volumique) ; ν_ni 1,33 (tableau 2), ν_ne = ν_ni + 0,1 = 1,43 (§ 4, formules en
> image, **[à vérifier]** sur le PDF ; voir `calculs/a02c_sparc_portee/README.md`). Tous les chiffres PROCESS
> viennent de `resultats.csv` (9/9 faisables, mode évaluation, rr = 1,0, base `references/sparc_IN.DAT`).

## Contrôle
`an53_q3_44`, `an53_q3_4` et `an53_q3_3` (αn 0,53 de la base) redonnent `031/q3_44_rr10`, `q3_4_rr10` et
`q3_3_rr10` (Pfus 129,16 / 136,28 / 155,19 MW ; Q 9,815 / 10,369 / 11,834) : la chaîne n'a pas bougé.

## Résultats
PROCESS n'a qu'un indice αn pour les électrons et les ions : αn 0,33 est le piquage ionique publié (il fixe la
fusion), αn 0,43 le piquage électronique publié (il fixe la densité ligne de IPB98).

| Config | Ip (MA) | Pfus (MW) | vs 140 | Q | vs 11 | ⟨Te⟩ vol. (keV) | τE (s) | W (MJ) | Ploss (MW) |
|---|---|---|---|---|---|---|---|---|---|
| `an33_q3_3` | 9.0746 | 133.25 | -4.8 % | 9.478 | -13.8 % | 7.004 | 0.8401 | 24.61 | 29.30 |
| `an33_q3_4` | 8.8077 | 118.52 | -15.3 % | 8.467 | -23.0 % | 6.621 | 0.8706 | 23.27 | 26.73 |
| **`an33_q3_44`** | 8.7053 | **112.99** | **-19.3 %** | **8.083** | **-26.5 %** | 6.475 | 0.8833 | 22.75 | 25.76 |
| `an43_q3_3` | 9.0746 | 143.82 | +2.7 % | 10.580 | -3.8 % | 6.896 | 0.8318 | 25.17 | 30.26 |
| `an43_q3_4` | 8.8077 | 127.10 | -9.2 % | 9.362 | -14.9 % | 6.501 | 0.8673 | 23.73 | 27.36 |
| **`an43_q3_44`** | 8.7053 | **120.82** | **-13.7 %** | **8.900** | **-19.1 %** | 6.350 | 0.8824 | 23.18 | 26.27 |
| `an53_q3_3` | 9.0746 | 155.19 | +10.8 % | 11.834 | +7.6 % | 6.818 | 0.8212 | 25.75 | 31.35 |
| `an53_q3_4` | 8.8077 | 136.28 | -2.7 % | 10.369 | -5.7 % | 6.409 | 0.8616 | 24.20 | 28.09 |
| `an53_q3_44` | 8.7053 | 129.16 | -7.7 % | 9.815 | -10.8 % | 6.252 | 0.8790 | 23.61 | 26.86 |

## Réponse
1. **Au point de calage (Ip 8,705 MA = Ip publié à 0,06 %), A-02 ne tient plus dans ±15 % avec les piquages publiés** :
   - piquage ionique (αn 0,33) : Pfus −19,3 %, Q −26,5 % (les deux hors tolérance) ;
   - piquage électronique (αn 0,43) : Pfus −13,7 % (dans la tolérance), Q −19,1 % (hors tolérance).
   Seule la base αn 0,53, qui ne correspond à aucune espèce publiée, donnait l'accord (−7,7 % / −10,8 %).
2. **Il faut 4,3 % d'Ip en plus pour retrouver la tolérance** : à q95 3,3 (Ip 9,075 MA), αn 0,33 donne −4,8 % / −13,8 %
   et αn 0,43 +2,7 % / −3,8 %. À q95 3,4 (Ip 8,808 MA, +1,2 %), αn 0,33 reste hors tolérance (−15,3 % / −23,0 %).
3. **Décomposition** (`calculs/a02c_sparc_portee/fusion_piquage.txt`, modèle à la main qui redonne les rapports de
   Pfus de PROCESS à mieux que 0,01 %) : à q95 3,44, αn 0,33 contre 0,53 = piquage ×0,8106 × température ×1,0793
   = ×0,8748. Le plasma moins piqué rayonne moins de fusion à ⟨n⟩ et ⟨T⟩ égaux ; PROCESS le réchauffe un peu
   (⟨Te⟩ 6,475 contre 6,252 keV, τE 0,8833 contre 0,8790 s), ce qui ne rattrape qu'un tiers de la perte.
4. ⟨Te⟩ volumique reste sous le 7,3 keV publié dans toutes les configurations au calage (6,350-6,475 keV, −11 à −13 %) ;
   τE reste à +14,6 % (0,8824-0,8833 s contre 0,77 s). La compensation identifiée en A-05g2 (τE trop long, fusion trop
   faible à ⟨T⟩ donné) persiste ; avec les piquages publiés, elle ne suffit plus à tenir Q dans ±15 %.

## Conclusion (provisoire)
La validation A-02 de SPARC dépend d'un piquage de densité qui n'est pas celui de la publication. Avec ν_ni 1,33 ou
ν_ne 1,43, Q sort de la tolérance (−26,5 % ou −19,1 %) au point de calage d'Ip. Désaccord avec la publication à
hypothèses publiées : **PR `[À VÉRIFIER PAR ANTOINE]`** (fiche `fiches/sparc_0D.md`). Le statut d'A-02 n'est pas
modifié ici : c'est à Antoine de décider (il l'a maintenu VALIDE avec réserve le 2026-12-21). Questions 2 et 3
d'A-02c (forme des profils, portée pour ITER, ARC et le grand tokamak, critère de reproduction) restent à traiter.
*Note S-03 (2026-12-25)* : tranché depuis : A-02 VALIDE avec réserve (fusion de la PR #3 ; critère de reproduction de S-03, `DESK.md`).
