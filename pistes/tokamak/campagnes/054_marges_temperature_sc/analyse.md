# Analyse — campagne 054 : marges en température des supraconducteurs (A-05a8)

**Statut : provisoire** (chaîne PROCESS v3.4.2, références A-02 à A-04 en attente de l'avis d'Antoine, règle 3). *Note S-03 (2026-12-25)* : les références sont VALIDE ; les tendances relatives ne sont plus provisoires au titre de la règle 3 ; les valeurs absolues qui dépendent du confinement le restent (cas (a) de S-03, `DESK.md`).
Tous les chiffres viennent de `resultats.csv` / `resultats.jsonl` et sont recalculés par `verif_054.py`
(sortie : `verif_054.txt`). Base `references/large_tokamak_rr10_IN.DAT` (Nb3Sn), objectif R0.

## Question
En 051 et 053, la marge en température du supraconducteur TF (contrainte c36) et celle du solénoïde
central (c60) étaient saturées partout à 1,5 K. Avec `tmargmin = 0` et les deux marges saisies
séparément (1,5 → 0,75 K), commandent-elles R0 et le champ crête B_pk ? B_pk dépasse-t-il 12 T ?

## Validité de la campagne
- 25/25 configurations faisables, `ifail` 1.
- Contrôles à 1,5 K : `ctl` 8,162016 m (053 : 8,162017, −0,0000 %), `t150` 7,960095 m (−0,0018 %),
  `q25` 7,610461 m (−0,0022 %). Le basculement `tmargmin = 1.5` → marges saisies est neutre.
- Indépendance au chemin : `mb_075_dir` = `mb_075` (écart de R0 0,00e+00 %), `qb_075_dir` = `qb_075` à +0,0015 %.
- Sur toutes les configurations, seules les bornes `hfact` (max) et `q95` (min) sont atteintes.

## Résultats

### 1. Marge du CS seule (chaîne `cs`, depuis `ctl`)
| config | marge CS min (K) | R0 (m) | ΔR0 | B_pk (T) | Δcoût | c60 |
|---|---|---|---|---|---|---|
| `ctl` | 1,5 | 8,1620 | — | 11,3343 | — | 1,4e-9 (saturée) |
| `cs_135` | 1,35 | 8,1548 | −0,089 % | 11,3477 | −0,078 % | 1,8e-10 (saturée) |
| `cs_120` | 1,2 | 8,1543 | −0,095 % | 11,3478 | −0,096 % | 0,116 |
| `cs_105` | 1,05 | 8,1543 | −0,095 % | 11,3478 | −0,096 % | 0,276 |
| `cs_075` | 0,75 | 8,1543 | −0,095 % | 11,3478 | −0,096 % | 0,786 |

La marge du CS n'agit que jusqu'à **1,339 K** (marge réelle reconstruite = min × (1 + c60), identique
sur `cs_120`, `cs_105`, `cs_075`). En dessous, c60 se libère : le solénoïde est tenu par sa limite de
Tresca (c72, 6,8e-11 sur `cs_075`) et sa limite de densité de courant (« CS coil BOP current density
limit », active sur `cs_075`). Prix total de la marge du CS sur cette branche : **R0 −0,095 %**.

### 2. Marge du TF seule (chaîne `tf`, depuis `ctl`)
c36 reste saturée à chaque pas (≤ 1,8e-7), mais l'effet est minime : `tf_075` (0,75 K) R0 8,1574 m,
**−0,057 %**, coût −0,218 %, B_pk 11,3408 T. Le paquet de bobinage s'amincit (`dr_tf_wp` 0,2854 → 0,2808 m)
sans que B_pk monte. La marge TF est active mais a un « prix » presque nul : la bobine est tenue par
la tension de décharge, la densité de courant au point chaud et la contrainte du conduit (toutes
saturées sur les 25 configurations, `verrous.md`).

### 3. Les deux ensemble, sur trois branches
| chaîne (contrôle) | R0 à 0,75 K | ΔR0 | Δcoût | B_pk à 0,75 K | marge CS réelle à 0,75 K |
|---|---|---|---|---|---|
| `mb` (`ctl`, 8,1620 m) | 8,1496 m | −0,152 % | −0,316 % | 11,3543 T | 1,339 K (c60 libre dès 1,2 K) |
| `tb` (`t150`, 7,9601 m) | 7,9149 m | −0,568 % | −0,610 % | 11,8248 T | 0,934 K (c60 libre à 0,75 K) |
| `qb` (`q25`, 7,6105 m) | 7,5634 m | −0,618 % | −0,592 % | 11,3690 T | 0,905 K (c60 libre à 0,75 K) |

Quand la Tresca du CS est relâchée (×1,5, branches `tb` et `qb`), la marge du CS reste active plus
loin (jusqu'à ≈ 0,9 K) et rapporte davantage, mais toujours moins de 0,62 % de R0. Le meilleur point de
la campagne, `qb_075` (R0 7,5634 m, −7,33 % vs `ctl`), reste sur la branche à 200 MW d'injection
(Pinj 199,99 MW sur les 6 configurations `q25`/`qb`), avec un coût +1,99 % au-dessus de `ctl`.

### 4. Champ crête
**B_pk maximal de la campagne : 11,8248 T (`tb_075`)**, sous 12 T. Le plafond de 14 T n'est jamais
approché.

## Réponse (provisoire)
- Les marges en température **ne commandent ni R0 ni B_pk** de façon notable : prix total ≤ 0,62 % de
  R0 et ≤ 0,61 % de coût pour une division par deux des deux marges (1,5 → 0,75 K).
- La marge du CS se libère vers 1,34 K sur la branche de référence (relais : Tresca et densité de
  courant du CS) ; la marge du TF reste active jusqu'à 0,75 K mais ne vaut que −0,057 % de R0.
- B_pk reste sous 12 T (au plus 11,825 T). Comme prévu par l'unité, **la ligne « champ TF » est close
  pour le Nb3Sn sur cette base** : sur 050-054, aucune limite de la bobine TF, du solénoïde, de q95 ou
  des marges en température ne fait monter le champ crête vers 14 T. Ce qui fait baisser R0, ce sont
  le plasma (q95) et la Tresca du solénoïde (053), pas le champ.

## Anomalies notées
- `tf_135` et `mb_105` basculent à Pinj 76,1 MW (contre 75,1) : coût +0,062 % pour `tf_135` alors que
  R0 baisse de 0,006 %. L'objectif est R0, le coût n'a pas à être monotone ; effet ≤ 0,2 %.
- `tf_135` (697,7 s) et `mb_105` (694,9 s) sont les plus longs : convergence plus difficile au même
  endroit.
- Quelques marges c36 très légèrement négatives sur la branche `qb` (−4,8e-9 au plus), dans la tolérance.

## Suite
Rien à relancer sur la ligne « champ TF ». Le levier restant pour le champ serait un autre
supraconducteur (REBCO), qui ne tourne pas dans la formulation PROCESS actuelle (A-05a2).
