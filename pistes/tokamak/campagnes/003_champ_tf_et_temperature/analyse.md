# Analyse — campagne 003 : champ crête des bobines TF et température de l'hélium (A-05a, version Nb3Sn)

> **Provisoire** (règle 3 de CLAUDE.md) : la chaîne PROCESS n'a pas encore reproduit de machine publiée (A-02 à A-04). Les valeurs viennent de `resultats.csv` / `resultats.jsonl` de cette campagne ; le champ crête `B_pk` est **dérivé** : `B_pk = b_tf_inboard_max × (1 − marge)` avec la marge normalisée de la contrainte 25 du jsonl (la valeur obtenue, 11,90 T, est la même pour les plafonds 12,5 à 20 T, ce qui confirme la formule). Coûts en dollars 1990 (modèle PROCESS) : seules les variations relatives ont un sens.

## Question
À 400 MWe, quel champ crête sur les bobines TF la référence exploite-t-elle, que se passe-t-il quand le plafond `b_tf_inboard_max` descend de 14 à 9 T ou monte à 16 et 20 T, et quand la température de l'hélium TF varie de 3,5 à 6,5 K ? Quelle contrainte prend le relais ?

## Résultats (23 configurations, 19 faisables, 4 en erreur)

### 1. Le plafond de 14 T n'est pas ce qui limite la référence
| Config | plafond (T) | B_pk (T) | R0 (m) | Pfus (MW) | Q | coût d'investissement (M$) | coût de l'électricité (m$/kWh) |
|---|---|---|---|---|---|---|---|
| ref | 14 | 11,95 | 8,000 | 2064 | 11,36 | 11 053 | 555,2 |
| b13 | 13 | 11,90 | 8,000 | 2057 | 11,42 | 11 028 | 553,8 |
| b12 | 12 | 11,90 | 8,000 | 2057 | 11,42 | 11 028 | 553,8 |
| b16 | 16 | 11,90 | 8,000 | 2057 | 11,42 | 11 028 | 553,8 |
| b20 | 20 | 11,90 | 8,000 | 2057 | 11,42 | 11 028 | 553,8 |

- Le champ crête utilisé est 11,9 T (11,95 T pour `ref`). Entre 12 et 20 T de plafond, R0, Pfus, Q et coûts sont identiques (R0 = 8,000 m partout). L'écart `ref`/`b20` sur Pfus (0,35 %) est du bruit de convergence de VMCON, déjà vu en test local (journal du 03/12).
- La contrainte « TF peak toroidal field » n'est **pas saturée** pour un plafond ≥ 12,5 T ; elle devient « proche » à 12 T (marge 0,0081) et saturée dès 11,5 T.
- Ce qui limite le champ à 11,9 T quand le plafond est relâché : pour b13 à b20, les contraintes TF saturées sont la tension de décharge et la contrainte du boîtier ; la densité de courant critique du conducteur (marge 0,0143) et le point chaud du quench sont « proches » (colonnes `actives` et `proches` de `resultats.csv`). Le conducteur reste du Nb3Sn : **relâcher le plafond ne sert à rien tant que le conducteur ne tient pas plus de champ**, ce qui est la question HTS (A-05a2), hors de portée de cette campagne.
- **Limite de la campagne** : R0 = 8,000 m est exactement la borne basse `boundl(3) = 8,0` de la référence, et la figure de mérite est la minimisation de R0 (`i_figure_merit = 1`). Pour un plafond ≥ 12 T, la campagne ne peut donc pas montrer si la machine rétrécirait. Un test local (non versionné, hors campagne) avec `boundl(3) = 5` donne R0 = 7,93 m pour `ref` et 7,92 m pour un plafond de 15 T : le gain possible est de l'ordre de 1 %. La campagne 005 refait la mesure avec R0 libre.

### 2. Abaisser le plafond sous 12 T : le plafond devient la limite
| Config | plafond (T) | R0 (m) | Pfus (MW) | Q | investissement (M$) | coût élec. (m$/kWh) |
|---|---|---|---|---|---|---|
| b12 | 12 | 8,000 | 2057 | 11,42 | 11 028 | 553,8 |
| b11_5 | 11,5 | 8,056 | 1891 | 13,44 | 10 685 | 541,0 |
| b11 | 11 | 8,130 | 1666 | 19,02 | 10 235 | 518,6 |
| b10_5 | 10,5 | 8,390 | 1606 | 21,19 | 10 393 | 526,3 |
| b10 | 10 | 8,748 | 1612 | 21,28 | 10 833 | 538,2 |
| b9_5 | 9,5 | 9,149 | 1619 | 21,40 | 11 373 | 541,2 |
| b9 | 9 | 9,602 | 1629 | 21,54 | 12 043 | 540,7 |

