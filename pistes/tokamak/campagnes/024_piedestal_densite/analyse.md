# Analyse — campagne 024 : prix de l'hypothèse de piédestal (A-05c8)

> **Provisoire** (règle 3 de CLAUDE.md) : chaîne reproduite sur SPARC (±10 %, A-02), pas sur ITER (A-03 non validée). Toutes les valeurs viennent de `resultats.csv` / `resultats.jsonl` de cette campagne ; les écarts en % sont calculés à partir de ces valeurs. f_ped = `f_nd_plasma_pedestal_greenwald`, f_lim = `f_nd_plasma_electron_limit_max`. Vérification numérique : `python -I verif_seuil_piedestal.py` (dans ce dossier).

## Résultat brut : 16 faisables sur 24
- Non faisables : `fp75_074` (`ifail` 5, seule la densité violée de −1,35 %, vecteur identique à `fp75_075`) ; `fp65_072_de84`, `fp65_072`, `fp65_068`, `fp65_066`, `fp65_064` (`ifail` 5) ; `ref_fp65` et `fp65_076` (**timeout** à 900 s, aucun résultat).
- **Contrôle** : `dnb084` R0 8,564286 m = 022 (8,56428 m).

## 1. La prédiction de seuil est confirmée à f_ped 0,75

| Point | f_lim | marge con081 | R0 (m) | coût (m$/kWh) | capital (M$1990) |
|---|---|---|---|---|---|
| `fp75_084` | 0,84 | 0,20745 | 8,5575 | 570,7 | 11 250 |
| `fp75_080` | 0,80 | 0,12234 | 8,6974 | 592,8 | 11 680 |
| `fp75_078` | 0,78 | 0,07979 | 8,7830 | 606,6 | 11 950 |
| `fp75_076` | 0,76 | 0,03723 | 8,8744 | 621,5 | 12 240 |
| `fp75_075` | 0,75 | 0,01596 | 8,9239 | 629,9 | 12 400 |
| `fp75_074` | 0,74 | — (infaisable) | — | — | — |

- La marge de la contrainte 81 est linéaire en f_lim (résidu 1,8e-10) et s'annule en **f_lim = 0,74250**, pour un seuil analytique 0,94 × 0,75 + 0,06 × (0,75 + 0,5)/2 = **0,7425** (écart +4e-11). `fp75_075` faisable, `fp75_074` infaisable : exactement ce qui était prédit.
- À f_ped 0,65, les deux seuls points faisables (`fp65_084`, `fp65_080`, marges 0,47750 et 0,37930) donnent un zéro extrapolé en 0,64550 = seuil analytique 0,6455 (deux points seulement : indicatif).
- À f_ped 0,85 (chaîne `dnb`), zéro en 0,83950 comme dans 023.

## 2. À limite de densité égale, le piédestal ne coûte presque rien
R0 à f_lim égal, f_ped variable (colonne `R0_m`) :
- f_lim 1,0 (base) : `ref_fp75` 7,9028 / `ref` 7,9261 / `ref_fp95` 7,9365 m (écart 0,43 %) ;
- f_lim 0,84 : `fp65_084` 8,5525 / `fp75_084` 8,5575 / `dnb084` 8,5643 m (0,14 %) ;
- f_lim 0,80 : `fp65_080` 8,6968 / `fp75_080` 8,6974 m (0,01 %).

L'hypothèse de piédestal **n'est donc pas un facteur de coût** tant qu'elle ne rend pas le problème infaisable : elle fixe seulement un **plancher** de densité (f_lim ≥ 0,97 f_ped + 0,015 avec ce profil). Ce qui coûte, c'est la limite de densité elle-même : de `ref` (f_lim 1,0) à `fp75_075` (0,75), R0 +12,59 %, capital +11,0 % (11 170 → 12 400 M$1990), coût de l'électricité +11,5 % (565,1 → 629,9).

Note : entre ×0,95 et ×0,86 la chaîne `dnb` reste sur la branche à fort chauffage (Pinj 200 MW, Q ≈ 10,8, coût 587-643), puis bascule à ×0,84 sur la branche Pinj ≈ 75 MW (Q 21,55, coût 571,1). Le coût de `dnb086` (642,8) est donc un optimum local, pas le prix de ×0,86 (même bascule que la branche a de 023).

## 3. f_ped 0,65 sous ×0,80 : la chaîne bute sur la borne R0 ≤ 9 m, pas sur le piédestal
- `fp65_072_de84` : R0 = 9,000 m, `rmajor (max)` atteinte (borne `boundu(3) = 9.0` de `references/large_tokamak_IN.DAT`), violations Pnet −5,82 %, PsepBt/qAR −10,93 % ; la contrainte de densité est satisfaite (marge +3,9e-10) et con081 a une marge de +0,183 : le piédestal n'est pas en cause.
- `fp75_075` est déjà à R0 8,9239 m, signalé « proche de `rmajor (max)` » dans `bornes_atteintes`. Pente R0(f_lim) entre `fp75_080` et `fp75_075` : −4,53 m par unité de f_lim, soit R0 = 9 m vers f_lim ≈ 0,733 (extrapolation linéaire, à vérifier par 025).
- `fp65_076` (pas de 0,04 depuis `fp65_080`) et `ref_fp65` (saut f_ped 0,85 → 0,65 à densité de base) : timeout. Les points suivants ont démarré à froid et n'informent pas (R0 8,86-9,0 m, violations Pnet −71 à −79 %).

**La prédiction 0,6455 n'est donc ni confirmée ni réfutée** : échec de convergence et borne de taille, pas impossibilité (règle 4). Campagne **025** : borne R0 relevée à 12 m, chaîne f_ped 0,85 → 0,75 → 0,70 → 0,65 puis f_lim par pas de 0,02 jusqu'à 0,64, et continuation ref → ref_fp65 par pas de 0,05.

## Ce que dit la littérature sur n_ped/n_GW
Non établi ici. Des bases JET / ASDEX Upgrade ordonnent la densité de haut de piédestal par la fraction de Greenwald ([Frassinetti et al., version auteur](https://iris.polito.it/bitstream/11583/2986781/1/66484_frassinetti_nf_v9.pdf) ; [EPS 2021, AUG/JET/TCV](https://lac913.epfl.ch/epsppd3/2021/pdf/P4.1038.pdf)), et la limite de densité en mode H est reliée à la densité de séparatrice ([Eich et al., OSTI](https://www.osti.gov/servlets/purl/1473625)). Les valeurs typiques de n_ped/n_GW n'ont pas été relevées dans ces textes : **[à vérifier]** ; à lire avant de choisir f_ped pour A-06.

## Conclusions (provisoire)
- Le modèle de 023 est confirmé quantitativement : le plancher de densité vaut ρ_ped f_ped + (1 − ρ_ped)(f_ped + f_sep)/2, vérifié à f_ped 0,85 et 0,75 (zéros 0,83950 et 0,74250, écarts < 1e-10).
- Le prix de l'hypothèse de piédestal à densité fixée est ≤ 0,43 % sur R0 : elle ne change pas la machine, elle borne seulement l'espace exploré. Pour la cartographie des verrous (A-06), f_ped doit être choisi d'après la littérature, mais son effet direct est négligeable.
- Pas de désaccord avec une publication (propriété du cas d'entrée), rien de surprenant au sens de la règle 9 : pas de PR.
