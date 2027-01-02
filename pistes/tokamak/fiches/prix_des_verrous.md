# Fiche — le prix de chaque verrou de la machine de 400 MWe (A-06)

> Rédigée le 2026-12-31 par l'unité A-06. Tous les chiffres viennent de
> `campagnes/089_prix_des_verrous/resultats.csv`, recalculés par `campagnes/089_prix_des_verrous/prix.py`
> (sortie `prix.txt`) ; détails et réserves dans `campagnes/089_prix_des_verrous/analyse.md`.
> Classement relatif : tendance de la chaîne 0D validée (A-02 à A-04, S-03). Valeurs : **provisoires**.

## Principe
On prend la machine de référence (grand tokamak, 400 MWe nets, R0 8,35 m, base `large_tokamak_rr10_IN.DAT`,
β total) et, pour chaque limite qui la dimensionne, on relâche cette limite de 10 % dans le sens favorable.
PROCESS réoptimise (R0 minimal). Le « prix » d'un verrou est ce qu'on gagnerait s'il était levé de 10 %.

## Tableau trié (départ à froid ; entre parenthèses, la plage sur les trois départs)

| Rang | Verrou (limite relâchée de 10 %) | Gain de taille R0 | Gain de coût de l'électricité | Verrou de `docs/VERROUS.md` |
|---|---|---|---|---|
| 1 | Confinement de l'énergie (hfact max) | −3,8 % (−3,8 à −3,9) | −5,3 % (−4,7 à −5,4) | 5 Scénarios et transport |
| 2 | Limite de densité (Greenwald) | −2,4 % (−2,4 à −3,5) | −4,5 % (−4,5 à −5,9) | 5 |
| 3 | Stabilité MHD (q95 min) | −1,5 % (−1,5 à −2,5) | −4,0 % (−4,0 à −5,3) | 5 (et 4 Disruptions) |
| 4 | Évacuation de puissance (PsepBt/qAR) | −1,2 % (−0,8 à −1,3) | −1,7 % (−1,1 à −1,8) | 7 Divertor |
| 5 | Durée de palier (7200 s) | −1,3 % (−1,1 à −1,4) | **+1,6 %** (+1,5 à +1,9) : pas un verrou de coût | 6 Modèles système |
| 6 | Solénoïde central : contrainte (Tresca) | −0,8 % (−0,7 à −0,9) | −0,6 % (−0,4 à −0,7) | 9 Aimants |
| 7 | Bobine TF : contrainte du boîtier | −0,6 % (−0,6 à −0,8) | −1,3 % (−1,3 à −1,6) | 9 Aimants |
| 8 | Cendres d'hélium (τα/τE) | −0,4 % (−0,4 à −0,8) | −0,9 % (−0,9 à −1,5) | 5 |
| 9 | Bobine TF : conducteur, quench, courant critique (5 limites réunies) | −0,6 % en tout | ≈ −0,5 % en tout | 9 Aimants |
| 10 | Chauffage max ; marge en température du solénoïde | ≈ 0 | ≈ 0 (chauffage : +1,7 % sur la branche à 200 MW) | — |
| — | Tout relâché ensemble | −10,7 % (−10,7 à −12,1) | −13,2 % (de −13,2 à **+1,0 %** selon la branche) | — |

Ligne 9 : somme à froid de c33, c34, c35 et des deux bornes de spire (−0,02 −0,12 −0,15 −0,17 −0,16 %
en R0 ; −0,09 −0,16 −0,26 −0,00 −0,02 % en coût, `prix.txt`). Avec le boîtier (ligne 7), toute la bobine TF
vaut −1,2 % de R0.

## Confrontation au tableau qualitatif (`docs/VERROUS.md`)
- **Accord** : le verrou 5 (scénarios et transport : confinement, densité, stabilité) est de loin le plus
  cher. Ses trois limites valent ensemble −7,7 % de R0 et −13,8 % de coût, soit plus de six fois toute la
  bobine TF. C'était le « premier signal » de la campagne 001 (H = 1,2 et q95 = 3 en butée) : il est maintenant chiffré.
