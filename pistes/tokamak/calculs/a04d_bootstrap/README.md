# A-04d — Bootstrap d'ARC dans PROCESS : quel β ? (reprise 1, 2026-12-19)

> Provisoire. Lecture du code de PROCESS v3.4.2 installé par `scripts/setup.sh process`
> (paquet `process`, chemins relatifs à `site-packages/process/`). Aucun calcul PROCESS lancé.

## Question
049 déduit fBS 0,74-0,86 à Pfus 525 MW (publié 0,63, Sorbom 2015, tableau 1) et 0,645 à H98 1,8
(`campagnes/049_arc_calage_h98/analyse.md`, `verif_049.txt`). A-04c a montré que le `betaN` de
PROCESS compte 14,0-17,1 % de pression d'α rapides. Hypothèse de A-04d : le bootstrap utilise ce β total.

## Ce que dit le code
1. La base ARC choisit `i_bootstrap_current = 3` (`references/arc_IN.DAT`, ligne 294), soit la loi
   de Wilson (`models/physics/bootstrap_current.py`, énumération `WILSON = (3, "Wilson scaling")`).
2. La loi de Wilson reçoit `betpth = beta_thermal_poloidal_vol_avg`, avec le commentaire
   « Wilson scaling uses thermal poloidal beta, not total » (même fichier, `run()`), multipliée par `cboot`.
3. `beta_thermal_vol_avg = beta_total_vol_avg − beta_fast_alpha − beta_beam` et
   `beta_thermal_poloidal_vol_avg = beta_thermal_vol_avg × (b_plasma_total / b_plasma_surface_poloidal_average)²`
   (`models/physics/physics.py`, méthode `run()` de la classe du β).
4. `beta_fast_alpha` est calculé **après** le bootstrap dans `Physics.run()` (le bootstrap est appelé
   plus haut que `fast_alpha_beta`). Mais `Caller.call_models` (`core/caller.py`) réévalue les modèles
   jusqu'à ce que l'objectif et les contraintes soient idempotents (jusqu'à 10 fois) : à la solution,
   le β des α rapides utilisé par le bootstrap est celui de la même évaluation.

## Conclusion (provisoire)
**Hypothèse réfutée** : le bootstrap d'ARC dans PROCESS utilise le β poloïdal **thermique** (α rapides
et faisceaux retirés). L'écart de fBS n'est donc pas un artefact de définition de β.

## Estimation à chiffrer (prochaine exécution)
Wilson est linéaire en βp thermique à profils et q fixés. Ordre de grandeur **[à vérifier]**, à
recalculer avec les colonnes de `049/resultats.csv` et les fractions d'α de
`calculs/a04c_arc_pfus_beta/bilan.txt` : à H98 1,8, fBS 0,645 pour βN total 2,668 ; si la part
thermique est ≈ 86 %, βN thermique ≈ 2,3, et ramené au βN thermique publié 2,59, la loi de Wilson
donnerait fBS ≈ 0,7 contre 0,63 publié. Termes à chiffrer : (a) βp thermique (géométrie : B_p moyen
sur la surface), (b) indices de profil (alphap, alphat, alphaj) et q0 de la base, (c) loi de Wilson
contre le calcul publié (Sorbom 2015 : fBS obtenu par un autre code, à lire dans la source TeX).
