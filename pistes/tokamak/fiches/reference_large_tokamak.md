# Fiche — le cas de référence « large tokamak » de PROCESS

> **Statut : provisoire.** Chaîne PROCESS non encore validée sur une machine publiée (A-02 à A-04).
> Rédigée par l'unité A-01 le 2026-12-02. Les chiffres viennent de
> `pistes/tokamak/campagnes/001_continuation_puissance/resultats.csv` et `resultats.jsonl`
> (configurations `p400` à `p700`) et de `pistes/tokamak/references/large_tokamak_IN.DAT`.
> Les définitions des contraintes viennent du code PROCESS v3.4.2 (fichier `constraints.py`,
> [source](https://raw.githubusercontent.com/ukaea/PROCESS/v3.4.2/process/core/solver/constraints.py))
> et de la [documentation PROCESS](https://ukaea.github.io/PROCESS/). Toute explication physique que
> ces sources ne donnent pas est marquée **[à vérifier]** (voir la fin).

## Le point de départ
Machine à l'aspect A = 3, R0 = 8,00 m, B0 = 5,08 T, Pfus = 2064 MW, Q = 11,4, 400 MWe nets
(`p400`, `resultats.csv`). PROCESS cherche R0 minimal (fonction objectif du cas) en variant des
variables d'itération (les « boutons »), sous contraintes d'égalité (cohérence) et d'inégalité (limites).
Une contrainte est *saturée* quand sa marge normalisée est < 0,001 : le dimensionnement s'appuie dessus.

## Les 12 contraintes saturées ou proches (campagne 001)
Marges de `p400` ; « saturée » partout ailleurs sauf mention (`verrous.md`, colonne « nb configs »).
Une limite a deux parties : la **valeur de la limite** (entrée de l'IN.DAT) et le **modèle** qui calcule la grandeur.

| # | Contrainte (icc) | Limite dans l'IN.DAT | Saturée | Ce que c'est | Verrou (`docs/VERROUS.md`) |
|---|---|---|---|---|---|
| 1 | Aimants TF : contrainte du boîtier (31) | `sig_tf_case_max` = 750 MPa, critère de Tresca (IN.DAT l. 136-138) | 4/4, marge 3·10⁻⁴ | Le code teste `sig_tf_case ≤ sig_tf_case_max` (constraints.py, icc 31). Le boîtier de la bobine encaisse les forces magnétiques ; plus B est grand, plus il faut d'acier : épaisseur `dr_tf_nose_case` 0,23 m (p400) → 0,36 m (p700). Sourcé : la limite de contrainte est « la valeur admissible spécifiée par l'utilisateur » (section 2.4.3 de [Kovari et al. 2016, partie 2, arXiv 1601.06147](https://arxiv.org/abs/1601.06147)) ; le cas DEMO A de l'article utilise 660 MPa en von Mises (tableau 5), donc **750 MPa est un choix du cas, que l'article ne justifie pas**. L'article précise que seule la contrainte stationnaire est calculée, sans fatigue (section 3). | 9 Aimants HTS |
| 2 | Aimants TF : densité de courant critique (33) | `f_j_tf_wp_critical_max` (défaut 0,7 selon la [doc](https://ukaea.github.io/PROCESS/eng-models/tf-coil-superconducting/)) | 4/4 | La densité de courant du bobinage doit rester sous la valeur critique du supraconducteur (marge `f_j_tf_wp_critical_max`). Le critique chute quand B ou T monte : c'est la limite du matériau supraconducteur. | 9 |
| 3 | Aimants TF : tension de décharge (34) | `v_tf_coil_dump_quench_max_kv` = 10 kV | 4/4 | Lors d'un quench, la bobine est vidée dans une résistance ; la tension aux bornes est limitée (constraints.py icc 34 ; doc : « may be constrained using constraint 34 »). Sourcé : l'article donne V = 2·E/(t_dump·I_op) (éq. 24, section 2.3 de [Kovari et al. 2016, partie 2, arXiv 1601.06147](https://arxiv.org/abs/1601.06147)) ; DEMO A applique une limite de 20 kV, non limitante (tableau 5). Le 10 kV de ce cas est donc plus strict que DEMO A. | 9 |
| 4 | Aimants TF : densité de courant de protection du point chaud (35) | `j_tf_wp_quench_heat_max` (calculé) | 4/4 | Critère adiabatique 0D : la température maximale pendant un quench ne doit pas dépasser une limite ; il en découle une densité de courant maximale (doc PROCESS, section quench). Le modèle suppose du Nb₃Sn (doc) : **pour des aimants HTS, ce critère est un proxy, pas une démonstration** (la doc le dit pour STEP). La variable `t_tf_superconductor_quench` (15,4 s → 24,1 s de p400 à p700) en est un bouton. Sourcé : « la température maximale admissible de l'enroulement pendant un quench limite la densité de courant » (section 2.3 de [Kovari et al. 2016, partie 2, arXiv 1601.06147](https://arxiv.org/abs/1601.06147)) ; DEMO A impose T < 150 K (tableau 5) ; l'article précise qu'aucune limite n'est placée sur la pression du conduit ni sur la stabilité du conducteur. | 9 |
| 5 | Limite de densité électronique (5) | `nd_plasma_electrons_vol_avg` ≤ limite choisie par `i_density_limit` ; marge 1·10⁻⁵ | 4/4 | Modèles de type Greenwald, Borrass, ASDEX… ([doc](https://ukaea.github.io/PROCESS/physics-models/plasma_density/)). Le modèle réellement actif dans ce cas n'est pas lu ici : **[à vérifier : `i_density_limit` du cas]**. À p400, n ≈ 8,07·10¹⁹ m⁻³. | 5 Scénarios |
| 6 | τα/τE ≥ 5 (62) | `f_t_alpha_energy_confinement_min` = 5,0 (IN.DAT l. 109-110) | 4/4 | Rapport entre temps de confinement des particules alpha (donc de l'hélium) et temps de confinement de l'énergie, borné par le bas (doc : section « Lower limit on alpha particle confinement time ratio »). **Le texte de la doc ne donne ni le sens physique ni la valeur de 5** ; l'interprétation usuelle est l'évacuation des cendres d'hélium **[à vérifier : Kovari 2014]**. | 5 |
| 7 | Puissance électrique nette ≥ objectif (16) | `p_plant_electric_net_required_mw` = 400 MW (campagne : 400→700) | 4/4 | Ce n'est pas un verrou physique : c'est l'objectif imposé, qui fait travailler tout le reste. | — |
| 8 | Solénoïde central : critère de Tresca (72) | `stress_cs_steel_max` = 750 MPa (l. 118-120) | 3/4 (marge 1,1·10⁻³ à p400 : proche) | Contrainte de cisaillement maximale du CS ≤ limite (constraints.py icc 72). Le CS fournit le flux (volt-secondes) de l'impulsion. | 9, 5 |
| 9 | Solénoïde central : marge en température (60) | `temp_cs_superconductor_margin_min` = 1,5 K | 3/4 (1,0·10⁻³ à p400) | Écart entre température de partage du courant et température de fonctionnement ([doc CS](https://ukaea.github.io/PROCESS/eng-models/central-solenoid/)). La doc recommande d'activer **soit** cette contrainte, **soit** les limites en densité de courant (26, 27). Sourcé : l'article décrit cette contrainte mais **ne l'applique pas** dans DEMO A (tableau 5) ; l'exemple « 1,5 K » est le minimum de marge utilisé dans le modèle de disponibilité (section 8.2.1, éq. 61 de [Kovari et al. 2016, partie 2, arXiv 1601.06147](https://arxiv.org/abs/1601.06147)), où la marge pilote le risque de quench. | 9 |
| 10 | PsepBt / (q95·A·R0) ≤ limite (68) | `p_div_bt_q_aspect_rmajor_max_mw` = 10 (l. 130-131) | 3/4 (marge 5,7·10⁻³ à p400 : proche) | Métrique de protection du divertor de l'EU-DEMO : P_sep·B_T/(q95·A·R0) « pour que le divertor supporte une re-attache temporaire » ([doc exhaust](https://ukaea.github.io/PROCESS/physics-models/plasma_exhaust/), qui cite Siccinio 2019 et Zohm 2017). C'est un critère de dimensionnement, pas un résultat de simulation du divertor. À comparer : DEMO A applique une autre métrique, Psep/R ≤ 17 MW/m (tableau 5 de [Kovari et al. 2016, partie 2, arXiv 1601.06147](https://arxiv.org/abs/1601.06147)), pas PsepBt/(q95·A·R0). | 7 Évacuation de puissance |
| 11 | Puissance injectée ≤ 200 MW (30) | `p_hcd_injected_max` = 200 MW (l. 46-48) | 3/4 (marge 9,5·10⁻² à p400 : non saturée) | Le total de chauffage et de génération de courant est borné (constraints.py icc 30). | 5 |
| 12 | Durée de palier ≥ 7200 s (13) | `t_burn_min` = 7200 s (l. 161-163) | 3/4 (marge 2,8·10⁻² à p400 : non saturée) | Machine à impulsions longues : la durée de palier est limitée par le flux que le CS peut fournir, d'où le lien avec les contraintes 8 et 9. Lien causal à confirmer **[à vérifier]**. Sourcé en partie : pour un réacteur pulsé, le temps de repos entre impulsions est une entrée et le facteur de service se calcule avec la longueur d'impulsion (sections 7 et 8 de [Kovari et al. 2016, partie 2, arXiv 1601.06147](https://arxiv.org/abs/1601.06147)) ; **l'article ne donne pas la valeur 7200 s**. | 5 |

Remarques de lecture :
- Les lignes 11 et 12 de `verrous.md` sont saturées dans les points p500 à p700 mais pas dans p400
  (marges 9,5·10⁻² et 2,8·10⁻² dans `resultats.jsonl`) : « saturée 3/4 » signifie exactement cela.
- La limite de champ maximal sur les aimants TF (icc 25, `b_tf_inboard_max` = 14 T, l. 70-72) est **active mais non
  saturée** : marge 0,146 (p400), 0,111 (p500), 0,095 (p600), 0,079 (p700), ligne « TF peak toroidal field upper limit » de `resultats.jsonl`. Elle se resserre quand la puissance monte, mais reste loin de 0. C'est le champ qui limite la physique du plasma qui compte
  (courant critique et boîtier), pas le simple plafond de 14 T.

## Les 5 variables bloquées contre leur borne (hypothèses limitantes)
D'après `verrous.md` (« Nb configs » = 4 sauf `rmajor`, 1). Ces bornes sont des **choix de modélisation**, pas des lois physiques.

| Variable (borne, IN.DAT) | Valeur | Ce que ça veut dire | Source |
|---|---|---|---|
| `hfact` max = 1,2 (l. 187) | 1,1998 (p400), 1,2000 (p500-p700) | Facteur multiplicatif appliqué à la loi d'échelle de confinement choisie (`i_confinement_time`) : « the scaling … is then calculated and multiplied with the H-factor » ([doc](https://ukaea.github.io/PROCESS/physics-models/plasma_confinement/)). PROCESS pousse H au maximum autorisé : **la machine suppose un confinement 20 % meilleur que la loi d'échelle**. Valeur typique de référence : **[à vérifier]**. | doc + IN.DAT |
| `q95` min = 3,0 (l. 196) | 3,0001 → 3,0000 | Facteur de sécurité au bord, plancher de stabilité (kink). La doc ne documente pas ce plancher ; la raison du seuil 3 : **[à vérifier]**. Baisser q95 augmente le courant et donc le confinement : PROCESS le pousse au plancher. | IN.DAT |
| `dx_tf_turn_steel` min = 0,008 m (l. 218) | 0,0080 | Épaisseur de la gaine d'acier de chaque spire TF (« user input thickness of the turn steel structures », [doc](https://ukaea.github.io/PROCESS/eng-models/tf-coil-superconducting/)). Elle est à son minimum : l'optimiseur veut le moins d'acier possible dans le bobinage, mais le boîtier (contrainte n°1) et la gaine sont couplés. | doc + IN.DAT |
| `c_tf_turn` max = 90 000 A (l. 230) | 89 997 → 90 000 | Courant par spire (« the user sets the value of the current flowing in each turn », doc). À la borne max : un courant plus élevé réduirait le nombre de spires, mais augmente la tension de décharge (contrainte n°3) **[à vérifier : lien causal]**. | doc + IN.DAT |
| `rmajor` min = 8,0 m (l. 176) | 8,000 (p400 seulement) | Borne basse de R0 : le cas de référence est contraint par la borne choisie, pas par une limite physique ; dans p500-p700, R0 est libre (borne haute portée à 12 m par la campagne). | IN.DAT, `campagne.json` |

## Lecture d'ensemble (provisoire)
- Les contraintes 1 à 4 (aimants TF), 8 et 9 (CS) forment un bloc : **la taille de la machine est fixée
  par la tenue des aimants**, ce qui recoupe le verrou n°9 de `docs/VERROUS.md`. La limite est celle du
  modèle Nb₃Sn de PROCESS ; elle ne dit rien d'un aimant HTS réel, d'où l'intérêt de A-05a (B max 12 → 20 T)
  et d'une relecture du modèle HTS.
- Les contraintes 5 et 6 et les bornes `hfact` / `q95` forment un second bloc : **hypothèses de
  scénario** (densité, cendres, confinement, stabilité). C'est le verrou n°5. Le « prix » de chacune
  est l'objet de A-06.
- La contrainte 10 renvoie au divertor (verrou n°7), mais par un critère de dimensionnement, pas une simulation.
- Ces énoncés sont **provisoires** (CLAUDE.md, règle 3).

## Limites de cette fiche
- Les pages de la documentation PROCESS consultées donnent les définitions et les modèles, mais pas
  la raison physique des seuils 5 (τα/τE), 3 (q95), 10 (PsepBt/qAR), 7200 s, 750 MPa, ni les valeurs typiques de H.
  Ces points restent **[à vérifier]**. Mise à jour (reprise A-01, 2026-12-02) : la partie 2 de Kovari (2016, arXiv 1601.06147) a été lue en entier et sourcée ci-dessus (750 MPa, 10 kV, quench, marge CS, Psep/R). **Non levés** : τα/τE ≥ 5, q95 ≥ 3, H = 1,2, modèle de densité actif, PsepBt/qAR ≤ 10, 7200 s, car ils relèvent de la partie 1 (physique, Kovari 2014), dont le texte n'a pas pu être récupéré (hôte `scientific-publications.ukaea.uk` refusé par le proxy de la session, non contourné ; la version de `scipub.euro-fusion.org` récupérée est la partie 2). Piste secondaire non vérifiée, à ne pas citer : un document EUROfusion (EFDP03002) évoquerait τHe*/τE ≤ 10 (impuretés faibles) et ≤ 5 (carbone ~3 %), d'après un résumé de moteur de recherche ; le PDF récupéré est illisible (0 page).
- Les marges citées viennent de `resultats.jsonl` (champ `contraintes`), pas d'un recalcul.
