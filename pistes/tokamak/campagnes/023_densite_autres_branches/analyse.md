# Analyse — campagne 023 : densité sous ×0,84 depuis deux autres branches (A-05c7)

> **Provisoire** (règle 3 de CLAUDE.md) : chaîne reproduite sur SPARC (±10 %, A-02), pas sur ITER (A-03 non validée). Toutes les valeurs viennent de `resultats.csv` / `resultats.jsonl` de cette campagne (et, pour la comparaison, de ceux de 016 et 022) ; les écarts en % sont calculés à partir de ces valeurs. Les marges sont les marges normalisées de la liste `contraintes` du jsonl.

## Résultat brut : 17 faisables sur 23
- Non faisables (6, tous `ifail` 5 en 8,2-12,6 s) : `a82_de84`, `a80_de84`, `a82_de86`, `b82_de84`, `b80_de84`, `b82_de86`. Chacun rend **exactement** le vecteur de son point de départ (R0 8,399930 / 8,338187 / 11,76059 / 11,13193 m identiques à `a84`, `a86`, `b84`, `b86`) avec la seule contrainte de densité violée (colonne `violees`).
- **Contrôles** : `p400` R0 7,926059 m, `p900` 9,426833 m, `p400_pd12` 7,828459 m = valeurs de 022 (7,92605 / 9,42683 / 7,82845 m).

## Les deux nouvelles branches s'arrêtent au même endroit

| Point | Pnet (MWe) | f_lim | R0 (m) | coût (m$/kWh) | Pinj (MW) | H | ⟨nₑ⟩ (10¹⁹ m⁻³) |
|---|---|---|---|---|---|---|---|
| `p400_pd12` | 400 | 1,0 (base) | 7,8285 | 555,94 | 199,99 | 1,1999 | 8,389 |
| `a95` | 400 | 0,95 | 8,0167 | 577,93 | 199,99 | 1,1999 | 8,076 |
| `a90` | 400 | 0,90 | 8,2235 | 530,82 | 75,06 | 1,1999 | 7,071 |
| `a84` | 400 | 0,84 | 8,3999 | 555,34 | 75,03 | 1,1999 | 6,840 |
| `p900` | 900 | 1,0 (base) | 9,4268 | 330,32 | 84,09 | 1,0956 | 7,729 |
| `b95` | 900 | 0,95 | 9,8989 | 359,91 | 76,51 | 1,0265 | 7,283 |
| `b90` | 900 | 0,90 | 10,4726 | 401,78 | 75,09 | 0,9528 | 6,832 |
| `b84` | 900 | 0,84 | 11,7606 | 490,44 | 75,0 | 0,8507 | 5,928 |

