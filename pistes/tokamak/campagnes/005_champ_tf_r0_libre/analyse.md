# Analyse — campagne 005 : champ crête TF avec R0 libre (A-05a, version Nb3Sn)

> **Provisoire** (règle 3 de CLAUDE.md) : la chaîne PROCESS a reproduit SPARC à ±10 % (A-02, `fiches/sparc_0D.md`) mais pas encore ITER (A-03), et la référence est un « grand tokamak » (R0 ≈ 8 m). Toutes les valeurs viennent de `resultats.csv` / `resultats.jsonl` de cette campagne. Le champ crête `B_pk` est **dérivé** : `B_pk = plafond × (1 − marge de la contrainte 25)`. Coûts en dollars 1990 (modèle PROCESS) : seules les variations relatives ont un sens.

## Question
Avec la borne basse de R0 abaissée à 5 m (R0 libre, figure de mérite = minimiser R0, 400 MWe nets), de combien la machine rétrécit-elle quand le plafond `b_tf_inboard_max` passe de 14 à 20 T, et quelle contrainte l'arrête ? Série descendante (12 → 10 T) pour comparer à 003.

## Résultat : 11 configurations, 11 faisables, aucune erreur

| Config | plafond (T) | B_pk (T) | R0 (m) | B0 (T) | Pfus (MW) | Q | investissement (M$) | coût élec. (m$/kWh) |
|---|---|---|---|---|---|---|---|---|
| ref | 14 | 12,24 | 7,926 | 5,173 | 2143 | 10,68 | 11 168 | 565,1 |
| b15 | 15 | 12,21 | 7,920 | 5,176 | 2143 | 10,68 | 11 149 | 564,2 |
| b16 à b20 | 16 à 20 | 12,21 | 7,920 | 5,176 | 2143 | 10,68 | 11 149 | 564,2 |
| b12 | 12 | 12,00 | 7,960 | 5,102 | 2072 | 11,28 | 11 010 | 557,2 |
| b11_5 | 11,5 | 11,50 | 8,056 | 4,921 | 1891 | 13,44 | 10 685 | 541,0 |
| b11 | 11 | 11,00 | 8,130 | 4,732 | 1666 | 19,02 | 10 235 | 518,6 |
| b10_5 | 10,5 | 10,50 | 8,390 | 4,587 | 1606 | 21,19 | 10 393 | 526,3 |
| b10 | 10 | 10,00 | 8,748 | 4,462 | 1612 | 21,28 | 10 833 | 538,3 |

### 1. Relâcher le plafond ne rétrécit presque pas la machine
- De 14 à 20 T de plafond, R0 passe de 7,926 à 7,920 m (−0,08 %) et ne bouge plus de 15 à 20 T (les cinq configurations b15, b16, b17, b18, b20 donnent R0 = 7,9195 m, Pfus 2142,68 MW, à 10⁻⁷ près). Même par rapport à un plafond de 12 T (R0 = 7,960 m), le gain maximal est de −0,5 %.
- Le plateau est atteint dès 15 T : la machine n'utilise que **12,21 T de champ crête**, quel que soit le plafond au-dessus. La contrainte « TF peak toroidal field » n'est plus saturée (marge 0,19 à 15 T, 0,39 à 20 T) : ce n'est pas elle qui arrête.
- **Ce qui arrête** (`resultats.jsonl`, marges ≈ 0 à b15-b20) : la densité de courant critique du supraconducteur (con033), la tension de décharge du quench (con034), la densité de courant au point chaud (con035), la contrainte du boîtier TF (con031). S'y ajoutent les variables bloquées sur leur borne : `c_tf_turn` à sa borne max 90 kA, `dx_tf_turn_steel` à sa borne min 8 mm (`bornes_atteintes`). Le conducteur reste du Nb3Sn et ces bornes sont des choix de la référence : **le résultat teste le modèle Nb3Sn et les bornes de la référence, pas une limite du champ**.
- R0 ne descend pas non plus parce que, même à champ libre, la physique et le chauffage limitent : saturées à b20 la limite de densité (con005), τα/τE (con062), PsepBt/qAR (con068), la puissance injectée max 200 MW (con030, `p_hcd_injected_max`), avec `q95` (min 3) et `hfact` (max 1,2) bloquées. Le plafond TF n'est donc qu'un des verrous parmi d'autres ; en lever un seul ne donne que 0,1 à 0,5 %.

### 2. Au-dessous de 12 T le plafond redevient le verrou
- R0 passe de 7,960 m (12 T) à 8,748 m (10 T) : +9,9 % ; Pfus de 2072 à 1612 MW. La contrainte TF peak field est saturée de b12 à b10 (marge ≈ 10⁻¹⁰ à 10⁻¹¹).
- Pour 11 T et moins, les résultats recoupent la campagne 003 (R0 identiques, ex. b11 : 8,130 m, Pfus 1666 MW, dans les deux campagnes) : ces points n'étaient pas bloqués par `boundl(3)`. Les écarts n'apparaissent qu'à 12 T (R0 = 7,960 m contre 8,000 m en 003, qui était sur la borne).
- Coût de l'électricité : minimum à 11 T (518,6 m$/kWh, −6,9 % par rapport à `ref` à 565,1), comme en 003 (même hypothèse non testée : la figure de mérite est R0 et non le coût ; PROCESS trouve à 11 T une machine à Pfus plus faible et Q plus élevé). Plus le champ est élevé au-dessus de 11 T, plus R0 diminue peu et plus le coût augmente (557,2 à 12 T, 564,2 à 15 T et au-delà).

## Réponse (provisoire)
1. À 400 MWe, avec R0 libre, relâcher le plafond de champ crête de 14 à 20 T fait gagner **0,08 % sur R0** (7,926 → 7,920 m) et rien au-delà de 15 T : le plafond n'est pas le verrou de cette référence Nb3Sn. Le verrou est la tenue du conducteur (courant critique, quench, boîtier), puis la physique (densité, τα/τE, q95, H).
2. En revanche, **plafonner le champ à 10 T coûte +9,9 % de R0** : le champ compte vers le bas, mais il sature vers le haut.
3. Pas de conclusion sur le HTS : ce résultat ne dit pas ce que gagnerait un conducteur REBCO (A-05a2).

## Limites
- Les 5 configurations à plafond ≥ 15 T sont identiques à 10⁻⁷ près : une seule solution, pas cinq mesures indépendantes. Un optimiseur local (VMCON) peut avoir trouvé un optimum local ; la continuation depuis `ref` n'a pas été comparée à un départ à froid.
- `c_tf_turn` (65 000 à 90 000 A) et `dx_tf_turn_steel` (8 mm) sont des bornes de la référence : leur effet sur le plateau à 12,21 T n'est pas testé (voir A-05a4).

## Suite
- A-05a4 : relâcher la borne max de `c_tf_turn` et la borne min de `dx_tf_turn_steel` pour voir si le plateau à 12,2 T bouge (le verrou est-il le conducteur ou ses bornes ?).
- A-06 : le coût n'est pas la figure de mérite ; mesurer le prix des verrous avec R0 libre.
