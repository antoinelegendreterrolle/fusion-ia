# Analyse — campagne 094 : reprise à petits pas du verrou des cendres d'hélium (A-06d, suite de 093)

> Statut : **provisoire** (grand tokamak, machine non publiée). Base `references/large_tokamak_rr10_IN.DAT`, figure de mérite R0. Tous les chiffres viennent de `resultats.csv` / `resultats.jsonl` (53 configurations, 34 faisables), extraits par `extrait.py` → `extrait.txt` (numéros de section entre crochets). « Coût » = `coe_mUSD_kWh_1990`. f_He = `f_nd_alpha_thermal_electron` (variable d'itération 109) ; « f_He max » est sa borne haute. Balises : [H] hfact en butée, [F] f_He en butée.

## Contrôle [§ 1]
- Les points repris de 093 sont retrouvés à ≤ 1,2e-11 près en R0 et au centième en coût : `r700` R0 9,42005951762363 m (093 : 9,4200595176228 ; 086 : 9,42005951762363, au bit près), `g400_f0750` 8,343683 m, `g700_f0750` 11,469640 m, coût 568,1326 dans les deux.
- **Recalcul indépendant** [§ 5] : f_He requis = (τα/τE min) × τE × S_α / n_e, S_α = Pfus / 17,59 MeV / V, redonne f_He de la solution à +0,10 à +0,13 % sur les 34 faisables (ex. `g400_f0500` 0,0501 contre 0,0500).

## 1. Aucune des deux tolérances serrées n'est infaisable [§ 2]

| 400 MWe, f_He max | R0 (m) | dR0 | coût | dcoût | H |
|---|---|---|---|---|---|
| 0,10 (`p400`) | 8,3477 | — | 535,52 | — | 1,2000 [H] |
| 0,075 | 8,3437 | −0,05 % | 534,87 | −0,12 % | 1,2000 [HF] |
| 0,0625 | 9,4532 | +13,24 % | 652,57 | +21,86 % | 0,9168 [F] |
| 0,0575 | 10,2763 | +23,10 % | 759,18 | +41,77 % | 0,7857 [F] |
| 0,0525 | 11,6501 | +39,56 % | 978,61 | +82,74 % | 0,6405 [F] |
| **0,05** | **12,8278** | **+53,67 %** | **1166,97** | **+117,91 %** | 0,5689 [F] |

| 700 MWe, f_He max | R0 (m) | dR0 | coût | dcoût | H |
|---|---|---|---|---|---|
| 0,10 (`r700`) | 9,4201 | — | 403,45 | — | 1,0907 [F] |
| 0,0875 | 10,1403 | +7,65 % | 453,31 | +12,36 % | 0,9265 [F] |
| 0,075 | 11,4696 | +21,76 % | 568,13 | +40,82 % | 0,7322 [F] |
| 0,0725 | 11,8864 | +26,18 % | 610,09 | +51,22 % | 0,6888 [F] |
| 0,07 | 12,5452 | +33,18 % | 665,65 | +64,99 % | 0,6521 [F] |
| **0,0675** | **13,4456** | **+42,73 %** | **727,46** | **+80,31 %** | 0,6106 [F] |
| 0,065 | échec numérique (`code_1`, `RuntimeError: Failed to converge after 50 iterations, value is nan`, scipy `newton`) | | | | |

- **400 MWe reste faisable à f_He max 0,05** (l'erreur d'entrée de 093 est corrigée par `boundl(109)` 0,01) : l'échec de 093 n'était pas une infaisabilité. Le prix est fort : R0 +53,67 %, coût +117,91 %, avec un confinement utilisable de H 0,5689 seulement.
- **700 MWe est faisable jusqu'à f_He max 0,0675** (R0 +42,73 %, coût +80,31 %). Le pas suivant (0,065) plante dans une résolution interne (NaN), ce qui n'est pas un `ifail` de l'optimiseur ; les 6 points suivants (0,0625 → 0,05) partent alors à froid de la base (R0 de départ 8,0 m, mêmes violations à ≤ 0,02 près : point chaud TF −1,006, Pnet −0,69 à −0,73) et ne disent rien (CIMETIÈRE, et le constat de 090 : au-dessus de ~600 MWe, un démarrage à froid dans cette base échoue toujours). Le plafond à 700 MWe sous 0,0675 reste ouvert (règle 4).
- La pente est régulière, sans falaise : à 700 MWe, chaque 0,0025 de f_He en moins coûte 4,4 à 9,6 points de R0 entre 0,075 et 0,0675.

## 2. Jusqu'où monte τα/τE min [§ 3]

| point | dernier faisable | R0 (dR0) | H | pas suivant |
|---|---|---|---|---|
| 400 MWe, f_He max 0,075 | τα/τE 7,0 | 11,9067 (+42,63 %) | 0,6360 | 7,5 : `ifail` 5 en 132 s (divertor −0,155, Pnet −0,144) |
| 400 MWe, f_He max 0,10 | τα/τE 9,5 | 13,6913 (+64,01 %) | 0,5725 | 10 : `ifail` 5 (seule violation : τα/τE −0,050) |
| 700 MWe, f_He max 0,075 | τα/τE 5,5 | 13,5858 (+44,22 %) | 0,6123 | 6 : `ifail` 5 (τα/τE −0,083, boîtier TF −0,007) |
| 700 MWe, f_He max 0,10 | τα/τE 7,0 | 13,8682 (+47,22 %) | 0,6287 | 7,5 : `ifail` 5 (τα/τE −0,067, boîtier TF −0,003) |

- Par rapport à 093, les pas de 0,5 gagnent 1 pas à 400 MWe (9,5 au lieu de 8,5 à f_He 0,10) et à 700 MWe (7,0 au lieu de 6,0 à f_He 0,10 ; 5,5 au lieu de 5 à f_He 0,075) ; à 400 MWe, f_He 0,075, le dernier faisable reste 7,0.
- Les derniers points faisables sont tous à R0 13,6-13,9 m (sauf 400 MWe / 0,075 : 11,9 m, qui bute sur le divertor et Pnet). Les échecs suivants laissent surtout la contrainte τα/τE violée de 5 à 8 % : le solveur n'a pas fait le pas, ce qui peut être un plafond proche ou un pas encore trop grand (non tranché, règle 4). Les cascades `code_1` qui suivent (`x ... greater than an upper bound`, départ à froid au-dessus de la borne f_He resserrée) ne disent rien.
- Pour l'usage du projet, la réponse suffit : **sur la plage défendable (τα/τE 4-7, `093/sources_helium.md`), les deux puissances restent faisables** partout sauf à 700 MWe avec f_He max 0,075 au-delà de τα/τE 5,5, où le prix dépasse déjà +44 % de R0.

## 3. Ce qui compte est le quotient f_He max / (τα/τE min), plus la dilution [§ 6]
La contrainte 62 impose τE S_α / n_e ≤ f_He / (τα/τE) (recalcul § 5). À quotient égal ou presque, tolérer plus d'hélium (donc un rapport τα/τE plus grand) coûte **plus** : la dilution du combustible par l'hélium s'ajoute.

| paire (quotient) | R0 (m) | paire | R0 (m) | écart |
|---|---|---|---|---|
| `g400_f0625` (0,01250) | 9,4532 | `g400_f0750_t060` (0,01250) | 9,6568 | +2,15 % |
| `g400_f0575` (0,01150) | 10,2763 | `g400_f1000_t085` (0,01176) | 10,9645 | +6,70 % |
| `g700_f0675` (0,01350) | 13,4456 | `g700_f0750_t055` (0,01364) | 13,5858 | +1,04 % |
| `g700_f0700` (0,01400) | 12,5452 | `g700_f1000_t070` (0,01429) | 13,8682 | +10,55 % |

Dans les deux dernières lignes de chaque puissance, le second point a même une exigence plus douce (quotient plus grand) et reste plus gros. Conséquence pratique : une mauvaise évacuation de l'hélium (τα/τE grand) n'est pas compensée à l'identique par une tolérance d'hélium plus grande.

## 4. À f_He max 0,075, le coût minimal est vers 500 MWe [§ 4]

| Pnet (MWe) | R0 (m) | coût | H | bornes |
|---|---|---|---|---|
| 300 | 8,0699 | 657,00 | 1,2000 | [H] |
| 350 | 8,2111 | 587,72 | 1,2000 | [H] |
| 400 | 8,3437 | 534,87 | 1,2000 | [HF] |
| 450 | 8,7971 | 523,05 | 1,0963 | [F] |
| **500** | **9,2882** | **520,57** | 1,0013 | [F] |
| 550 | 9,8013 | 524,37 | 0,9200 | [F] |
| 600 | 10,3324 | 533,49 | 0,8493 | [F] |
| 650 | 10,8863 | 548,30 | 0,7872 | [F] |
| 700 | 11,4696 | 568,13 | 0,7322 | [F] |

- À f_He max 0,075, la bascule confinement → cendres est à 400 MWe (les deux bornes ensemble), au lieu de 600-625 MWe à 0,10 (093) ; le minimum du coût de la chaîne passe de 700 MWe (`r700`, 403,45) à **500 MWe (520,57, +29,03 %)**, avec un fond plat : 450 et 550 MWe sont à +0,48 % et +0,73 % du minimum.
- Même schéma qu'à 0,10 : le minimum du coût tombe juste après la bascule, là où le confinement cesse d'être utilisable en entier (093 § 1).

## Échecs (règle 4)
- `g700_f0650` : plantage numérique interne (NaN dans `newton` de scipy) en 23,1 s, depuis `g700_f0675` faisable. Pas un `ifail`. Suites `g700_f0625`-`g700_f0500` : départ à froid (R0 8,0 m), `ifail` 5 en ~11,5 s, non informatifs.
- `ifail` 5 à la continuation : `g400_f0750_t075`, `g400_f1000_t100`, `g700_f0750_t060`, `g700_f1000_t075` ; `g700_f1000_t080` part à froid. Cascades `code_1` (erreur d'entrée, départ au-dessus de la borne) : `g400_f0750_t080`-`t100`, `g700_f0750_t065`, `t070`.
- Ces cas vont au CIMETIÈRE ; une reprise par pas de 0,1 en τα/τE et de 0,001 en f_He (700 MWe) est proposée en A-06e.

## Réponse aux questions (provisoire)
1. **Pas d'infaisabilité démontrée** : 400 MWe passe à f_He max 0,05 (R0 +53,67 %, coût +117,91 %) et 700 MWe jusqu'à 0,0675 (R0 +42,73 %, coût +80,31 %) ; sous 0,0675 à 700 MWe, la question reste ouverte (plantage numérique, pas un `ifail`).
2. τα/τE min monte au moins jusqu'à 9,5 (400 MWe, f_He 0,10), 7,0 (400 MWe, 0,075 ; 700 MWe, 0,10) et 5,5 (700 MWe, 0,075), à des R0 de +42 à +64 %.
3. À f_He max 0,075, l'électricité la moins chère est vers 500 MWe (520,57, soit +29 % par rapport au minimum de la base à f_He 0,10).
4. Rien de contraire à une publication ni aux analyses précédentes (les prévisions de 093 sont retrouvées) : pas de PR.