- **Accord** : le divertor (verrou 7, ★★★) arrive juste après la physique du cœur (−1,2 % de R0, −1,7 % de coût),
  et il fixe le plafond de puissance de la machine (A-05f6, 1138 à 1466 MWe selon sa limite).
- **Désaccord apparent : les aimants (verrou 9).** `docs/VERROUS.md` (§ Lecture) dit que les limites des
  aimants TF « dimensionnent la machine » ; elles sont bien saturées (`verrous.md` : 49 à 55 configurations
  sur 55), mais **chacune pèse peu** : 10 % de plus sur l'une d'elles rapporte au plus 0,6 % de taille. Plusieurs
  limites TF saturent ensemble et se relaient (relâcher le courant critique fait apparaître la marge en
  température du supraconducteur) : lever l'une ne suffit pas, c'est l'aimant entier qu'il faudrait améliorer.
  Cette conclusion vaut pour le modèle Nb₃Sn de PROCESS et cette base ; pour un aimant HTS à champ élevé (ARC,
  SPARC), le prix de l'aimant se mesure autrement (champ crête plus haut, pas 10 % de marge en plus).
- **Ce que le tableau qualitatif ne voit pas** : la durée de palier et la puissance de chauffage réduisent la
  taille mais **renchérissent** l'électricité ; une limite saturée peut avoir un prix nul (marge du solénoïde) ;
  et le choix de branche de fonctionnement (75 ou 220 MW de chauffage) change le coût autant qu'un verrou (+1,0 %
  ou −13,2 % pour la même liste de relâchements).
- **Hors du champ de la couche 0D** : tritium (verrou 3), matériaux (8), disruptions (4) n'apparaissent pas comme
  limites de PROCESS dans cette base ; leur absence du tableau ne dit rien de leur prix.

## Limite de la méthode
10 % n'est pas le même effort partout : 10 % de confinement en plus est une hypothèse de physique ambitieuse
(hfact 1,32, soit H98 ≈ 1,16 dans la convention de la base d'IPB98 avec le facteur 0,88 de la référence, A-02h),
10 % de contrainte admissible sur un acier est un choix d'ingénierie. Le tableau mesure la sensibilité de la
machine à chaque limite, pas le coût pour la relâcher.

## À effort égal (A-06b, campagnes 091 et 092, provisoire)
Chaque limite déplacée d'un écart **publié** plutôt que de 10 % (sources : `campagnes/091_prix_effort_egal/campagne.json` ;
chiffres : `campagnes/091_prix_effort_egal/analyse.md` et `prix.txt`) :

| Déplacement publié | ΔR0 | Δcoût |
|---|---|---|
| Confinement +15 % (hfact 1,38 ; ± de la prédiction ITPA20 pour ITER, Hall et al. IAEA FEC 2021, diap. 13) | −5,46 % | −7,57 % |
| Confinement −8,3 % (hfact 1,10) | +3,71 % | +5,69 % |
| Confinement −15 % (hfact 1,02 ; campagne 092, `analyse.md`) | +7,17 % | +11,39 % |
| Tension de décharge TF 20 kV au lieu de 10 (DEMO A, Kovari et al. 2016, tableau 5) | −0,78 % | −0,93 % |
| Boîtier TF 660 MPa au lieu de 750 (DEMO A, plus sévère) | +0,80 % | +1,95 % |

Le confinement reste de loin le verrou le plus cher (facteur ≈ 7 sur R0 face à la tension de décharge) ; son prix
est presque linéaire (la règle de trois de 089 donnait −5,71 %), celui de la tension de décharge très sous-linéaire
(−1,72 % prédits, −0,78 % obtenus). Le prix du confinement est asymétrique : un écart en moins coûte 1,3 fois
plus de R0 (1,5 fois plus de coût) qu'un écart en plus n'en rapporte (campagne 092, `prix.txt`). Densité, q95 et autres
limites : voir ci-dessous (A-06b2).

### Limites restantes à une valeur publiée (A-06b2, campagne 095, provisoire)
Valeurs publiées et citations : `../campagnes/095_prix_effort_egal_2/sources_limites.md` ; chiffres :
`../campagnes/095_prix_effort_egal_2/analyse.md` et `prix.txt`.

