# A-02c — SPARC : portée de l'accord par compensation (travail en cours)

Statut : questions 1, 2, 2b et 3 traitées (provisoire) ; critère de reproduction tranché par l'agent (S-03, VALIDE le 2026-12-25 ; note en fin de fichier).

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

## Question 2b : rayonnement de cœur de PROCESS contre le modèle publié (calcul à la main, `rayonnement_coeur.py`, sortie `rayonnement_coeur.txt`, provisoire)
Modèle publié (Creely 2020, § 4, [doi:10.1017/S0022377820001257](https://doi.org/10.1017/S0022377820001257), page Cambridge
relue le 2026-12-22) : rayonnement = bremsstrahlung + impuretés (modèle de l'ion moyen ; 6 % He, W ≈ 1,5e-5, impureté
groupée Z = 8), Zeff 1,5, fraction D-T 0,85 ; le calcul complet équivaut à peu près à **2,25 × le bremsstrahlung** ;
le synchrotron n'est pas mentionné ; P_loss exclut tout le rayonnement. Aucune puissance rayonnée totale n'est publiée
dans le texte lu. Bremsstrahlung : formule du NRL (de mémoire, **[à vérifier]**).
- **Contrôle** : avec les tables Lz ADAS de PROCESS et les profils de `060/ctrl_an33_q3_44`, le cœur soustrait est
  reconstitué à 9,908 MW (PROCESS 9,886, +0,2 %), le total à 13,859 MW (PROCESS 14,175, −2,2 %).
- **Décomposition PROCESS** (ctrl) : H 2,80 MW, He 0,73, O 2,39, **W 5,60** (raie et freinage, tout le plasma) =
  11,52 MW, + synchrotron 2,34 MW. PROCESS ne retire de P_loss que le cœur ρ < 0,75 (7,57 MW) **plus** le synchrotron :
  9,91 MW ; le bord (3,95 MW) reste dans P_loss.
- **Modèle publié aux conditions publiées** (⟨T⟩ 7,3 keV, αT 1,5, ⟨ne⟩ 3,1e20) : 2,25 × bremsstrahlung = 11,48 MW
  (αn 0,33) à 12,25 MW (αn 0,43) ; les tables ADAS de PROCESS donnent 11,34 MW aux mêmes profils (−1 à −7 %).
  **La quantité de rayonnement est donc la même** ; seule la part retirée diffère : PROCESS retire 1,6 à 2,3 MW de moins
  que le modèle publié (cœur seul, mais synchrotron compris).
- **Le budget publié est cohérent avec P_loss ≈ P_sep** : P_heat 40,82 − 11,48/12,25 = 29,34/28,57 MW, contre P_sep
  publié 28,96 MW (+1,3 % / −1,3 %). La correction « cible mal posée » de la question 2 (CIMETIÈRE du 2026-12-22) était
  donc trop rapide : avec le rayonnement du modèle publié, P_loss vaut bien P_sep à ±1,3 %, et les formes à piédestal qui
  n'admettaient que 0,7-4,6 MW de rayonnement ne sont pas compatibles avec le modèle de l'article.
- **Le rayonnement n'explique pas pourquoi PROCESS est plus froid.** Retirer davantage de rayonnement (comme l'article)
  baisserait P_loss, donc W ∝ τE·P_loss ∝ P_loss^0,31 (IPB98) : PROCESS serait un peu plus froid encore. L'attribution
  « le verrou est le rayonnement de cœur » de `060/analyse.md` n'est pas confirmée (CIMETIÈRE).