- De 12 à 9 T de plafond, R0 passe de 8,00 à 9,60 m (+20 %) ; l'investissement augmente de 9 % (11 028 → 12 043 M$) mais n'est **pas monotone** : il baisse d'abord de 7 % à 11 T (10 235 M$) avant de remonter.
- Le coût de l'électricité passe par un **minimum à 11 T (518,6 m$/kWh, −6,4 % par rapport à `b12`)**. Ce n'est pas un optimum de coût au sens de PROCESS (la figure de mérite est R0) : à 11 T l'optimiseur trouve une machine à Pfus plus faible (1666 contre 2057 MW) et Q plus élevé (19,0 contre 11,4) pour la même puissance nette de 400 MWe. **Hypothèse non testée** : la référence à R0 = 8 m, bloquée sur sa borne basse, est suralimentée en puissance de fusion ; elle n'est pas la machine la moins chère. Cela relativise le « coût » comme mesure du gain d'un champ plus élevé (voir aussi A-06).
- Contraintes qui prennent le relais en dessous de 12 T : « TF peak toroidal field », « TF coil superconductor critical current density » et « TF quench hotspot current density » passent de non saturées/proches à saturées (b11_5 à b9) ; la marge en température du solénoïde central (CS) est saturée de b12 à b11 puis devient large (1,51 à b10_5, 3,07 à b9).
- Variables bloquées : `c_tf_turn` passe de sa borne max (de `ref` à b11) à sa borne min (b10_5 à b9) ; `rmajor` (min) n'est plus bloquée à partir de 11 T ; `dr_cs` (min) l'est à b9 (`resultats.csv`, colonne `bornes_atteintes`).

### 3. Température de l'hélium TF (série t*) : effet faible, et un échec à comprendre
| Config | T hélium (K) | R0 (m) | Pfus (MW) | Q | coût élec. (m$/kWh) | marge T du supraconducteur TF |
|---|---|---|---|---|---|---|
| t4_5 | 4,50 | 8,000 | 2057 | 11,42 | 553,8 | 0,325 |
| ref | 4,75 | 8,000 | 2064 | 11,36 | 555,2 | 0,118 |
| t5_5 | 5,50 | 8,000 | 2055 | 11,44 | 555,5 | 0,0017 |
| t6_0 | 6,00 | 8,000 | 2053 | 11,46 | 558,3 | 0,0013 |
| t6_5 | 6,50 | 8,000 | 2052 | 11,48 | 561,7 | 0,0001 |

- De 4,5 à 6,5 K, R0 reste à 8,000 m (borne basse, même limite que ci-dessus) ; Pfus varie de −0,25 % et le coût de l'électricité de +1,4 % (553,8 → 561,7). À partir de 5,75 K la marge en température du supraconducteur TF est saturée (< 0,001 : 0,0008 à t5_75, 0,0013 à t6_0, 0,0001 à t6_5). On peut donc faire fonctionner cette machine Nb3Sn jusqu'à 6,5 K sans perdre la faisabilité, au prix de ≈ 1,4 % sur le coût de l'électricité (mesuré à R0 bloqué : à confirmer avec R0 libre).
- **Échec des configurations en dessous de 4,5 K** : `t4_25`, `t4_0`, `t3_75` et `t3_5` s'arrêtent en `code_1` après 5 à 8 s, sans fichier de résultats. Une non-convergence de VMCON prendrait plusieurs dizaines de secondes (les configs voisines durent 8 à 145 s) : c'est **plausiblement une exception ou une erreur d'entrée, pas une impossibilité physique** (hypothèse : à vérifier). La campagne n'a gardé aucun message d'erreur (`campagne.py` n'enregistrait pas la console) : le moteur écrit désormais une colonne `erreur` dans `resultats.jsonl` pour les échecs. Continuation tentée : pas de 0,25 K depuis `t4_5` (faisable) ; échec dès le premier pas (`t4_25`). À reprendre avec des pas plus fins (0,1 K) et l'erreur capturée → unité A-05a3.

## Réponse à la question (provisoire)
1. À 400 MWe, la référence Nb3Sn n'exploite que **11,9 T** de champ crête ; le plafond de 14 T n'est pas un verrou. Le verrou est la tenue du conducteur Nb3Sn (densité de courant critique, quench, boîtier) et non le plafond du champ.
2. Sous 12 T de plafond, la machine grossit vite : R0 +20 % à 9 T (9,60 m contre 8,00 m).
3. La température de l'hélium TF n'est pas un levier de performance à cette référence : ±0,6 % sur Pfus et ≈ +1,4 % sur le coût de 4,5 à 6,5 K.
4. La mesure du gain d'un champ plus élevé reste à faire : R0 est bloqué sur sa borne basse (campagne 005, R0 libre) et le conducteur est du Nb3Sn (A-05a2, HTS).

## Suite
- Campagne 005 (R0 libre, plafond 12 → 20 T) : poussée.
- A-05a3 : échecs sous 4,5 K (pas fins, erreur capturée).
- A-06 : le « coût » n'est pas la figure de mérite ; prévoir R0 libre pour mesurer le prix des verrous.
