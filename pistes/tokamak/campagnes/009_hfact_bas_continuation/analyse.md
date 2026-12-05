# Analyse — campagne 009 : bas de plage de `hfact`, départ sous la borne (A-05b3, Nb3Sn, R0 libre)

> **Provisoire** (règle 3 de CLAUDE.md) : chaîne PROCESS reproduite sur SPARC (±10 %, A-02) mais pas sur ITER (A-03). Sauf mention contraire, toutes les valeurs viennent de `resultats.csv` / `resultats.jsonl` de cette campagne. Critère d'optimisation de la référence : minimiser R0 (`i_figure_merit = 1`, `references/large_tokamak_IN.DAT`). Questions : (1) jusqu'où le grand tokamak reste-t-il faisable quand on baisse la borne haute de `hfact` (`boundu(10)`) de 1,2 à 0,6 ; (2) quelle contrainte casse en premier ; (3) un démarrage à froid donne-t-il le même optimum que la continuation ?

## Résultat brut : 24 faisables sur 24
Les durées valent 15-29 s en continuation (19 configurations), 89-346 s à froid. Aucun échec : la correction de 008 (valeur de départ de `hfact` placée sous la borne) lève tous les `code_1`. Dans toutes les configurations, `hfact` est exactement sur sa borne (`hfact (max)` dans `bornes_atteintes`) et `ifail` = 1.

## 1. La chaîne de continuation (1,2 → 0,6) : aucune infaisabilité
| borne `hfact` | R0 (m) | ΔR0 vs ref | B0 (T) | Pfus (MW) | Q | coût (m$/kWh) | Δcoût vs ref |
|---|---|---|---|---|---|---|---|
| 1,20 (ref, à froid) | 7,926 | — | 5,173 | 2143 | 10,68 | 565,1 | — |
| 1,00 (c100) | 8,652 | +9,2 % | 5,227 | 2167 | 10,79 | 631,7 | +11,8 % |
| 0,80 (c080) | 9,735 | +22,8 % | 5,384 | 2210 | 10,97 | 752,6 | +33,2 % |
| 0,70 (c070) | 10,53 | +32,8 % | 5,535 | 2246 | 11,12 | 859,3 | +52,1 % |
| 0,60 (c060) | 11,612 | +46,5 % | 5,747 | 2302 | 11,37 | 1032,3 | +82,7 % |

- Le grand tokamak reste faisable (Pnet = 400 MW dans les 19 points) jusqu'à la borne la plus basse testée, `hfact` = 0,6 : **l'infaisabilité, si elle existe, est sous 0,6**. Ce n'est pas une impossibilité démontrée sous 0,6 (non testé).
- Le prix d'un confinement dégradé croît vite : par pas de 0,1 sur `hfact`, R0 gagne +4,2 % de 1,2 à 1,1 (7,926 → 8,255 m), +5,5 % de 1,0 à 0,9 (8,652 → 9,128 m), +10,3 % de 0,7 à 0,6 (10,53 → 11,61 m).
- Sur la plage 1,0-1,2, c110 (8,255 m) retrouve `h1_1` de 007 (8,260 m) et c112 (8,183 m) retrouve `h112` de 008 (8,188 m) : cohérence à 0,1 % près.
- Machine plus grande, mais la densité baisse (ne 8,30 → 6,29 ×10¹⁹ m⁻³, de ref à c060) et ⟨β⟩ aussi (0,0470 à 1,2 ; 0,0373 à 1,0 ; 0,0181 à 0,6). La limite de β ne joue donc pas vers le bas.