| Limite à une valeur publiée | ΔR0 | Δcoût |
|---|---|---|
| Solénoïde 667 MPa (ITER ; base 750) | +1,35 % | +0,90 % |
| Solénoïde 600 MPa (EU-DEMO) | +3,06 % | +2,27 % |
| Solénoïde 450 MPa | +13,72 % | +22,47 % |
| Solénoïde 375 MPa (fatigue) | non convergé (reprise en 096) | |
| Solénoïde 1000 MPa (CHSN01) | −1,94 % | −1,23 % |
| Divertor 9 MW T/m (EU DEMO1 ; base 10) | +1,19 % | +1,67 % |
| Densité 0,9 n_G | +2,78 % | +5,97 % |
| τα/τE 4 (ITER FDR ; base 5) | −0,75 % | −1,79 % |
| CS 600 + divertor 9 + boîtier TF 660 ensemble | +5,50 % | +6,66 % |

Le solénoïde est un verrou convexe : 0,14 cm de R0 par MPa retiré près de 750 MPa, 1,1 cm/MPa entre 500 et
450 MPa ; le relâcher (1000 MPa) rapporte peu. Densité, divertor et cendres restent presque linéaires. Aligner
la base sur EU-DEMO coûte autant qu'un écart publié de confinement. Au divertor 9, un départ à froid trouve un
R0 plus petit (+0,46 %) mais un coût +14,35 % (chauffage 200 MW) : le minimum de R0 n'est pas unique.


## Origine des hypothèses « cendres d'hélium » (A-06d, 2027-01-02)

τα/τE min = 5 (contrainte 62, défaut de PROCESS) est la règle de conception d'ITER (f_He moyen 3,2 % à ITER) ; f_He max = 0,10 reprend le seuil « helium concentration can be maintained below 10% » des modèles d'ITER, qui n'est pas une limite mesurée. Citations, pages et empreintes : `../campagnes/093_cendres_he_puissance/sources_helium.md`. Sensibilité du verrou à ces deux choix : campagne 093 : voir ci-dessous.

## Cendres d'hélium selon la puissance et la tolérance d'hélium (A-06d, campagne 093, provisoire)

Chiffres : `../campagnes/093_cendres_he_puissance/analyse.md` (extraits par `extrait.py` → `extrait.txt`).
- Base (f_He max 0,10, τα/τE 5) : le confinement est le verrou jusqu'à 600 MWe (H 1,2000 en butée) ; les deux bornes sont atteintes ensemble à 625 MWe (H 1,1978) ; au-delà, les cendres plafonnent le confinement utile (H 1,0907 à 700, 0,7261 à 1100 MWe).
- Prix des cendres selon la puissance : f_He max 0,10 → 0,11 vaut −0,00 % de R0 à 600, −3,63 % à 700, −6,88 % à 1100 MWe ; τα/τE 5 → 4,5 vaut −0,62 %, −4,45 %, −13,41 %.
- À 400 MWe, le verrou apparaît à f_He max 0,075 ou τα/τE 7 (R0 +7,30 % à τα/τE 7) ; à 700 MWe, f_He max 0,075 coûte +21,76 % de R0 et +40,82 % de coût, f_He max 0,15 ramène le confinement en tête (hfact 1,32 : −3,22 %).
- Reprise à petits pas (campagne 094, `../campagnes/094_cendres_pas_fins/analyse.md`, `extrait.py` → `extrait.txt`) : aucune infaisabilité démontrée. 400 MWe passe à f_He max 0,05 (R0 +53,67 %, coût +117,91 %) ; 700 MWe jusqu'à 0,0675 (R0 +42,73 %, coût +80,31 %), plafond plus bas non tranché (plantage numérique à 0,065).
- À f_He max 0,075, le coût minimal de la chaîne passe de 700 MWe à 500 MWe (520,57, +29,03 % par rapport à `r700` à 0,10), fond plat (+0,48 % à 450, +0,73 % à 550 MWe).
- À exigence f_He max / (τα/τE min) égale, tolérer plus d'hélium coûte plus (dilution) : +1,04 à +10,55 % de R0 sur 4 paires.