1. Branche a (400 MWe, PsepBt/qAR 12) : de `p400_pd12` à `a84`, R0 +7,30 % mais coût −0,11 % (bascule sur la branche à faible chauffage entre `a95` et `a90` : Pinj 199,99 → 75,06 MW, coût −8,15 %). `a84` est 1,92 % plus petit que `dnb084` (8,56428 m, 022), qui avait la limite de divertor à 10.
2. Branche b (900 MWe) : la densité coûte cher : R0 +24,76 %, coût +48,48 %, capital +51,98 % de `p900` à `b84`. Le confinement n'y est **pas** saturé (H 1,0956 → 0,8507, sous la borne 1,2) : à 900 MWe, c'est le rapport τα/τE (cendres d'hélium), actif dans les 17 points faisables (`verrous.md`), qui plafonne τE. Psep > PLH devient active à `b84` (colonne `actives`).
3. **Sous ×0,84, les deux branches échouent exactement comme `dnb084`** (016-022) : aucun pas, densité violée de −2,44 % (×0,82) et −5,00 % (×0,80), y compris depuis ×0,86. Le mur ne dépend donc ni de la puissance (400 / 900 MWe), ni de la limite de divertor (10 / 12), ni de la saturation de `hfact`, ni de `c_tf_turn` (à sa borne max sur la branche a, à sa borne min à `b84` : `bornes_atteintes`).

## Explication : le mur est imposé par l'hypothèse de piédestal du cas

La marge de la contrainte 81 (n₀ ≥ n_piédestal, `ineq_con081`) **ne dépend que de f_lim**, à 3,4e-10 près, sur les 20 points faisables de 016, 022 et 023 qui fixent f_lim (branches `dnb`, `a`, `b`) : 0,207447 (×0,95), 0,113579 (×0,90), 0,076033 (×0,88), 0,038486 (×0,86), **0,000939 (×0,84)**. Elle est linéaire en f_lim (résidu 1,7e-10) et s'annule en **f_lim = 0,83950**.

Mécanisme, lu dans le source de PROCESS v3.4.2 :
- avec `i_density_limit = 7` (Greenwald), la contrainte 5 porte sur la densité **linéique** `nd_plasma_electron_line` = ∫ n(ρ) dρ, pas sur la densité volumique ([constraints.py](https://raw.githubusercontent.com/ukaea/PROCESS/v3.4.2/process/core/solver/constraints.py), `constraint_equation_5` ; [plasma_profiles.py](https://raw.githubusercontent.com/ukaea/PROCESS/v3.4.2/process/models/physics/plasma_profiles.py)) ;
- avec `i_plasma_pedestal = 1`, la densité de piédestal vaut `f_nd_plasma_pedestal_greenwald` × n_GW, **défaut 0,85**, et `i_nd_plasma_pedestal_separatrix` vaut 1 par défaut ([physics_variables.py](https://raw.githubusercontent.com/ukaea/PROCESS/v3.4.2/process/data_structure/physics_variables.py)) ; aucun des deux n'est fixé dans `references/large_tokamak_IN.DAT`, qui fixe la séparatrice à 0,5 n_GW et le piédestal à ρ = 0,94 ;
- la contrainte 81 (`icc = 81` dans la base) impose n₀ ≥ n_piédestal.

Le profil le plus creux autorisé est donc plat jusqu'à ρ = 0,94 à 0,85 n_GW, puis linéaire jusqu'à 0,5 n_GW : n_line/n_GW ≥ 0,94 × 0,85 + 0,06 × (0,85 + 0,5)/2 = **0,8395**. Sous f_lim = 0,8395, les contraintes 5 et 81 sont incompatibles **quel que soit le reste du point**. Le zéro empirique (0,83950) coïncide avec ce seuil analytique à 8e-12 près : `verif_mur_piedestal.py` (dans ce dossier, `python -I verif_mur_piedestal.py`) refait ce calcul à partir des trois jsonl.

## Conclusions (provisoire)
- **La « limite de densité basse » cherchée depuis 016 n'est pas une limite physique du réacteur, mais une incompatibilité mathématique entre deux hypothèses d'entrée** : un piédestal fixé à 85 % de Greenwald et une limite de densité linéique sous 84 %. Les échecs de 016, 018, 020, 021, 022 et 023 sous ×0,84 sont des infaisabilités réelles du problème posé (pas des échecs de convergence) : la règle 4 est satisfaite par la démonstration analytique, et aucune continuation ne pouvait réussir.
- Les 5 hypothèses réfutées successivement (pas, `hfact`/`c_tf_turn`, redémarrage, deuxième contrainte, branche) l'étaient pour cette raison : aucune ne touche au profil de densité.
- Leçon de méthode : quand un mur ne bouge sous aucun relâchement, regarder les contraintes **actives à marge petite mais non nulle** (ici con081 à 9,4e-4 à ×0,84, `verrous.md` : « nₑ₀ > nₑ pedestal » saturée dans 2 configurations) et leur évolution avec le paramètre balayé.
- Question suivante (A-05c8, campagne 024) : quel est le prix de l'hypothèse de piédestal ? Avec f_ped 0,75 ou 0,65, le seuil prédit est 0,7425 ou 0,6455 ; la campagne 024 teste cette prédiction (points juste au-dessus et juste en dessous) et mesure R0 et coût le long des chaînes.
- Pas de désaccord avec une publication (c'est une propriété du cas d'entrée de PROCESS) : pas de PR (règle 9).
