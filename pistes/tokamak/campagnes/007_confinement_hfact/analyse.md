# Analyse — campagne 007 : facteur de confinement `hfact` (A-05b, version Nb3Sn, R0 libre)

> **Précision (2026-12-23, A-05i13)** : la limite de β qui arrête la série à `h1_5` n'est pas une limite de Troyon saisie : PROCESS v3.4.2 applique βN thermique ≤ 4 lᵢ = 3,6 (Wesson ; `i_beta_norm_max` 1 par défaut, la valeur 3,0 de la base est écrasée, voir `../058_figure7_levier_betaN/analyse.md` § 3). Marges et βN thermiques de cette campagne : `../../calculs/a05i13_audit_beta/audit_beta.txt`.

> **Provisoire** (règle 3 de CLAUDE.md) : la chaîne PROCESS a reproduit SPARC à ±10 % (A-02, `fiches/sparc_0D.md`) mais pas encore ITER (A-03), et la référence est un « grand tokamak » (R0 ≈ 8 m). Toutes les valeurs viennent de `resultats.csv` / `resultats.jsonl` de cette campagne. Coûts en dollars 1990 (modèle PROCESS) : seules les variations relatives ont un sens. `hfact` est le multiplicateur de la loi d'échelle de confinement (H98 dans les sorties).

## Question
Avec R0 libre (borne basse 5 m, figure de mérite = minimiser R0, 400 MWe nets, plafond de champ TF 12 T), combien vaut un meilleur (ou moins bon) confinement ? On varie la borne haute de `hfact` (`boundu(10)`) de 0,8 à 1,5 ; la référence est à 1,2.

## Résultat : 11 configurations, 7 faisables, 4 en échec (`code_1`)

| Config | borne `hfact` | `hfact` obtenu | R0 (m) | R0 vs ref | Pfus (MW) | Q | Ip (MA) | n_e (10¹⁹ m⁻³) | ⟨β⟩ | coût élec. (m$/kWh) | coût vs ref |
|---|---|---|---|---|---|---|---|---|---|---|---|
| h1_1 | 1,10 | 1,100 | 8,260 | +4,2 % | 2154 | 10,73 | 20,18 | 79,9 | 4,22 % | 594,4 | +5,2 % |
| ref | 1,20 | 1,200 | 7,926 | 0 | 2143 | 10,68 | 19,30 | 83,0 | 4,70 % | 565,1 | 0 |
| h1_25 | 1,25 | 1,250 | 7,773 | −1,9 % | 2138 | 10,66 | 18,93 | 84,6 | 4,94 % | 552,0 | −2,3 % |
| h1_3 | 1,30 | 1,300 | 7,637 | −3,6 % | 2134 | 10,65 | 18,60 | 86,1 | 5,17 % | 541,1 | −4,2 % |
| h1_35 | 1,35 | 1,350 | 7,521 | −5,1 % | 2131 | 10,63 | 18,32 | 87,5 | 5,42 % | 531,4 | −6,0 % |
| h1_4 | 1,40 | 1,400 | 7,412 | −6,5 % | 2128 | 10,62 | 18,08 | 88,9 | 5,66 % | 523,2 | −7,4 % |
| h1_5 | 1,50 | **1,472** | 7,269 | −8,3 % | 2124 | 10,60 | 17,78 | 90,9 | 6,00 % | 513,1 | −9,2 % |

En échec : `h1_15` (borne 1,15, départ `ref`), `h1_0` (1,0), `h0_9` (0,9), `h0_8` (0,8), toutes `code_1` en 4,8-4,9 s, sans solution ni message (colonne `erreur` absente du jsonl, `ifail` vide).

### 1. Un meilleur confinement rétrécit la machine, avec rendements décroissants
- De 1,2 à 1,4 (+0,2), R0 passe de 7,926 à 7,412 m (−6,5 %) et le coût de l'électricité de 565,1 à 523,2 m$/kWh (−7,4 %). De 1,1 à 1,2 (−0,1), R0 gagne 4,0 % (8,260 → 7,926 m) ; de 1,3 à 1,4, 2,9 % (7,637 → 7,412 m) : chaque 0,1 de H rapporte moins que le précédent.
- Pfus (2124 à 2154 MW) et Q (10,6 à 10,7) restent presque constants : la puissance nette de 400 MWe fixe la puissance de fusion, et la machine se contente de devenir plus petite et plus dense en puissance (le courant Ip baisse de 20,18 à 17,78 MA, la densité n_e monte de 79,9 à 90,9 ×10¹⁹ m⁻³, Te de 15,6 à 19,7 keV). B0 est quasi constant (5,17 à 5,20 T).

