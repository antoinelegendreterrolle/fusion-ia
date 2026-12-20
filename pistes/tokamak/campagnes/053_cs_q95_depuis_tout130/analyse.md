# Analyse — campagne 053 : solénoïde central puis q95 depuis 051/tout_130 (A-05a7, Nb3Sn, base rr 1,0)

> **Provisoire** (règle 3 de CLAUDE.md). Toutes les valeurs viennent de `resultats.csv` / `resultats.jsonl`
> de cette campagne ; elles sont recalculées par `verif_053.py` (sortie `verif_053.txt`). Figure de mérite
> de la base : R0 minimal (`i_figure_merit = 1`).
> Question : depuis `051/tout_130` (quatre limites de bobine TF à +30 %, B_pk 11,335 T), relâcher les deux
> contraintes du solénoïde central saturées partout en 051 (c72 Tresca, c60 marge en température du CS),
> puis la borne basse de q95 (3,0 → 2,5) : le champ crête TF monte-t-il vers 14 T, et combien de R0 cela rend-il ?

## 1. Résultat brut : 24 faisables sur 24
Contrôle : `ctl` R0 8,162017 m contre 8,162054 m pour `051/tout_130` (−0,00046 %). Départ parallèle
`csq2_5_dir` = `csq2_5` à +0,0213 % de R0.

| série | R0 (m) | ΔR0 vs ctl | B_pk (T) | Ip (MA) | Pinj (MW) | coût (m$/kWh) | Δcoût |
|---|---|---|---|---|---|---|---|
| `ctl` | 8,1620 | — | 11,334 | 18,91 | 75,1 | 525,34 | — |
| Tresca ×1,5 (`c72_150`) | 7,9602 | −2,472 % | 11,738 | 18,83 | 75,1 | 519,83 | −1,049 % |
| marge CS 0,75 K (`c60_150`) | 8,1620 | −1e-6 % | 11,334 | 18,91 | 75,1 | 525,34 | 0 |
| les deux (`cs_150`) | 7,9602 | −2,472 % | 11,738 | 18,83 | 75,1 | 519,83 | −1,049 % |
| q95 ≥ 2,7 (`q2_7`) | 8,0579 | −1,276 % | 10,385 | 18,91 | 75,3 | 506,12 | −3,659 % |
| q95 ≥ 2,5 (`q2_5`) | 7,7849 | −4,620 % | 10,952 | 20,39 | 200,0 | 544,04 | +3,559 % |
| CS + q95 ≥ 2,8 (`csq2_8`) | 7,8799 | −3,456 % | 11,103 | 18,81 | 75,1 | 506,41 | −3,604 % |
| CS + q95 ≥ 2,5 (`csq2_5`) | 7,6106 | −6,756 % | 11,283 | 20,26 | 200,0 | 539,01 | +2,601 % |

**Champ crête maximal de la campagne : 11,995 T (`csq2_7`).** La contrainte 25 (plafond 20 T) garde une
marge ≥ 0,400 partout. Les 11 contraintes saturées de 051 le restent dans les 24 configurations (`verrous.md`).

## 2. Lecture
1. **La chaîne « marge en température du CS » n'a rien testé (défaut de campagne, pas de physique).**
   `c60_110` à `c60_150` redonnent `ctl` à 1e-6 % près, et `cs_*` = `c72_*` au bit près, alors que c60 reste
   saturée (marge ≤ 2e-9). Cause lue dans PROCESS v3.4.2 (`process/core/init.py`, contrôle « temperature
   margins are not overdetermined ») : si `tmargmin` > 1e-4, il remplace `temp_tf_superconductor_margin_min`
   **et** `temp_cs_superconductor_margin_min`, et la valeur saisie est ignorée. La base
   `references/large_tokamak_rr10_IN.DAT` contient `tmargmin = 1.5`. La marge du CS reste donc à 1,5 K dans
   toute la campagne. Seule 053 a saisi ces variables (aucune autre `campagne.json` ne les contient).
   → unité A-05a8 : refaire la marge du CS avec `tmargmin = 0` et les deux marges saisies séparément.
2. **Tresca du CS : levier modéré et continu.** ×1,1 → R0 −0,898 % ; ×1,5 → −2,472 %, coût −1,049 %. Le CS
   s'épaissit (`dr_cs` 0,508 → 0,611 m) mais avec moins d'acier (fraction 0,774 → 0,512) ; l'alésage baisse
   (`dr_bore` 2,482 → 2,219 m). c72 reste saturée à chaque pas : la Tresca commande encore à ×1,5.
   B_pk monte de 11,334 à 11,738 T seulement.
3. **q95 : deux branches de solution.** Sur la branche de `ctl` (Ip ≈ 18,9 MA, fraction non inductive 0,33,
   Pinj 75 MW), baisser q95 fait **baisser** B0 et B_pk (`q2_7` : B0 4,487 T, B_pk 10,385 T) : à q95 imposé
   plus bas, le solveur réduit le champ plutôt que d'augmenter le courant ; R0 −1,276 %, coût −3,659 %.
   Entre 2,7 et 2,6 (CS de base) ou 2,8 et 2,7 (CS relâché), la continuation saute sur une autre branche :
   Ip ≈ 20,3-20,4 MA, fraction non inductive 0,61, Pinj sur sa borne 200 MW (contrainte « Pinj upper limit »
   active, 6 configurations), Pfus ≈ 2170 MW contre ≈ 1650 MW. R0 y est plus petit (−4,0 à −6,8 %), mais le
   coût monte (+2,6 à +5,8 %). Les R0 ne sont donc pas monotones en q95 d'une branche à l'autre : ce sont des
   optima locaux, et l'autre branche à q95 2,7-2,9 n'a pas été cherchée.
4. **Meilleur R0 : 7,6106 m (`csq2_5`, −6,756 %)**, confirmé par le départ parallèle (+0,0213 %), à
   B_pk 11,283 T. Le gain vient du plasma (q95, courant, chauffage) et de la Tresca, pas du champ.

## 3. Réponse à la question (provisoire)
- **Non, le champ crête ne monte pas vers 14 T** : au plus 11,995 T, et il baisse quand q95 baisse sur une même
  branche. Le relâchement Tresca ×1,5 ne le pousse que de +0,40 T.
- **R0 rendu** : −2,47 % (Tresca ×1,5), −4,62 % (q95 2,5 seul), −6,76 % (les deux), au prix de +2,6 % de coût
  sur la branche à fort chauffage.
- **La ligne « champ TF » n'est pas encore close** : la marge en température du CS (et celle du TF, c36,
  saturée partout et fixée par le même `tmargmin`) n'a jamais été relâchée. A-05a8 le fera ; si B_pk reste
  sous 12 T, la ligne sera close pour le Nb3Sn sur cette base.

## 4. Pas de PR
Résultat attendu (cohérent avec 050/051 : le plateau de champ est d'ingénierie et de plasma). Le défaut de
`tmargmin` est un défaut de campagne, noté au CIMETIÈRE.
