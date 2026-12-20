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

## Estimation à chiffrer (reprise 1 ; faite en reprise 2, ci-dessous)
Wilson est linéaire en βp thermique à profils et q fixés. Ordre de grandeur **[à vérifier]**, à
recalculer avec les colonnes de `049/resultats.csv` et les fractions d'α de
`calculs/a04c_arc_pfus_beta/bilan.txt` : à H98 1,8, fBS 0,645 pour βN total 2,668 ; si la part
thermique est ≈ 86 %, βN thermique ≈ 2,3, et ramené au βN thermique publié 2,59, la loi de Wilson
donnerait fBS ≈ 0,7 contre 0,63 publié. Termes à chiffrer : (a) βp thermique (géométrie : B_p moyen
sur la surface), (b) indices de profil (alphap, alphat, alphaj) et q0 de la base, (c) loi de Wilson
contre le calcul publié (Sorbom 2015 : fBS obtenu par un autre code, à lire dans la source TeX).

## Reprise 2 (2026-12-20) : chiffrage de la loi de Wilson
Script `wilson.py` (sortie `wilson.txt`) : appelle les fonctions statiques de PROCESS v3.4.2
(`PlasmaBootstrapCurrent.bootstrap_fraction_wilson`, `PlasmaGeom.plasma_angles_arcs`,
`plasma_poloidal_perimeter`), aucune simulation. Entrées : `049/resultats.jsonl` (Ip, q95, β total),
βN thermique de `a04c_arc_pfus_beta/bilan.txt`, et la base (alphan 0,38, alphat 0,93, q0 1,0,
alphaj 1,0 par défaut avec `i_alphaj` 0, `cboot` 1,0, Bp = μ0 Ip / périmètre car `i_plasma_current` 4).

1. **Contrôle** : Wilson à la main = fBS déduit de Pinj dans 049 (relation de `verif_049.py`) à
   **+0,95 % à +1,14 %** sur les 19 points (`a_h1_80` : 0,6522 contre 0,6450 ; `a_h2_10` : 0,7660 contre
   0,7578). L'écart constant d'environ 1 % vient de la relation de déduction (approchée), pas du modèle.
2. **Au β thermique publié** (βN 2,59, hypothèse : βN publié thermique et de même définition que PROCESS,
   comme dans A-04c) : Wilson donne **fBS 0,7386** (q95 5,6, Ip 7,77 MA) ou 0,7398 (q95 7,2, Ip 7,8 MA),
   soit **+17,2 % / +17,4 %** au-dessus de 0,63 publié.
3. **À Pfus 525 MW** (`a_h2_10`, fBS Wilson 0,7660, +21,6 % vs 0,63) : décomposition
   0,7660 / 0,63 = **1,172** (loi de Wilson et profils de la base, à β thermique publié) ×
   **1,037** (βp thermique 1,8242 contre 1,7588 : ⟨T⟩ plus haute pour atteindre 525 MW, A-04 relecture).
   Mêmes termes pour κ = κ95 (`k_h2_10`, 0,8636 : q95 6,645 et Bp 0,899 T plus faible → βp plus grand)
   et δ 0,6 (`t_h2_10`, 0,7939).
4. **Sensibilité** (à βp thermique fixé, `a_h1_80`) : alphaj 1,0 → 2,0 : −9,4 % ; alphan 0,38 → 0,50 :
   +2,3 % ; alphat 0,93 → 1,10 : −1,1 % ; q0 et q95 : ≤ 0,5 %. Pour retrouver 0,63 au point publié, il
   faudrait **alphaj 2,79** (profil de courant plus piqué), alors que la base garde le défaut 1,0
   (non publié dans Sorbom 2015).

## Conclusion (provisoire, reprise 2)
L'écart de fBS d'ARC à 525 MW (+21,6 % sur 0,63) est attribué à deux termes chiffrés : **×1,172** pour
la loi de Wilson avec le profil de courant par défaut (alphaj 1,0) au même β thermique que la publication,
et **×1,037** pour le β thermique plus élevé que demande PROCESS pour atteindre 525 MW. Le premier terme
est un choix de modèle de la base (profil de courant non publié ; le fBS publié vient d'un autre calcul,
méthode non relue ici **[à vérifier]** dans la source TeX d'arXiv:1409.3540). Conséquence pour Q :
à 525 MW, Pinj est sous-estimée parce que le bootstrap est surestimé ; un calage d'alphaj (≈ 2,8) ou
un autre modèle de bootstrap (`i_bootstrap_current` 4, Sauter) réduirait l'écart de Q de 049.
