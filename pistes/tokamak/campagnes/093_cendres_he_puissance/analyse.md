# Analyse — campagne 093 : à partir de quelle puissance les cendres d'hélium plafonnent-elles le confinement utile ? (A-06d)

> Statut : **provisoire** (grand tokamak, machine non publiée ; A-04 ARC à faire). Base `references/large_tokamak_rr10_IN.DAT`, figure de mérite R0. Tous les chiffres viennent de `resultats.csv` / `resultats.jsonl` (97 configurations, 73 faisables), extraits par `extrait.py` → `extrait.txt`. « Coût » = `coe_mUSD_kWh_1990`. f_He = `f_nd_alpha_thermal_electron` (fraction d'hélium thermique rapportée à n_e, variable d'itération 109), dont la borne haute est « f_He max ». Origine des valeurs 5 et 0,10 : `sources_helium.md`.

## Contrôle
- La chaîne `p400`-`r1100` redonne les valeurs de 086 à la 13e décimale : `r700` R0 9,4200595176228 m contre 9,42005951762363 dans 086 (écart relatif ≈ 1e-13 ; pas exactement au bit près, probablement un autre exécuteur GitHub), coût 403,4546 dans les deux (`extrait.txt` § 1). Mêmes bornes atteintes.
- **Recalcul indépendant** (§ 5 de `extrait.txt`) : f_He requis = (τα/τE min) × τE × S_α / n_e, avec S_α = Pfus / 17,59 MeV / V. Sur les 73 faisables, il redonne f_He de la solution à +0,11 à +0,15 % près (ex. `r700` 0,1001 contre 0,1000 ; `p400` 0,0747 contre 0,0746). La contrainte 62 est donc bien lue comme une borne sur f_He à τE et S_α donnés.

## 1. La bascule a lieu entre 600 et 625 MWe

| point | R0 (m) | coût | H | f_He | prix hfact 1,32 (dR0 / dcoût, %) | prix f_He 0,11 | prix τα/τE 4,5 |
|---|---|---|---|---|---|---|---|
| `p400` | 8,3477 | 535,52 | 1,2000 | 0,0746 | −3,81 / −5,40 | −0,05 / −0,12 | −0,42 / −1,00 |
| `r600` | 8,8324 | 413,82 | 1,2000 | 0,0972 | −1,19 / −1,65 | −0,00 / −0,00 | −0,62 / −1,63 |
| `t625` | 8,8984 | 404,99 | 1,1978 | 0,1000 | −0,00 / −0,00 | −0,07 / −0,09 | −0,74 / −1,85 |
| `t650` | 9,0710 | 404,21 | 1,1599 | 0,1000 | −0,00 / −0,00 | −1,30 / −1,81 | −2,01 / −3,69 |
| `r700` | 9,4201 | 403,45 | 1,0907 | 0,1000 | −0,00 / −0,01 | −3,63 / −5,09 | −4,45 / −7,24 |
| `r800` | 10,1493 | 408,36 | 0,9734 | 0,1000 | −0,00 / −0,00 | −4,27 / −6,35 | −6,70 / −10,86 |
| `r1000` | 12,2079 | 444,75 | 0,7991 | 0,1000 | −0,00 / −0,03 | −6,37 / −8,40 | −11,75 / −15,26 |
| `r1100` | 13,8722 | 478,33 | 0,7261 | 0,1000 | −0,00 / −0,03 | −6,88 / −10,18 | −13,41 / −17,33 |

(`extrait.txt` §§ 2-3.)
- Jusqu'à 600 MWe, hfact est en butée (H 1,2000) et f_He sous sa borne (0,0746 → 0,0972) : le confinement est le verrou et relâcher f_He max ne rapporte rien (−0,00 % à `r600`).
- À `t625`, les deux bornes sont atteintes ensemble (H 1,1978, f_He 0,1000). Dès `t650`, H descend sous 1,2 (1,1599) et le prix de hfact est nul : **le verrou passe du confinement aux cendres entre 600 et 625 MWe** (provisoire).
- Au-delà, le confinement utilisable baisse avec la puissance : H 1,0907 à 700, 0,9734 à 800, 0,7261 à 1100 MWe. Le prix des cendres grandit : f_He 0,11 vaut −3,63 % de R0 à 700 et −6,88 % à 1100 MWe ; τα/τE 4,5 vaut −4,45 % et −13,41 %. À 800 MWe et au-delà, même relâchées, les cendres restent le verrou (H après relâchement 1,1219 / 1,0782 à `r800`, sous 1,2).
- Le coût minimal de la chaîne est à `r700` (403,45) ; `t675` est à 403,54 : le minimum de coût se trouve juste après la bascule, à l'endroit où le confinement cesse d'être utilisable en entier.

## 2. Grille f_He max × τα/τE min à 400 MWe

| f_He max \ τα/τE min | 4,5 | 5 | 6 | 7 | 8,5 | 10 |
|---|---|---|---|---|---|---|
| 0,05 | — (entrée) | — (entrée) | — | — | — | — |
| 0,0625 | | +13,24 % (H 0,917) | | | | |
| 0,075 | −0,41 % (H) | −0,05 % (H et f_He) | +15,68 % (f_He, H 0,891) | +42,63 % (H 0,636) | échec (`ifail` 5) | — (cascade) |
| 0,10 | −0,42 % (H) | 0 (H) | +0,79 % (H) | +7,30 % (f_He, H 1,056) | +31,35 % (H 0,738) | échec (`ifail` 5) |
| 0,15 | −0,41 % (H) | −0,05 % (H) | +0,79 % (H) | +1,83 % (H) | +4,03 % (H) | +14,77 % (f_He, H 0,988) |