### Ce qui change dans les contraintes saturées (`actives`, `bornes_atteintes`)
- De ref à c090 (1,2 → 0,90) : 12 contraintes saturées, mêmes bornes (`hfact`, `q95`, `dx_tf_turn_steel`, `c_tf_turn`), aucun changement.
- **c085** (0,85) : la marge de température du supraconducteur du CS cesse d'être saturée, remplacée par la densité de courant BOP du CS (« CS coil BOP current density limit »). Premier changement de régime.
- **c075** (0,75) : la contrainte τα/τE ≥ 5 cesse d'être saturée ; la borne basse de `f_nd_alpha_thermal_electron` (0,05) est atteinte (c075 à c060). Le plasma ne fournit plus assez de confinement des alphas, et le code ramène la fraction d'hélium thermique à son minimum.
- Pas de nouvelle contrainte saturée au-delà : à 0,6, 11 contraintes saturées (puissance injectée 200 MW, Pnet 400 MW, densité de courant BOP du CS, courant critique TF, tension d'arrêt TF, point chaud TF, Tresca du CS, PsepBt/qAR, contrainte du boîtier TF, densité, durée d'impulsion). Pas de contrainte nouvelle qui « casse » : la machine grossit pour garder les mêmes limites d'ingénierie.

## 2. Démarrage à froid vs continuation : deux optima locaux différents
Comparaison à même borne (`froidXXX` démarrage à froid, `cXXX` chaîne) :

| borne | R0 froid / chaîne (m) | ΔR0 | Pfus (MW) froid / chaîne | Pinj (MW) froid / chaîne | coût froid / chaîne | Δcoût |
|---|---|---|---|---|---|---|
| 1,0 | 8,792 / 8,652 | +1,6 % | 1641 / 2167 | 75,1 / 200 | 577,6 / 631,7 | −8,6 % |
| 0,9 | 9,227 / 9,128 | +1,1 % | 1658 / 2185 | 75,1 / 200 | 625,9 / 681,9 | −8,2 % |
| 0,8 | 9,785 / 9,735 | +0,5 % | 1682 / 2210 | 75,1 / 200 | 694,5 / 752,6 | −7,7 % |
| 0,7 | 10,54 / 10,53 | +0,1 % | 1717 / 2246 | 75,1 / 200 | 801,5 / 859,3 | −6,7 % |
| 0,6 | 11,62 / 11,61 | +0,02 % | 2302 / 2302 | 200 / 200 | 1033 / 1032 | +0,1 % |

- À 1,0 → 0,7, les démarrages à froid convergent vers un **autre optimum local** : puissance injectée 75 MW (la limite de 200 MW n'est plus saturée), Pfus ~1650-1720 MW, Q ≈ 22 (contre ≈ 11), fraction de courant non inductif f = 0,278 contre 0,565 (à 1,0), Te 12,4 contre 14,6 keV (`resultats.jsonl`, c100 / froid100).
- **À 0,6 les deux démarrages coïncident** (R0 11,612 contre 11,612) : le second optimum disparaît.
- Pour le critère de la référence (minimiser R0), le point en chaîne est **meilleur** : il est faisable avec un R0 plus petit (jusqu'à −1,6 % à 1,0). Les démarrages à froid ne sont donc pas des optima globaux de R0. Pour le coût de l'électricité, c'est l'inverse : le point à froid est 6,7 à 8,6 % moins cher. Un optimiseur dont le critère serait le coût trouverait peut-être d'autres machines que celles de A-05 : **question ouverte** (A-05e).
- Conséquence de méthode : le résultat d'une configuration dépend du point de départ dès que l'on s'éloigne de la référence (et pas seulement les échecs). Pour les campagnes suivantes, comparer systématiquement continuation et démarrage à froid sur quelques points.

## Réponse aux questions de A-05b3
1. Faisable de `hfact` = 1,2 jusqu'à 0,6 (au moins), en chaîne comme à froid.
2. Aucune contrainte ne « casse » : la machine grossit (R0 +46 % à 0,6, coût +83 %). Changements de régime : CS (BOP) à 0,85, borne de `f_nd_alpha_thermal_electron` à 0,75.
3. Non : deux optima locaux jusqu'à 0,7 ; le point en chaîne a le plus petit R0, le point à froid le plus petit coût.

## Limites
- Mono-référence (grand tokamak Nb3Sn), A-03 non fait ; pas de réplique pour juger si les optima à froid sont des optima de VMCON ou un arrêt prématuré (`ifail` = 1 partout).
- Le critère de coût n'a pas été optimisé : la comparaison de coût ne dit rien d'un optimum de coût.
- Le point `ref` de 009 (7,926 m) est identique à celui de 005, 007 et 008.