### 2. Ce qui prend le relais quand `hfact` cesse d'être la limite
- Jusqu'à 1,4, `hfact` est exactement sur sa borne (1,1000 ; 1,2000 ; 1,2500 … 1,4000, `bornes_atteintes` contient `hfact (max)`), avec les 12 mêmes contraintes saturées que la référence.
- Avec une borne à 1,5, `hfact` s'arrête à **1,4718** : la borne n'est plus atteinte (`hfact (max)` disparaît de `bornes_atteintes`) et la **limite de ⟨β⟩ devient saturée** (marge 0,0, ⟨β⟩ = 6,00 %), la 13ᵉ contrainte saturée (`verrous.md`). Les marges de β décroissent le long de la série : 0,214 (ref), 0,175, 0,136, 0,096, 0,056 (h1_4), puis 0 (h1_5). Au-delà de H ≈ 1,47, le gain viendrait de la limite de β, pas du confinement.
- `q95` (min 3) reste bloqué sur sa borne et la contrainte de densité (con005) saturée dans les 7 configurations faisables : ces deux limites ne bougent pas avec H.

### 3. Vers le bas : échecs de convergence, pas une impossibilité démontrée
- À `hfact` ≤ 1,15 seul `h1_1` converge. `h1_15` (départ `ref`, pas de 0,05) échoue en 4,8 s ; `h1_1` démarre ensuite à froid (départ non faisable) et converge (60,7 s) ; `h1_0`, parti de `h1_1`, échoue en 4,9 s, et les deux suivants, partis à froid, aussi.
- Une défaillance en moins de 5 s (contre 18 à 99 s pour les configurations faisables) ressemble à un plantage précoce ou à un point de départ inadapté, pas à une non-convergence de l'optimiseur : l'échec à 1,15 alors que 1,1 est faisable le montre. **Aucune conclusion d'infaisabilité** (règle 4) : à relancer par petits pas depuis `h1_1` (unité A-05b2).

## Réponse (provisoire)
1. À 400 MWe, avec R0 libre : monter la borne de `hfact` de 1,2 à 1,4 réduit R0 de 6,5 % (7,926 → 7,412 m) et le coût de l'électricité de 7,4 % ; ramener `hfact` à 1,1 augmente R0 de 4,2 % et le coût de 5,2 %.
2. L'effet décroît (≈ −4,0 % de R0 par +0,1 autour de 1,15, ≈ −2,9 % autour de 1,35), puis la limite de ⟨β⟩ (6,0 %) arrête la série à `hfact` = 1,47 (R0 = 7,269 m, −8,3 %).
3. Le confinement est donc un levier du même ordre que le plafond de champ vers le bas (campagne 005 : +9,9 % de R0 à 10 T) et bien supérieur au plafond de champ vers le haut (−0,08 %), mais valable seulement si l'hypothèse H98 > 1,2 est réalisable : ce n'est pas une prédiction physique.

## Limites
- Les points sont des optima locaux de VMCON par continuation depuis `ref` ; aucun n'a été comparé à un départ à froid (sauf `h1_1`, démarré à froid, qui s'aligne sur la tendance : coût 594,4, R0 8,260 m).
- La limite de β est celle de la référence (Troyon) ; sa valeur (6,0 %) est lue dans la solution, pas dans une source : non sourcée à ce stade.
- La cause des 4 échecs n'est pas capturée (campagne 007 antérieure à la colonne `erreur` dans ce cas, `ifail` vide).

## Suite
- A-05b2 : relancer le bas de plage (1,15 à 0,8) par petits pas depuis `ref` et en démarrage à froid (campagne 008).
- A-06 : comparer ce levier aux autres (prix des verrous).