- **Ce qui concorde : l'énergie stockée.** W publié impliqué = τE 0,77 s × P_loss = 22,59 MJ (αn 0,33) à 22,00 MJ (0,43) ;
  PROCESS : 22,755 MJ (+0,7 % / +3,5 %). PROCESS a la même W mais la répartit autrement : τE +14,7 % × P_loss −10 à −12 %.
  Et 22,00-22,59 MJ correspondent à une température « plate » W / (1,5 (⟨ne⟩ + ⟨ni⟩) V) de 7,35-7,55 keV, soit le
  ⟨T⟩ 7,3 keV publié à +0,7 / +3,4 % ; dans PROCESS, W porte la corrélation n-T des profils (⟨Te⟩ pondéré par la densité
  7,61 keV = 1,175 × ⟨Te⟩ volumique 6,47 keV), ce qui explique l'écart de ⟨Te⟩ volumique (−11 à −14 %).
- **Hypothèse (provisoire ; PR #4 relue et fusionnée le 2026-12-22)** : les chiffres du tableau 2 de Creely 2020 sont cohérents entre
  eux si l'énergie stockée est calculée avec les moyennes volumiques (W ≈ 3 ⟨n⟩⟨T⟩ V, sans corrélation des profils),
  alors que la fusion l'est avec des profils piqués. Le texte lu ne donne pas la définition de W **[à vérifier]** sur le
  PDF. Si c'est le cas, aucun code 0D qui intègre W sur les profils (PROCESS) ne peut redonner à la fois τE, ⟨T⟩ et Pfus
  publiés : l'écart de A-02 viendrait d'une convention, pas d'une physique manquante.

## Question 3 : portée et critère de reproduction (calcul à la main, `portee_question3.py`, sortie `portee_question3.txt`, provisoire)
Aucune simulation : lecture des `resultats.csv` de 028 (ITER), 055 (ARC) et 057 (SPARC) ; valeurs publiées et profils
sourcés dans l'en-tête du script.

**(1) La convention de W ne touche que SPARC.** Rapport W publié / W en moyennes volumiques (3/2 V ⟨n⟩⟨T⟩), comparé au
facteur de corrélation des profils c = ⟨nT⟩/(⟨n⟩⟨T⟩) de chaque base :
| Machine | W publié / W moyennes | c des profils | Lecture |
|---|---|---|---|
| SPARC (Creely 2020) | 1,024-1,051 (W impliqué 22,00-22,59 MJ, W moyennes 21,49 MJ) | 1,175-1,262 | moyennes (PR #4, cfspopcon) |
| ITER (IAEA 2002) | 1,001 (321 contre 320,7 MJ) | 1,020 (densité presque plate) | indiscernable (2 %) |
| ARC (Sorbom 2015) | 1,122-1,190 (138,4 MJ tiré de βN ; 116,3-123,3 MJ selon ni/ne) | 1,153 | profils (W tiré de β) |
Pour ITER la question est sans objet (c − 1 = 2 %) ; pour ARC, W vient de β et inclut la corrélation : l'écart
d'ARC (A-04, H98 et ⟨T⟩) n'est pas un artefact de convention. **L'écart « par compensation » de A-02 est propre à SPARC.**

**(2) Sensibilité de la fusion au piquage de densité** (⟨n⟩, ⟨T⟩ fixés, αn ± 0,1) : SPARC ×0,906 / ×1,095 ; ARC
×0,915 / ×1,085 ; ITER (piédestal ajusté, densité plate) ×0,989 / ×1,011 ; grand tokamak (proxy parabolique αn 1,0,
sans piédestal, indicatif) ×0,938 / ×1,062. Le verrou « profils » du 0D pèse donc environ ±9 % de Pfus par 0,1 de αn
pour les machines compactes à densité piquée (SPARC, ARC), ±1 % pour ITER. Pour comparaison, TORAX (A-11c, SPARC avec
le profil de densité publié de Rodriguez-Fernandez 2020) donne Q 11,10 contre 9,0 publié (`../../torax/a11c_sparc_rf2020/`).

**(3) Conclusions du projet qui dépendent du piquage.**
- A-02 (SPARC) : oui, au premier ordre. Aux piquages publiés, Pfus −19,3 % et Q −26,5 % (057) ; l'accord de A-02 tient
  à αn 0,53, non publié. La réserve d'Antoine (2026-12-21) reste nécessaire.
- A-03 (ITER) : non (densité plate, ×0,989-1,011 par 0,1 de αn ; robustesse de lecture déjà couverte par 028).
- A-04 (ARC) : αn 0,38 est tiré de n0/⟨n⟩ publiés ; l'incertitude ±0,1 vaut ±8,5 % de Pfus, moins que l'écart de
  ⟨T⟩ déjà expliqué (A-04c, A-04g). Pas de changement.
- A-05 (grand tokamak, cartographie des verrous) : les conclusions sont des comparaisons entre configurations de même
  forme de profil, sans référence publiée : la convention de W n'intervient pas (PROCESS est cohérent avec lui-même).
  La valeur absolue de Pfus, donc R0 et le coût à puissance nette fixée, dépend de αn 1,0 (≈ ±6 % de fusion par 0,1,
  proxy) : déjà dans la mention « provisoire ».
- A-11h (H ≈ 0,77 à 400 MWe) : TORAX y reçoit la densité **prescrite** depuis le profil PROCESS (αn 1,0) ; le point de
  cohérence dépend donc de ce piquage, non testé. Nouvelle unité A-11i.

**(4) Critère de reproduction plus strict : chiffrage aux points de référence** (W, ⟨Te⟩ volumique, τE à ±15 %) :
| Point | Pfus | Q | W | ⟨Te⟩ | τE |
|---|---|---|---|---|---|
| SPARC A-02 (057/an53_q3_44) | −7,7 % | −10,8 % | +4,5/+7,3 % | −14,4 % | +14,2 % |
| SPARC piquage publié (057/an33_q3_44) | **−19,3 %** | **−26,5 %** | +0,7/+3,4 % | −11,3 % | +14,7 % |
| ITER A-03 (028/rr10) | +3,9 % | −0,7 % | +2,2 % | −1,1 % | −7,1 % |
| ARC A-04 (055/a_h1_80, H98 1,8) | **−15,2 %** | **−31,6 %** | −10,1 % | −7,8 % | **+69,9 %** (+12,8 % contre W/P = 0,964 s) |
W passe partout ; ⟨Te⟩ et τE de SPARC sont à la limite (−14,4 %, +14,2 %), ce qui traduit la convention de W ; le τE
publié d'ARC est incohérent avec son propre W (a04e). Ajouter ⟨Te⟩ et τE ne disqualifie aucun point déjà validé, mais
ne détecte pas la compensation de A-02 (W et τE y concordent mieux au mauvais piquage qu'au bon).

## Décision proposée à Antoine (critère de reproduction pour A-02 à A-04)
*Note de relecture S-03 (2026-12-25 01:20)* : texte historique. Le critère de reproduction est tranché par l'agent (S-03, `DESK.md`, VALIDE) : Pfus et Q ±15 % aux piquages publiés, W ±15 % ; SPARC VALIDE avec réserve. Les PR citées ici sont fusionnées ; plus rien n'est demandé à Antoine sur ce point (règle 10).

Garder Pfus et Q à ±15 %, et ajouter deux exigences :
1. **Entrées de profil publiées** : l'accord doit tenir avec les piquages publiés (pas seulement avec un piquage libre
   qui compense) ; sinon la reproduction est « VALIDE avec réserve » et l'écart aux piquages publiés est chiffré.
2. **W à ±15 % dans la convention de la publication** (W publié, ou τE × P_loss publiés ; facteur c indiqué), à la place
   de τE et ⟨T⟩, qui dépendent de la convention et ne sont pas fiables dans toutes les publications (ARC).
Avec ce critère : ITER VALIDE ; ARC VALIDE avec réserve (déjà : écart expliqué terme par terme) ; SPARC VALIDE avec
réserve (Q −26,5 % aux piquages publiés). Rien ne change de statut ; la décision reste à Antoine.