Écart de R0 à `p400` ; entre parenthèses, la borne en butée (H = hfact, f_He = fraction d'hélium) (`extrait.txt` § 4).
- La prévision de la contre-expertise de la PR #10 (bascule vers f_He max 0,075 ou τα/τE 7 à 400 MWe) est confirmée : à 0,075 les deux bornes sont atteintes ensemble (`g400_f0750`, H 1,2000, f_He 0,0746) ; à 0,10 la bascule a lieu entre τα/τE 6 (f_He 0,0918, H 1,2) et 7 (f_He 0,1000, H 1,056).
- Dès que les cendres sont en butée, R0 croît vite : +13,24 % à f_He 0,0625 ; +42,63 % à (0,075 ; 7), coût +93,16 %.

## 3. Grille à 700 MWe

| f_He max \ τα/τE min | 4,5 | 5 | 6 | 7 | 8,5 | 10 |
|---|---|---|---|---|---|---|
| 0,0625 | | échec (`ifail` 5, Pnet −0,81) | | | | |
| 0,075 | +9,66 % (f_He, H 0,883) | +21,76 % (f_He, H 0,732), coût +40,82 % | échec (`ifail` 5) | — (cascade) | — | — |
| 0,0875 | | +7,65 % (f_He, H 0,927), coût +12,36 % | | | | |
| 0,10 | −4,45 % (H) | 0 (f_He, H 1,091) | +15,29 % (f_He, H 0,828), coût +28,59 % | échec (`ifail` 5) | — (cascade) | — |
| 0,15 | −4,48 % (H) | −3,66 % (H) | −1,17 % (H) | +7,07 % (f_He, H 1,030) | +35,22 % (f_He, H 0,776) | échec (`ifail` 5) |

Écart de R0 à `r700` (`extrait.txt` § 4).
- Sur la plage défendable d'après `sources_helium.md` (f_He max 0,05-0,10, τα/τE 4-7), le point 700 MWe est **limité par les cendres partout sauf à τα/τE 4,5** : la seule case de cette plage où hfact revient en butée est (0,10 ; 4,5).
- Le verrou se durcit vite quand on resserre l'hypothèse : R0 +7,65 % à f_He 0,0875 et +21,76 % à 0,075 (coût +12,36 % et +40,82 %). À 0,075, le coût à 700 MWe (568,13) dépasse celui de 400 MWe à la même borne (534,87, `g400_f0750`) : le minimum de coût de la chaîne se déplace alors vers les puissances plus basses (à vérifier par une chaîne en puissance à f_He 0,075, campagne suivante).
- `g700_f1500_h132` : à f_He max 0,15, la puissance 700 MWe est de nouveau limitée par le confinement (H 1,2000 à `g700_f1500`) ; hfact 1,32 ôte encore 3,22 % de R0 et f_He monte à 0,1211 sans atteindre 0,15 (`bornes_atteintes` : hfact). **Avec une tolérance d'hélium de 15 %, le classement de 089 revient** : le confinement redevient le premier verrou.

## Échecs (règle 4 : aucun n'est une infaisabilité)
- **Erreur d'entrée, f_He max 0,05** (`g400_f0500`, `g700_f0500` et leurs 10 suites) : `ValueError: x is initially in an infeasible region because at least one x is lower than a lower bound`. La valeur de départ 0,049 est sous la borne basse de la variable 109 (0,05 d'après ce message et le défaut 0,05-0,15 relevé par la contre-expertise de la PR #10). Corrigé dans 094 : `boundl(109)` 0,01.
- **Cascades** (`g400_f0750_t100`, `g700_f0750_t070..t100`, etc., `code_1` en 3,6-6,0 s) : départ non faisable → démarrage à froid depuis la base, dont f_He de départ dépasse la borne resserrée (`x ... greater than an upper bound`). Ne disent rien de la physique.
- **Vrais échecs de continuation** (`ifail` 5) : `g400_f0750_t085` (pas 7 → 8,5), `g400_f1000_t100` (8,5 → 10), `g700_f0625` (0,075 → 0,0625), `g700_f0750_t060` (5 → 6), `g700_f1000_t070` (6 → 7), `g700_f1500_t100` (8,5 → 10). Chaque fois, le dernier point faisable a déjà un R0 très supérieur à la base (+15 à +42 %) : on s'approche probablement d'un plafond de puissance, mais il faut des pas plus petits avant de le dire → campagne 094.

## Réponse à la question (provisoire)
1. Sur le grand tokamak avec les hypothèses de la base (f_He max 0,10, τα/τE 5), **les cendres d'hélium plafonnent le confinement utile à partir de 600-625 MWe** ; au-dessus, le confinement utilisable décroît (H 1,09 à 700, 0,73 à 1100 MWe).
2. Le verrou dépend fortement de la tolérance d'hélium : à f_He max 0,075 (entre le 3,2 % moyen d'ITER et le seuil de modélisation de 10 %, `sources_helium.md`), il apparaît dès 400 MWe ; à 0,15 il disparaît à 700 MWe. La règle τα/τE = 5 est sur le fil à 400 MWe (6 passe, 7 bascule).
3. Rien de contraire à une publication ni d'inattendu par rapport à la contre-expertise de la PR #10, dont la prévision chiffrée est retrouvée : pas de PR.
