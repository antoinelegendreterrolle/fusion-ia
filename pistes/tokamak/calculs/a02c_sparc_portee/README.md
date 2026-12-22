# A-02c — SPARC : portée de l'accord par compensation (travail en cours)

Statut : question 1 traitée (campagne 057 analysée, provisoire) ; question 2 traitée (calcul à la main, puis campagne 060 analysée, provisoire) ; question 3 à faire.

## Fait nouveau de la relecture (2026-12-22)
Creely et al. 2020, § 4 ([doi:10.1017/S0022377820001257](https://doi.org/10.1017/S0022377820001257)) :
ν_ne = ν_ne^Angioni − 0,1 (« to be conservative ») et ν_ni = ν_ne^Angioni − 0,2 (« since the scaling from Angioni et al.
is for the electron density »), éq. 4.2 : ν_ne^Angioni = 1,347 − 0,117 ln ν_eff − 4,03 β. Avec ν_ni = 1,33 (tableau 2),
**ν_ne = 1,43** (αn 0,43). Les deux formules sont rendues en image dans la page : la lecture −0,1 / −0,2 est
**[à vérifier]** sur le PDF. L'en-tête de `references/sparc_IN.DAT` écrit « nu_ne = nu_ni + 0,2 = 1,53 » : d'après ce texte,
l'écart est de 0,1, pas de 0,2. Le αn 0,53 de la base ne correspond ni aux électrons (0,43) ni aux ions (0,33).
PROCESS n'a qu'un indice αn pour les deux espèces : 057 essaie 0,33 (ions : fusion), 0,43 (électrons : densité ligne
de IPB98) et 0,53 (contrôle = 031).

## Fusion par unité de densité (script `fusion_piquage.py`, sortie `fusion_piquage.txt`)
Profils paraboliques de PROCESS, ⟨σv⟩ de Bosch & Hale 1992 (coefficients de mémoire **[à vérifier]**, contrôle
1,136e-22 m³/s à 10 keV).
- À ⟨n⟩ et ⟨T⟩ fixés (αT 1,5) : αn 0,33 donne ×0,811 (6,25 keV) à ×0,814 (7,3 keV) face à 0,53 ; αn 0,43 donne ×0,904-0,906.
  L'estimation de départ « ×0,82 » de la relecture du 2026-12-21 est donc confirmée à 1 % près ; la loi simple
  (1+αn)²/(1+2αn), qui ignore le couplage n-T, ne donne que ×0,938.
- Contrôle contre PROCESS sur le test local de 057 (`campagnes/057_sparc_piquage_publie/test_local.md`, ⟨Te⟩ de PROCESS) :
  Pfus(0,33)/Pfus(0,53) modèle 0,87481 contre PROCESS 0,87480 ; Pfus(0,43)/Pfus(0,53) 0,93539 contre 0,93539.
  Le modèle reproduit donc la fusion de PROCESS ; il sera relancé sur `resultats.csv` de 057 (partie 2 du script).

## Piquage des autres bases (lu dans `references/*_IN.DAT`)
| Base | αn | αT | piédestal |
|---|---|---|---|
| `sparc_IN.DAT`, `sparc_rr10_IN.DAT` | 0,53 | 1,5 | non |
| `iter_pub_IN.DAT` | 0,03 | 1,57 | non |
| `arc_IN.DAT`, `arc_wes_IN.DAT` | 0,38 | 0,93 | non |
| `large_tokamak_IN.DAT`, `large_tokamak_rr10_IN.DAT` | 1,00 | 1,45 | oui |

## Question 1 : A-02 avec les piquages publiés (campagne 057, provisoire)
Au point de calage d'Ip (8,705 MA, q95 3,44) : αn 0,33 → Pfus −19,3 %, Q −26,5 % ; αn 0,43 → Pfus −13,7 %, Q −19,1 %
(`campagnes/057_sparc_piquage_publie/resultats.csv`). **Q sort de ±15 % dans les deux lectures.** Il faut Ip +4,3 %
(q95 3,3) pour revenir dans la tolérance. Rapports de Pfus reproduits par `fusion_piquage.py` (partie 2 de
`fusion_piquage.txt`) : piquage ×0,811 × température ×1,079 à αn 0,33. PR `[À VÉRIFIER PAR ANTOINE]` ouverte.

## Question 2 : formes à piédestal (calcul à la main, `profils_piedestal.py`, sortie `profils_piedestal.txt`, provisoire)
Données imposées : ⟨T⟩ 7,3 keV **volumique**, ⟨ne⟩ 3,1e20, ⟨ni⟩ 2,7e20 (tous D-T : borne haute de Pfus), ν_Te 2,5,
ν_ni 1,33, ν_ne 1,43, τE 0,77 s, V 21,12 m³ (Creely 2020, tableau 2). Forme de PROCESS (`i_plasma_pedestal` 1), 3480
formes balayées (ρ_ped 0,90-0,96, n_ped/⟨n⟩ 0,70-1,15, n_sep/⟨n⟩ 0,3-0,5, T_ped/⟨T⟩ 0,15-0,85, tbeta 1,5-3).
- Paraboliques aux ν publiés : W 25,77 MJ, W/τE 33,47 MW (+15,5 % sur P_sep 28,96 MW), Pfus 157,4 MW (+12,4 %).
- **L'écart « W/τE +13 % » de la relecture venait de la cible P_loss = P_sep.** IPB98 (Creely 2020, éq. 4.1) prend
  P_loss sans le rayonnement, donc P_sep ≤ P_loss = W/τE ≤ P_heat (40,8 MW). Avec H98 auto-cohérent (P = W/τE,
  densité ligne de chaque forme) : H98 0,971 à 1,059 pour toutes les formes ; 1905 formes régulières (αn ionique
  ≤ 1,5) à H98 1 ± 5 %, dont **485 donnent aussi Pfus 140 MW ± 5 %**, avec 0,7 à 4,6 MW de rayonnement de cœur
  implicite. Le point publié est donc cohérent en 0D avec ses piquages, à condition d'une forme à piédestal.
- Si l'on impose W/τE = P_sep ± 5 % (formes régulières) : Pfus 86,1 à 106,7 MW seulement ; la cible P_sep est donc
  à écarter.
- **La forme seule, à ⟨n⟩, ⟨T⟩, ν_n et ν_T fixés, fait varier Pfus de 86,1 à 177,0 MW** (formes régulières), soit
  −38 % à +26 % autour de 140 MW : un verrou « profils » propre au 0D, plus grand que la tolérance de ±15 %.
- Six formes retenues pour PROCESS (`choix_060.py`, `choix_060.txt`) : campagne 060 (`campagnes/060_sparc_piedestal/`),
  où PROCESS calcule lui-même ⟨T⟩ par le bilan de puissance.

## Question 2 (suite) : les formes à piédestal dans PROCESS (campagne 060, provisoire)
`campagnes/060_sparc_piedestal/analyse.md` (`verif_060.txt`). Six formes, rr 1,0, extrapolées à fni 0,2 (contrôle : ±2 %).
- Au calage d'Ip (q95 3,44) : Pfus 86,94-100,88 MW (−28 % à −38 %), Q 6,663-7,395 (−33 % à −39 %) ; à q95 3,3 :
  Pfus −9,9 % à −22,6 %, Q −17,5 % à −22,9 %. **Plus loin de SPARC que le profil parabolique de 057** (−19,3 % / −26,5 %).
- PROCESS est plus froid que les 7,3 keV imposés à la main : ⟨Te⟩ 6,25-6,67 keV, τE +16 % à +30 % ; il retire
  9,1-9,4 MW de rayonnement de cœur, contre 0,7-4,6 MW admis à la main. La réconciliation « piédestal + quelques MW
  rayonnés » ne tient donc pas dans PROCESS : le verrou est le bilan de puissance (rayonnement de cœur), pas seulement
  la forme.

## Reste à faire
- Comparer à la main le rayonnement de cœur de PROCESS au budget publié (13,4 MW pour tout le rayonnement, `fiches/sparc_0D.md`).
- Question 3 (portée pour ITER, ARC et le grand tokamak ; critère de reproduction).
