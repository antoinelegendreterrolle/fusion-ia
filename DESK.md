# DESK — unités de travail

Statuts : `A FAIRE` · `EN COURS (date)` · `ATTENTE CALCUL (campagne NNN)` · `A RELIRE` · `VALIDE` · `REFUTE` · `ABANDONNE` · `BLOQUE (raison)`
Priorité : P1 (d'abord) > P2 > P3. Une unité ne démarre que si ses dépendances sont `VALIDE`.
Une unité `EN COURS` depuis plus de 24 h est considérée comme abandonnée et peut être reprise.

Préfixes : **A** = piste principale « tokamak numérique » · **B** = piste secondaire ConStellaration ·
**V** = veille · **T** = théorie vérifiable · **D** = décision (réservée à Antoine)

---

## Mise en route

### S-01 · Vérifier la chaîne de calcul GitHub Actions · P1 · VALIDE (2026-12-01)
La campagne `002_test_ci` est poussée avec le dépôt. Vérifier que le workflow l'a calculée :
`resultats.csv` présent, 2 configurations faisables, pas d'`ECHEC_CI.md`. Écrire un
`analyse.md` court, qui compare les résultats à `001` (même référence) : les valeurs de
`ref` doivent être identiques à celles de `p400` à l'arrondi près.
**Validé si** : les deux points sont faisables et l'écart sur R0 et Pfus entre `002/ref` et
`001/p400` est inférieur à 0,1 %. Sinon, l'environnement GitHub donne des résultats
différents du serveur de création : à comprendre avant toute autre campagne.

---

## Piste A — Tokamak numérique (principale)

Idée : simuler un tokamak par couches de fidélité croissante, faire varier automatiquement des
milliers de configurations, et **lire les verrous dans les contraintes qui saturent**.
Couches : 0D (PROCESS, code système) → 1,5D (TORAX, transport ; TokaMaker ou FreeGS pour
l'équilibre) → zooms (OpenMC pour le tritium, divertor…).
Règle d'or : **une référence publiée reproduite avant toute conclusion** (voir CLAUDE.md).

### Couche 0D — PROCESS

#### A-01 · Comprendre le cas de référence · P1 · VALIDE (2026-12-03)
Pour le « grand tokamak » de PROCESS (`references/large_tokamak_IN.DAT`, déjà calculé dans la
campagne 001), expliquer **chaque** contrainte saturée et chaque variable bloquée contre sa borne :
quelle physique ou ingénierie, pourquoi cette valeur limite, à quel verrou de `docs/VERROUS.md`
elle se rattache. S'appuyer sur la documentation PROCESS (https://ukaea.github.io/PROCESS/) et les
articles Kovari 2014 et 2016.
**Validé si** : `pistes/tokamak/fiches/reference_large_tokamak.md` couvre les 12 contraintes et
les 5 bornes de la campagne 001, avec une source par explication.
*Reprise 3 (2026-12-03)* : partie 1 de Kovari 2014 lue (domaine autorisé, D-02) ; plus aucun [à vérifier] dans la fiche ; les seuils sans justification sont marqués « choix du cas, non justifié dans les sources consultées » (décision D-02). Fiche toujours **provisoire** (chaîne non validée, A-02 à A-04).
*Reprise 2 (2026-12-02)* : bornes et limites d'ingénierie (750 MPa, 10 kV, quench, marge CS, Psep/R) sourcées avec Kovari 2016. Restent 6 [à vérifier] de physique (τα/τE ≥ 5, q95 ≥ 3, H = 1,2, `i_density_limit`, PsepBt/qAR ≤ 10, 7200 s) : il faut la partie 1 (Kovari 2014), inaccessible (hôte refusé) — voir D-02.
*Reprise 1* : la fiche v1 couvre les 12 + 5 avec les définitions PROCESS v3.4.2 (code et doc). Restent les [à vérifier] : raison physique de τα/τE ≥ 5, q95 ≥ 3, H = 1,2, PsepBt/qAR ≤ 10, 7200 s, 750 MPa, modèle de densité actif (`i_density_limit`). Sources visées : Kovari 2014 et 2016 (la doc en ligne ne les donne pas). Supprimer chaque [à vérifier] ou le sourcer.

#### A-02 · Reproduire SPARC en 0D · P1 · VALIDE (2026-12-04, provisoire pour le grand tokamak : voir A-03)
Construire `references/sparc_IN.DAT` à partir des paramètres publiés (Creely et al., J. Plasma
Phys. 2020, et les articles associés : R0, a, B0, Ip, κ, δ, puissance de chauffage, densité). Lancer
PROCESS **en mode évaluation** (géométrie fixée, sans optimisation ; voir
`ext/PROCESS/examples/data/large_tokamak_eval_IN.DAT`). Comparer Pfus et Q aux valeurs publiées.
**Validé si** : écart ≤ 15 % sur Pfus et sur Q, ou écart plus grand expliqué terme par terme
(modèle de confinement, profils…). Tableau de comparaison dans `fiches/sparc_0D.md`.
*Validation (2026-12-04)* : campagne 004 relancée et analysée (`fiches/sparc_0D.md`, `campagnes/004_sparc_eval/analyse.md`) : Pfus 147,8 MW (+5,6 %) et Q 11,9 (+8,0 %) au point de calage q95 = 3,44 ; limites listées dans la fiche (Ip non versionné → A-02b, campagne 006 en attente de calcul).
*Reprise 1 (2026-12-04)* : la campagne 004 avait échoué 10/10 (code_1, 3-6 s) : `sparc_IN.DAT` plantait PROCESS pour 6 raisons (voir CIMETIÈRE) ; corrigé, un essai local donne Pfus ≈ 155 MW, 11,14 MW injectés, Ip 8,81 MA à q95 = 3,4 ; campagne relancée (11 configurations). À l'analyse : comparer à Pfus 140 MW, Q 11 = Pfus/(P_RF + P_ohm) (Creely 2020, tableau 2), Ip 8,7 MA ; écrire `fiches/sparc_0D.md` ; signaler que le contournement du courant piloté est artificiel.
Calcul : ne pas installer PROCESS dans la session. Écrire `references/sparc_IN.DAT`, puis une
campagne d'une seule configuration dont la base est ce fichier, et la pousser : GitHub Actions
la calcule. En mode évaluation, PROCESS n'affiche pas « feasible solution » : la colonne
`faisable` sera False, c'est normal ; lire Pfus et Q dans `resultats.jsonl`.

#### A-02b · Versionner Ip, Te, τE, Pohm, Pinj du point de calage SPARC · P3 · VALIDE (2026-12-04)
*Validation (2026-12-04)* : campagne 006 analysée ; Ip 8,705 MA, τE 0,764 s, Pinj 11,12 MW, Pohm 1,32 MW (−22 % vs 1,7) ; fiche mise à jour (limite 1 levée) ; Te publié à vérifier.
Les colonnes `Ip_MA`, `Te_keV`, `tauE_s`, `Pohm_MW`, `Pinj_MW` ajoutées à `campagne.py`. À l'analyse de 006 : compléter la limite 1 de `fiches/sparc_0D.md` (Ip ≈ 8,7 MA, τE publié 0,77 s, Pohm 1,7 MW). **Validé si** les valeurs de 006 remplacent les valeurs « déduites » dans la fiche.

#### A-03 · Reproduire ITER en 0D · P2 · VALIDE (2026-12-10 : campagne 027 analysée, Pfus +3,9 %, Q −0,7 % ; robustesse en A-03c) · réutiliser les 6 corrections de sparc_IN.DAT (CIMETIÈRE 2026-12-04)
Même démarche avec le scénario de référence ITER (Q = 10, 500 MW de fusion, 15 MA). `references/iter_IN.DAT` écrit (sources : Loarte 2025, Hawryluk 2008 ; a, κ, δ à vérifier). *Reprise 1 (2026-12-06)* : campagne 012 (20/20 faisables, `campagnes/012_iter_eval/analyse.md`) : à Ip = 15,06 MA, Pfus 649,8 MW (+30,0 %), Q 12,48 (+24,8 %) ; à q95 = 3,0 (borne publiée), Ip 14,31 MA (−4,6 %), Pfus 545,4 MW (+9,1 %), Q 10,64 (+6,4 %). Les entrées non lues (profils, densité, hélium, impuretés, hfact) déplacent chacune Pfus de plus que l'écart ; non validé car le point au courant publié est hors tolérance et le point dans la tolérance repose sur des paramètres non lus. Reste **provisoire** pour le grand tokamak. *Reprise 2 (2026-12-09)* : source ouverte trouvée pour les entrées du plasma : ITER Technical Basis (IAEA 2002), scénario inductif 2, tableau et profils reproduits dans arXiv 2408.14404 (tableau 1, figure 3a). **La cible de ce scénario est Pfus = 400 MW et Q = 10 avec 40 MW** (pas 500 MW / 50 MW, qui est l'objectif général de Loarte 2025). Nouvelle base `references/iter_pub_IN.DAT` (a 2,0 m, κ95 1,70, δ95 0,33 via `i_plasma_geometry` 4, q95 3,0, ⟨ne⟩ 1,01e20, alphat 1,57 / alphan 0,03 tirés de la figure par `campagnes/026_iter_entrees_publiees/profils_iter.py`, Ti/Te 0,909, He 3,2 %, Be 2 %, Ar 0,12 %, O et W à 0). « Impureté 6 » identifiée : oxygène (Z = 8, `impurity_radiation.py`). Colonnes Zeff, Prad, V, κ95, δ95, βN ajoutées à `campagne.py`. Test local (5 configurations) : `ctrl_v1` redonne exactement 012/q95_3_0 (Pfus 545,43 MW) ; `pub` : Ip 14,98 MA, V 843 m³ (publié 831), Zeff 1,667 (1,66), mais Pfus ≈ 603 MW (+51 %), Q ≈ 14,3, ⟨Te⟩ 9,72 keV (8,8), τE 2,69 s (3,7), Prad 79 MW (47) : l'écart augmente quand les entrées deviennent publiées. Campagne 026 (26 configurations) : attribution terme par terme. À l'analyse : si l'écart reste > 15 % avec des entrées toutes sourcées, c'est un désaccord avec une publication → PR `[À VÉRIFIER PAR ANTOINE]` (règle 9).
**Validé si** : même critère que A-02.
*Reprise 3 (2026-12-10)* : 026 analysée (`campagnes/026_iter_entrees_publiees/analyse.md`) : `pub` Pfus 598,07 MW (+49,5 %), Q 14,605 (+46,0 %). Terme dominant : la forme du profil de température (alphat 1,57 → 1,0 : −22,4 %). Calcul à la main (`verif_fusion_profils.py`, Bosch-Hale) : profils lus 447,0 MW ; paraboliques de la base aux mêmes moyennes 519,6 MW (+16 %) ; PROCESS ≈ 505 MW à ⟨Te⟩ 8,8 keV contre 496,9 à la main. τE publié 3,7 s ⇔ 83,7 MW de perte IPB98, cohérent avec W 321 MJ : même loi, pas de différence de définition. Profils à piédestal de PROCESS ajustés à la figure (`ajuste_piedestal.py`, écart 0,12 keV) : test local Pfus 464,1 MW (+16,0 %), Q 11,40 ; avec `f_p_plasma_core_rad_reduction` 1,0 (défaut PROCESS, la base a 0,6) : 415,7 MW (+3,9 %), Q 9,93. Campagne 027 (21 configurations : rayonnement soustrait, incertitude de lecture, q95, hfact ±5 %, 50 MW). À l'analyse : valider si `ped` ou `ped_rr10` tient ±15 % sur Pfus et Q et si l'incertitude de lecture reste dans la tolérance ; justifier le choix de `f_p_plasma_core_rad_reduction` (source ?) ; écrire `fiches/iter_0D.md`. Pas de PR : écart expliqué, pas de désaccord.
*Validation (2026-12-10)* : 027 analysée (`campagnes/027_iter_profils_piedestal/analyse.md`, `fiches/iter_0D.md`) : `ped_rr10` Pfus 415,69 MW (+3,9 %), Q 9,927 (−0,7 %) avec des entrées toutes sourcées ; `ped` (rr 0,6) +16,0 % / +14,0 %. rr = 1,0 justifié par le bilan publié (`verif_bilan_puissance.py`) : Palpha 80,0 + Paux 40 + Pohm ~1 − W/τE 86,8 = 34,3 MW retirés (73 % de Prad) ; PROCESS retire 71 % avec rr 1,0, 52 % avec 0,6. Incertitude de lecture autour de `ped` −6,2 % / +5,1 % ; hfact ±5 % : ±19-20 %. Critère ±15 % satisfait. Les conclusions sur le grand tokamak restent **provisoires** : sa base a rr 0,6 (A-05f) et ARC (A-04) n'est pas fait.

#### A-03b · ITER : lire la géométrie et les profils publiés, refaire 012 · P2 · VALIDE (2026-12-10 : menée dans les reprises 2 à 4 de A-03 ; entrées toutes sourcées, écart expliqué terme par terme dans 026 et 027) · dépend de A-03
Trouver (domaines accessibles ou à demander dans `docs/domaines_a_autoriser.md`) a, κ95, δ95, profils de densité et de température, Zeff et impuretés du scénario Q = 10 d'ITER ; les remplacer dans `iter_IN.DAT` ([à vérifier] → source) et relancer la série q95 (calage d'Ip = 15 MA) en campagne. Identifier aussi l'« impureté 6 » de `f_nd_impurity_electrons`. **Validé si** : Pfus et Q à ±15 % de 500 MW et 10 à Ip = 15 MA avec des entrées toutes sourcées, ou écart expliqué terme par terme avec ces entrées.

#### A-03c · ITER : robustesse de la reproduction avec rr = 1,0 · P2 · VALIDE (2026-12-10 : campagne 028 analysée, bande de lecture et de calage d'Ip dans ±15 %) · dépend de A-03
*Validation (2026-12-10)* : 16/16 calculées (`campagnes/028_iter_rr10_robustesse/analyse.md`). Lecture des profils et q95 2,95-3,05 : Pfus 381,55 à 450,95 MW (−4,6 % à +12,7 %), Q 9,139 à 10,730 (−8,6 % à +7,3 %). Chaque variante est 3 à 12 fois plus loin de la figure que le profil ajusté (`ecart_figure.py`) : les extrêmes encadrent largement la lecture. Hors critère : hfact 0,95/1,05 → 324,99 / 509,52 MW (hors tolérance : reproduction valable à confinement nominal) ; Ti = Te 510,97 MW ; rr 0,9 428,57 MW ; rayon de cœur 0,6 456,47 MW. W 328,2 MJ (+2,2 %), Ploss 95,48 MW (+10 % vs 86,8).
Campagne 028 (16 configurations, base `iter_pub_IN.DAT`, toutes à `f_p_plasma_core_rad_reduction` 1,0) : extrêmes de lecture des profils de 027 (alphat 1,3-1,7, T_ped 2,9-3,5 keV, tbeta 2,0, ρ_ped 0,94, n_ped 9,0e19, alphan 0,10), q95 2,95-3,05, hfact ±5 %, Ti = Te, rr 0,9, rayon de cœur 0,6 ; nouvelles colonnes Palpha, Ploss, Prad_coeur_soustrait, Prad_bord, W_J (test local : `rr10` = 027 `ped_rr10`, `rr10_at17` Pfus 442,0 MW, Q 10,56). **Validé si** : toute la bande de lecture et de calage d'Ip reste dans ±15 % sur Pfus et Q (sinon : A-03 repasse A RELIRE, et on note quelle lecture sort de la tolérance).

#### A-04 · Reproduire ARC en 0D · P3 · A FAIRE · dépend de A-02
Sorbom et al., Fusion Eng. Des. 2015. Intéressant car c'est une centrale (et non une expérience) à aimants HTS.

#### A-05 · Campagnes de cartographie des verrous · P1 · A FAIRE (A-05a Nb3Sn : 003 et 005 analysées ; A-05b : 007 et 008 analysées, provisoire ; A-05a4 et A-05b3 analysées le 2026-12-05 ; restent A-05a5, A-05e, A-05f6, A-05g2, A-05i6 ; A-05i5 : 041 analysée ; A-05i4 : 040 analysée ; A-05i3 : 039 analysée ; A-05i2 : 038 analysée ; A-05i : 037 analysée ; A-05f5 : 034 analysée ; A-05h : 035 et 036 analysées (bases rr 1,0 validées) ; A-05f : 029 analysée, A-05f2 : 030 analysée, A-05f3 : 032 analysée, A-05f4 : 033 analysée ; A-05g : 031 analysée ; A-05d : 011, 013 et 015 analysées, suite A-05d3 : 017 analysée, A-05d4 : 019 analysée, A-05d5 : 021 analysée, A-05d6 : 022 analysée ; A-05c : 014 et 016 analysées, suite A-05c3 : 018 analysée, A-05c4 : 020 analysée, A-05c5 : 021 analysée, A-05c6 : 022 analysée, A-05c7 : 023 analysée (mur ×0,84 expliqué par le piédestal), A-05c8 : 024 analysée (seuil 0,7425 confirmé), A-05c9 : 025 analysée (seuil 0,6455 confirmé, prix de 0,65 n_GW : coût +52 %)) · dépend de A-01
Une campagne par question, avec continuation (`depart_de`) depuis la référence. Questions de départ :
- **A-05a** Champ maximal sur les bobines TF (`b_tf_inboard_max` de 12 à 20 T, pari des aimants HTS) :
  comment la taille et le coût évoluent, quelle contrainte prend le relais ?
- **A-05a4** *(VALIDE (2026-12-05) : campagne 010 analysée, provisoire)* Relâcher `c_tf_turn` max (200 kA) ou `dx_tf_turn_steel` min (4 mm) ne rend que −1,3 % de R0 (7,8158 m vs 7,9195 m à 20 T) ; la borne `dr_tf_wp_with_insulation` min (0,4 m) prend le relais : le plateau est structurel, pas dû aux bornes de la référence. Analyse `campagnes/010_tf_bornes_conducteur/analyse.md`. Reste A-05a5. Question d'origine : Le plateau à B_pk = 12,2 T (campagne 005 : R0 −0,08 % de 14 à 20 T) vient-il du conducteur ou des bornes de la référence ? Campagne 010 : relâcher `boundu(60)` (`c_tf_turn` max 90 kA → 100-200 kA), abaisser `boundl(58)` (`dx_tf_turn_steel` min 8 mm → 7-4 mm), puis les deux, par continuation depuis le plafond 20 T. Analyse `campagnes/010_tf_bornes_conducteur/analyse.md`.
- **A-05a3** Échecs de 003 sous 4,5 K d'hélium TF (`t4_25` à `t3_5`, code_1 en 5-8 s) : relancer par pas de 0,1 K depuis `t4_5` ; la campagne enregistre maintenant l'erreur (colonne `erreur` du jsonl). Erreur d'entrée/exception ou vraie limite ? Priorité P3.
- **A-05a2** Version HTS de A-05a : le conducteur REBCO (`i_tf_sc_mat` 6, 8 ou 9) exige d'autres variables d'itération (`icc`/`ixc` non modifiables via `params`) ; le test local `i_tf_sc_mat = 8, tftmp = 20 K` sur la formulation actuelle échoue (code_1, 5,6 s). Il faut une nouvelle référence PROCESS documentée (unité à part, après A-02).
- **A-05b** *(campagne 007 analysée le 2026-12-05, provisoire)* Hypothèse de confinement : borne max de `hfact` de 1,1 à 1,5 (réf. 1,2). R0 −6,5 % et coût −7,4 % à 1,4 ; +4,2 % et +5,2 % à 1,1 ; ⟨β⟩ = 6,0 % arrête la série à hfact = 1,472. Échecs en bas de plage (1,15 ; 1,0 ; 0,9 ; 0,8) : voir A-05b2.
- **A-05b2** *(VALIDE (2026-12-05) : campagne 008 analysée, provisoire)* Les 14 échecs de 008 (et les 4 de 007) viennent d'un `hfact` de départ au-dessus de la nouvelle borne (erreur d'entrée pyvmcon, essai local), pas d'une infaisabilité : voir `campagnes/008_hfact_bas/analyse.md`. La question « où commence l'infaisabilité réelle » passe à A-05b3.
- **A-05b3** *(VALIDE (2026-12-05) : campagne 009 analysée, provisoire)* 24/24 faisables : le grand tokamak reste faisable jusqu'à `hfact` = 0,6 (R0 +46,5 %, coût +82,7 %) ; deux optima locaux jusqu'à 0,7 (le démarrage à froid a un R0 plus grand de 0,1 à 1,6 % mais un coût inférieur de 6,7 à 8,6 %). Analyse `campagnes/009_hfact_bas_continuation/analyse.md`. Question d'origine : Bas de plage de `hfact` avec `hfact` de départ placé sous la borne : chaîne de 1,18 à 0,6 depuis `ref` et 5 démarrages à froid (1,0 à 0,6). À l'analyse : où commence l'infaisabilité réelle, quelle contrainte casse en premier, la continuation et le démarrage à froid donnent-ils le même optimum (un essai local à 1,0 donne Pfus 1641 MW, Q 21,5, R0 8,79 m : autre optimum local ?). Analyse `campagnes/009_hfact_bas_continuation/analyse.md`.
- **A-05f** *(VALIDE : campagne 029 analysée le 2026-12-11, provisoire ; P2)* Sensibilité des conclusions du grand tokamak à `f_p_plasma_core_rad_reduction` (0,6 hérité → 1,0, valeur du bilan publié d'ITER). Résultat (`campagnes/029_grand_tokamak_rr10/analyse.md`) : forme du classement des verrous inchangée (mêmes contraintes actives, seuils de densité 0,8395 et 0,6455 identiques), mais chiffres très différents au-dessus de ~700 MWe : R0 +4,8 % / coût +6,8 % à 400 MWe, +15,7 % / +27,4 % à 900, +31,7 % / +43,0 % à 1100 ; coût minimal vers 700 MWe (403,57) au lieu de 900 (330,31) ; prix du divertor (14) doublé à 900 MWe (R0 −8,1 %, coût −13,3 %) ; limite de densité 0,65 n_GW : R0 +33,5 %, coût +63,3 %. ≥ 1150 MWe non informatif (crash scipy à `r1150`, descendants à froid) → A-05f2. Question d'origine : Sensibilité des conclusions du grand tokamak à `f_p_plasma_core_rad_reduction` : la base (et `sparc_IN.DAT`) a 0,6, hérité de l'exemple PROCESS ; sur ITER, 0,6 → 1,0 baisse Pfus de 10,4 % à entrées égales (027 : `ped` 464,08 → `ped_rr10` 415,69 MW) et seul 1,0 reproduit le bilan publié. Refaire `ref`, 400/900/1350 MWe, la limite de divertor (022) et le plancher de densité (025) avec rr 1,0 : les R0, coûts et « prix » changent-ils, les classements de verrous tiennent-ils ? Vérifier aussi SPARC (004) avec rr 1,0 (bilan publié de Creely 2020 à reconstituer). Condition pour lever le « provisoire ».
  *Campagne 029 (2026-12-10, 51 configurations)* : continuation rr 0,6 → 0,8 → 1,0 depuis `p400` et `ref`, puis série puissance 500-1375 MWe (bornes de 022), divertor 12 et 14 à 400/900/1200/1350 MWe, série densité de 025 (f_ped 0,85, 0,75, 0,70, 0,65 ; R0 ≤ 12 m). Test local (4 configurations) : `p400` identique à 022 (R0 7,9261 m) ; `p400_rr10` R0 8,3061 m (+4,8 %), coût 603,61 (+6,8 %) ; `r500` faisable. À l'analyse : comparer point par point à 021, 022, 025 ; les classements de verrous tiennent-ils ? La partie SPARC passe en A-05g.
- **A-05f2** *(VALIDE : campagne 030 analysée le 2026-12-11, provisoire ; P2)* Grand tokamak à rr 1,0 au-dessus de 1100 MWe : dernier point faisable **1130 MWe** (`f1130`, R0 14,604 m, coût 541,10 ; saut de coût de +11 % dû à un changement de borne TF, `a1125` 498,83) ; `f1140` `ifail` 5 avec Psep > PLH et τα/τE violées de 0,34 % / 0,32 % (infaisabilité non établie) ; ≥ 1150 MWe démarrés à froid, non informatifs. À `r1100` et `f1130`, divertor et Psep > PLH à marge nulle : la fenêtre de Psep se ferme dès ~1100 MWe (≈ 1200 avec rr 0,6). Divertor 12 / 14 à 1100 MWe : R0 −13,84 % / −17,51 %, coût −11,27 % / −18,01 %. Analyse `campagnes/030_grand_tokamak_rr10_haute_puissance/analyse.md`. Suite : A-05f3.
- **A-05f3** *(VALIDE : campagne 032 analysée le 2026-12-11, provisoire ; P2)* Grand tokamak à rr 1,0 : plafond de puissance selon la limite de divertor PsepBt/qAR : **1135 MWe** à 10 (`g1135`, R0 14,7605 m, coût 586,32 ; `g1140` retombe sur l'échec de `f1140` de 030, Psep > PLH −0,34 %), **≥ 1275** à 12 (`d12_1275`, R0 13,8729 m ; `d12_1300` divergé), **≥ 1375** à 14 (`d14_1375`, R0 13,6369 m, marge Psep > PLH 0,0714 ; `d14_1400` divergé). À divertor égal, rr 1,0 vs 022 : R0 +15 à +19 %, coût +30 à +38 % à 1200-1350 MWe ; à 1350 MWe il faut le divertor 14 pour retrouver le R0 de rr 0,6 avec 10 (13,4162 contre 13,8392 m, coût +17,4 %). Analyse `campagnes/032_grand_tokamak_rr10_divertor_haute_puissance/analyse.md`. Suite : A-05f4.
- **A-05f4** *(VALIDE : campagne 033 analysée le 2026-12-12, provisoire ; P3)* Plafonds de puissance à rr 1,0 : **1138 MWe** à divertor 10 (`h1138`, R0 14,8604 m, coût 615,81 ; `h1139` `ifail` 5 près du point, τα/τE −0,1 %, Psep > PLH −0,027 % ; 3 chemins échouent au même endroit ; falaise de coût +5,03 % pour les 3 derniers MWe), **1295 MWe** à 12 (`e12_1295`, R0 14,1855 m ; `e12_1300` échoue loin du point), **≥ 1385 MWe** à 14 (`e14_1385`, R0 13,7263 m, marge Psep > PLH 0,0661 ; `e14_1390` divergé vers Pinj 111 MW : coin du solveur, 11 contraintes actives, 6 bornes). 29 configurations perdues derrière des échecs (chaînes). Analyse `campagnes/033_grand_tokamak_rr10_plafonds_divertor/analyse.md`. Suite : A-05f5.
- **A-05f5** *(VALIDE : campagne 034 analysée le 2026-12-12, provisoire ; P3)* Plafonds à rr 1,0 à 1 MWe près : **1296 MWe** à divertor 12 (`k12_1296`, R0 14,2053 m ; `k12_1297` et `k12_1299` s'arrêtent près du point en violant divertor −0,51 % ou Psep > PLH −0,21 % : fenêtre de Psep fermée) ; **1387 MWe** à divertor 14 avec le conducteur TF de la base (`k14_1387`, R0 13,7443 m ; quench 100 s et `c_tf_turn` 90 kA à leurs bornes). Le coin à divertor 14 vient du conducteur TF, pas du solveur : avec `c_tf_turn` ≤ 150 kA, 1390 et **1400 MWe faisables** (`c14_1400` R0 13,6843 m, coût 459,37, marge Psep > PLH 0,0202). Relâcher le quench au-delà de 100 s est refusé par la validation d'entrée de PROCESS au redémarrage (`q14_1400`). Analyse `campagnes/034_grand_tokamak_rr10_plafonds_paralleles/analyse.md`. Suite : A-05f6.
- **A-05f6** *(A FAIRE ; P3)* Divertor 14 avec `c_tf_turn` ≤ 150 kA, nouvelle base `large_tokamak_rr10_IN.DAT` : où se ferme la fenêtre de Psep (marge 0,0253 à 1390 MWe, 0,0202 à 1400 en 034) ? Chaîne par pas de 10-25 MWe depuis 1400 MWe (refaire la chaîne de 034 sur la nouvelle base), pas parallèles près du plafond. Comparer au plafond de 1296 MWe à divertor 12 : le gain du divertor 14 est-il limité par le conducteur TF ou par Psep > PLH ?
- **A-05g** *(VALIDE : campagne 031 analysée le 2026-12-11 ; P2)* SPARC avec rr 1,0 (valeur fixée par la définition publiée de P_loss) au point de calage Ip 8,705 MA : Pfus 129,16 MW (**−7,7 %** vs 140), Q 9,815 (**−10,8 %** vs 11), dans la tolérance de 15 % : la reproduction A-02 tient. Ploss 26,86 MW (W/τE publié reconstitué 27,44), rayonnement retiré 11,07 MW (reconstitué 13,4). rr 0,8 donnerait −0,8 % / −1,1 % (non retenu : ajustement). Écarts restants : τE +14,2 %, ⟨Te⟩ 6,25 keV contre 7,3 → A-05g2. Pfus ∝ Ip^4,5. Analyse `campagnes/031_sparc_rr10/analyse.md`.
- **A-05g2** *(A FAIRE ; P3)* SPARC : pourquoi τE PROCESS (IPB98, H = 1) dépasse de 14 % le τE publié à Ploss presque égal (ITER : −7 %), et pourquoi ⟨Te⟩ est à −14 % alors que W est à +12 % ? Comparer les entrées de la loi IPB98(y,2) dans PROCESS v3.4.2 (κ utilisé, masse, densité, ε) à celles de Creely 2020, et les définitions de Te et W (moyenne volumique ou pondérée).
- **A-05h** *(VALIDE : campagnes 035 et 036 analysées le 2026-12-12 ; P2)* Nouvelles bases `references/large_tokamak_rr10_IN.DAT` et `references/sparc_rr10_IN.DAT` (seule `f_p_plasma_core_rad_reduction` = 1,0 ; anciennes bases intactes) **validées**. SPARC (036) : 5/5 identiques à 031 au bit près (calage Pfus 129,16 MW, Q 9,815). Grand tokamak (035) : par continuation 600-900 MWe, R0 ≤ 0,07 % et coût ≤ 0,27 % de 029 (≤ 0,03 % dès 700 MWe) ; `ref` à froid trouve l'autre optimum local (Pinj 75 MW au lieu de 200) : R0 8,34772 m (+0,50 % vs `ref_rr10`), coût 535,52 (−11,28 %), c'est le contrôle `ref` de la nouvelle base ; `froid700`/`froid900` échouent sans pas (continuation faisable). Conclusions de A-05 à relire avec la nouvelle base (non couvertes par 029-034) : A-05a (champ TF), A-05b (hfact), A-05c q95 min et densité ×2 (014), A-05d2 q95 2,5 à 1000 MWe → A-05i. Analyses `campagnes/035_base_rr10_grand_tokamak/analyse.md`, `campagnes/036_base_rr10_sparc/analyse.md`.
- **A-05i** *(VALIDE : campagne 037 analysée le 2026-12-12, provisoire ; P2)* Relecture à rr 1,0 (base `large_tokamak_rr10_IN.DAT`) des verrous de 005, 007, 009, 014, 015 : 74/75 faisables, contrôles `ref`, `ref_rr06`, `ref_h` retrouvés. Tiennent à ≤ 0,4 point de R0 près : plateau de champ crête 12,20 T (branche Pinj 200), gain de `hfact` (1,4 : R0 −6,24 %), q95 jusqu'à 2,25 (−5,63 %), pente du bas de `hfact`. Changent : la limite de β n'est plus jamais active (`hfact` 1,5 atteint, q95 descend à 2,054 sur les bornes de bobinage) ; densité ×2,0 : R0 −15,58 % (contre −17,70 %), densité toujours saturée, pas de relais ; q95 2,5 à 1000 MWe : R0 −12,04 %, coût −19,25 % (contre −9,70 / −11,95). Branche Pinj 75 : 11,06 T de champ crête suffisent (plafond 11 T : R0 +0,20 %). `h_c060` échoue sur la borne R0 ≤ 12 m → A-05i2. Analyse `campagnes/037_relecture_rr10_verrous/analyse.md`.
- **A-05i2** *(VALIDE : campagne 038 analysée le 2026-12-13, provisoire ; P3)* Plancher de `hfact` à rr 1,0 avec R0 ≤ 25 m : 29/30 faisables, contrôles identiques à 037 au bit près (`h_c065` 11,42853 m). **L'échec de `h_c060` en 037 venait de la borne R0 ≤ 12 m** : `r_c060` faisable à R0 12,0763 m (coût 1061,58, +75,87 % vs `ref_h`), le pas direct de 0,05 (`s_c060`) donne le même point (+0,00045 %). Faisable jusqu'à **0,55** (`r_c055`, R0 13,3447 m, coût +108,15 %) ; Psep > PLH active dès 0,60 ; `r_c050` (pas de 0,05) `ifail` 5 après déplacement (R0 15,12 m, Pnet −27,4 %, divertor −24,1 %), infaisabilité non établie → A-05i3. Toute la chaîne est sur la branche Pinj 75 MW (009 : Pinj 200). Analyse `campagnes/038_hfact_bas_rr10_r0_libre/analyse.md`.
- **A-05i3** *(VALIDE : campagne 039 analysée le 2026-12-13, provisoire ; P3)* Plancher de `hfact` sous 0,55 à rr 1,0 : 34/35 faisables, 28 contrôles identiques à 038 au bit près. Faisable jusqu'à **0,51** (`t_c051`, R0 14,7292 m, +77,33 % vs `ref_h` ; coût 1689,19, ×2,80) ; les pas parallèles depuis `r_c055` (`p_c053`, `p_c051`, pas de 0,04) retombent sur la chaîne à ≤ 0,0002 % de R0. Falaise de coût de 0,52 à 0,51 (+21,67 %, capex +18,91 %, R0 +2,78 %) : boîtier TF `dr_tf_nose_case` sur sa borne min 0,05 m, `dr_cs` min 0,30 m, paquet TF 0,89 → 1,81 m. `t_c050` (départ 0,49) `ifail` 5 sans aucun pas (vecteur identique à `t_c051`) : non informatif → A-05i4. Analyse `campagnes/039_hfact_plancher_rr10/analyse.md`.
- **A-05i4** *(VALIDE : campagne 040 analysée le 2026-12-13, provisoire ; P3)* Plancher de `hfact` sous 0,51 : 37/44 faisables, 32 contrôles identiques à 039 au bit près. **La falaise de coût de 039 venait de la borne `dr_cs` ≥ 0,30 m** : avec `boundl(16)` = 0,20 m, `nd_c051` (0,51) coûte 1434,34 (−15,09 % vs `t_c051`, R0 −0,50 %), branche « paquet TF mince, boîtier épais » (`dr_tf_wp` 0,78 m, boîtier 0,50 m, `dr_cs` 0,28 m), pente régulière (+2,4 à +3,6 % de coût par 0,01) ; relâcher le boîtier seul (`n_c050`) ne fait aucun pas. Faisable jusqu'à **0,49** (`nd_c049`, R0 15,4289 m, +85,76 % vs `ref_h`, coût ×2,52) avec `c_tf_turn` sur sa borne de 90 kA ; `nd_c048`, `u_c050`, `v_c050`, `n_c050` s'arrêtent sans aucun pas (non informatifs), `nd_c047`-`045` démarrés à froid. Analyse `campagnes/040_hfact_plancher_bobines_rr10/analyse.md`. Suite : A-05i5.
- **A-05i5** *(VALIDE : campagne 041 analysée le 2026-12-14, provisoire ; P3)* (1) Prix de la borne `dr_cs` min aux points 0,55, 0,53, 0,52 de 039 (`e_`, départs parallèles) ; (2) plancher de `hfact` sous 0,49 avec `c_tf_turn` ≤ 150 kA (chaîne `c_` par pas de 0,01 jusqu'à 0,40, chaîne parallèle `q_` par pas de 0,02). Contrôles : chaîne de 040 jusqu'à `nd_c049`. Générée par `campagnes/041_hfact_plancher_courant_tf_rr10/genere_campagne.py`. Résultat (`campagnes/041_hfact_plancher_courant_tf_rr10/analyse.md`) : 50/53, 35 contrôles identiques à 040 ; borne `dr_cs` : coût −0,16 % à 0,53, −0,11 % à 0,52 (rien à 0,55) ; avec `c_tf_turn` ≤ 150 kA, faisable jusqu'à `hfact` 0,42 (`c_c042`, R0 18,9126 m, coût 2169,96, ×3,60 de `ref_h`), pente régulière (coût +4,13 à +5,91 % par 0,01) ; `c_c041`, `q_c041` : arrêts sans pas (quench 100 s, tension de décharge 10 kV).
- **A-05i6** *(A FAIRE ; P3)* Coin de la protection au quench TF sous `hfact` 0,42 (041 : `c_c041`, `q_c041` sans aucun pas ; quench 100 s = limite d'entrée de PROCESS, tension de décharge sur `v_tf_coil_dump_quench_max_kv` = 10 kV, `f_a_cs_turn_steel` max, `dr_cs` 0,2025 m près de 0,20). Relâcher la tension de décharge (12, 15 kV) et/ou `boundl(16)` 0,15 m depuis `c_c042`, tous les départs en parallèle. Intérêt limité (H très irréaliste) : ne la prendre qu'après A-04 et A-06.
- **A-05a5** Ajouter B_pk (champ crête TF, variable `b_tf_inboard_peak` ou équivalent PROCESS v3.4.2 à vérifier dans le MFILE) aux colonnes de `campagne.py` et à la solution du jsonl, puis relancer 010 (sous un autre numéro) avec la borne `dr_tf_wp_with_insulation` min relâchée (0,4 → 0,3 m) : le plateau de B_pk = 12,2 T de 005 tient-il, et que donne la levée de la borne qui prend le relais ? Priorité P3.
- **A-05e** Critère de coût au lieu de R0 : les démarrages à froid de 009 donnent un coût plus bas de 6,7-8,6 % (R0 plus grand de 0,1-1,6 %, Pinj 75 MW au lieu de 200 MW). Refaire quelques points clés de A-05a/b avec `i_figure_merit` = coût de l'électricité (variante de la base, pas de la référence figée) et comparer à R0 minimal. Priorité P3, dépend de A-03 pour lever le provisoire.
- **A-05c** *(014 analysée le 2026-12-06, provisoire)* Limite de densité et q95 minimal : relâcher la limite de densité de ×1,2 à ×2,0 donne R0 −8,0 % à −17,7 % et coût −11,6 % à −20,2 % (β puis champ TF crête / charge neutronique prennent le relais) ; abaisser q95 min à 2,25 donne R0 −6,0 %, coût −11,4 % (puis `dr_tf_wp_with_insulation` min et β, q95 libre à 2,22). Vers le bas, ×0,9 est faisable (R0 +5,2 %), ×0,8 échoue sans déplacement du solveur (règle 4). Analyse `campagnes/014_densite_q95/analyse.md`. Suite : A-05c2.
- **A-05c2** *(VALIDE (2026-12-07) : campagne 016 analysée, provisoire)* Faisable jusqu'à ×0,84 de la limite de densité (R0 8,564 m, +8,1 % ; bascule sur la branche à faible chauffage, Pinj 75,1 MW, coût +1,1 % seulement) ; à ×0,82 le solveur n'a pas bougé (densité violée de 2,4 %) : infaisabilité non établie ; ×0,80 et au-delà non informatifs. Analyse `campagnes/016_densite_bas_fin/analyse.md`. Suite : A-05c3.
- **A-05c3** *(VALIDE (2026-12-07) : campagne 018 analysée, provisoire)* Depuis `dnb084`, les 4 pas fins (×0,835 à ×0,82, parallèles) et 2 départs à densité abaissée échouent tous (`ifail` 5) sans déplacer le solveur (R0 8,5643 m identique) ; même le pas de −0,6 % : le point `dnb084` est un coin (11 marges ≈ 0, `hfact` max, `c_tf_turn` max, `q95` min, `dx_tf_turn_steel` min atteints) ; pas d'infaisabilité établie. Analyse `campagnes/018_densite_fin_pas_fins/analyse.md`. Suite : A-05c4.
- **A-05c4** *(VALIDE (2026-12-07) : campagne 020 analysée, provisoire)* Relâcher `hfact` max (1,2 → 1,5) et `c_tf_turn` max (90 → 150 kA), seuls ou ensemble : les 5 essais (×0,83 à ×0,80) rendent exactement la solution de `dnb084` (R0 8,5643 m, `hfact` 1,2000, `c_tf_turn` 89999,99997 A) ; hypothèse réfutée. Anomalie : tous les descendants de `dnb084` voient le boîtier TF à −0,84 % alors que `dnb084` a une marge de +2,6e-11 ; le redémarrage est suspect → A-05c5. Analyse `campagnes/020_densite_hfact_relache/analyse.md`.
- **A-05c5** *(VALIDE (2026-12-08) : campagne 021 analysée, provisoire)* `rep084` (mêmes paramètres que `dnb084`, départ `dnb084`) est faisable (R0 8,5618 m, −0,03 %) : le redémarrage `depart_de` n'est pas la cause des échecs de 014-020 (il ne reconstruit pas exactement l'état : marges différentes à vecteur solution identique, écart ≤ 4e-4). `s083`, `s0825`, `s080` depuis `dnb086` échouent aussi sans aucun pas (R0 8,5440 m identique) : le blocage sous ×0,84 ne dépend ni de la branche, ni du pas, ni de `hfact`/`c_tf_turn`, ni du redémarrage. Analyse `campagnes/021_verrous_1400_et_redemarrage/analyse.md`.
- **A-05c6** *(VALIDE (2026-12-08) : campagne 022 analysée, provisoire)* Densité ×0,82 depuis `dnb084` en relâchant en même temps PsepBt/qAR (12), Pnet visée (390 MWe), q95 min (2,9) ou les trois : 4/4 `ifail` 5, vecteur solution identique à `dnb084` (aucun pas), alors que les relâchements sont bien pris en compte (marges +0,167, +0,026) : hypothèse réfutée, limite sous ×0,84 toujours non établie. Analyse `campagnes/022_prix_divertor/analyse.md`.
- **A-05c7** *(VALIDE (2026-12-08) : campagne 023 analysée, provisoire)* Les deux nouvelles branches (`p400_pd12` → `a84` : R0 8,3999 m ; `p900` → `b84` : R0 11,7606 m, coût +48,5 %) s'arrêtent aussi à ×0,84, sans aucun pas en dessous. **Explication** : la densité de piédestal est fixée à 0,85 n_GW (défaut PROCESS `f_nd_plasma_pedestal_greenwald`, absent de la base), la séparatrice à 0,5 n_GW, et la contrainte 81 impose n₀ ≥ n_ped ; avec la limite de Greenwald appliquée à la densité linéique, n_line/n_GW ≥ 0,8395. La marge de con081 ne dépend que de f_lim (20 points, 3 campagnes) et s'annule en 0,83950 (`verif_mur_piedestal.py`). Le mur est une incompatibilité des hypothèses d'entrée, pas une limite physique ni un échec du solveur. Analyse `campagnes/023_densite_autres_branches/analyse.md`.
- **A-05c8** *(VALIDE : analyse de 024 le 2026-12-09, provisoire)* Prix de l'hypothèse de piédestal. Seuil confirmé à f_ped 0,75 (zéro con081 0,74250 = analytique, `fp75_075` faisable, `fp75_074` non) ; à f_lim égal, f_ped change R0 de ≤ 0,43 % ; f_ped 0,65 sous ×0,80 bloqué par la borne R0 ≤ 9 m et deux timeouts (`campagnes/024_piedestal_densite/analyse.md`).
- **A-05c9** *(VALIDE : analyse de 025 le 2026-12-09, provisoire)* Piédestal 0,65 avec R0 ≤ 12 m. Seuil prédit 0,6455 atteint (`fp65_066`, `fp65_065` faisables, `fp65_064` non ; zéro con081 0,64550 sur 10 points) ; à 0,66 n_GW R0 10,128 m, coût 823,0 (+45,6 % vs `ref`) ; à 0,65 R0 +30,4 %, coût +52,1 % ; sous f_lim ≈ 0,72, H quitte sa borne (0,964 à 0,65). Continuation `ref` → `ref_fp65` réussie. Contrôles conformes (`campagnes/025_piedestal_r0_libre/analyse.md`). Série densité close.
- **A-05d** *(011 et 013 analysées (provisoire))* Puissance électrique visée : 011 faisable de 100 à 900 MWe (R0 7,10 → 9,43 m, coût 1798 → 330,3 m$/kWh) ; 013 : dernier point faisable 900 MWe (R0 9,427 m, Pfus 2979,65 MW), 925 MWe échoue (`ifail` 5) avec Pfus 2999,93 MW, c'est-à-dire au plafond de 3000 MW du fichier d'entrée, violations ≤ 0,2 % ; branche à faible Pinj jusqu'à 700 MWe en descente (Pinj 159,7 MW, coût −3,3 %), démarrages à froid non concluants. Analyses `campagnes/011_puissance_electrique/analyse.md` et `campagnes/013_puissance_fin_faisabilite/analyse.md`. Suite : A-05d2.
- **A-05d2** *(VALIDE (2026-12-07) : campagne 015 analysée, provisoire)* Plafond de fusion relevé à 4000 MW : faisable de 400 à 1200 MWe (R0 11,743 m, Pfus 3791 MW, Pinj 75 MW, coût 348,6 m$/kWh) ; 925 MWe passe (Pfus 3057 MW > ancien plafond) : l'échec de 013 était dû au plafond du cas. Coût minimal vers 900 MWe (330,3), +5,5 % à 1200 ; 1250 MWe échoue sans déplacement du solveur (Pnet −4 %), 1300+ non informatifs *(correction 2026-12-07 : l'échec à 1250 venait de la borne R0 max = 12 m ; 1250 est faisable, voir A-05d3)*. À 1000 MWe, q95 min 2,5 : R0 −9,7 %, coût −11,9 % (autre branche de chauffage). Analyse `campagnes/015_plafond_fusion/analyse.md`. Suite : A-05d3.
- **A-05d3** *(VALIDE (2026-12-07) : campagne 017 analysée, provisoire)* 22/22 faisables : 1210 à 1250 MWe (R0 11,873 → 12,406 m, coût 349,82 → 357,65, Pfus 3948,7 MW à 1250). **L'échec de 015 à 1250 MWe venait de la borne R0 max = 12 m du cas**, pas du solveur ni de la physique ; un pas de 50 MWe (`r1250`) suffit une fois la borne levée. Bornes du conducteur TF relâchées : R0 −0,12 %, coût +1,1 % (aucun gain). Plafond de fusion (4000 MW) à 1,3 % de marge à 1250 MWe. Analyse `campagnes/017_puissance_1200_1250/analyse.md`. Suite : A-05d4.
- **A-05d4** *(VALIDE (2026-12-07) : campagne 019 analysée, provisoire)* 23/29 faisables : 1300 MWe (R0 13,099 m, coût 370,91) et 1350 MWe (R0 13,839 m, Pfus 4280,6 MW, coût 384,56, +16,4 % au-dessus du minimum de 330,3 à 900 MWe) ; plafonds R0 (25 m) et fusion (8000 MW) non en cause. 1400 MWe : deux essais `ifail` 5, violations < 0,7 % (PsepBt/qAR ou τα/τE), avec `dr_cs` min, `dr_tf_nose_case` min, quench max et `c_tf_turn` max atteintes ; 1450+ non informatifs. Analyse `campagnes/019_puissance_1250_plus/analyse.md`.
- **A-05d5** *(VALIDE (2026-12-08) : campagne 021 analysée, provisoire)* 1375 MWe faisable sans rien relâcher (R0 14,291 m, coût 391,48). 1400 MWe passe avec 4 des 5 bornes relâchées seules (`dr_cs` : R0 14,627 m, coût 402,39 ; quench : 434,87 ; `c_tf_turn` : 492,71 ; `dr_tf_nose_case` : quasi faisable) : pas de mur. **La limite de divertor PsepBt/qAR 10 → 12 donne R0 11,934 m (−18,4 % vs `b1400_dr`) et coût 347,56 (−13,6 %)** ; tout relâcher n'ajoute que −0,4 %. 1450 MWe faisable toutes bornes relâchées (R0 12,399 m). Analyse `campagnes/021_verrous_1400_et_redemarrage/analyse.md`.
- **A-05d6** *(VALIDE (2026-12-08) : campagne 022 analysée, provisoire)* Prix de la limite de divertor PsepBt/qAR (9,5 à 14 au lieu de 10) : 15/15 faisables. À 14 : R0 −2,34 % / coût −3,13 % à 400 MWe, −4,27 % / −6,93 % à 900, −10,18 % / −9,63 % à 1200, **−17,81 % / −14,67 % à 1350**. Le divertor est actif partout mais ne commande la taille qu'au-dessus de ~1200 MWe, quand Psep > PLH devient active (marge 0,539 à 400 MWe, ≈ 0 à 1200-1350) : la fenêtre de Psep se ferme. À 14, le coût entre 900 et 1350 MWe ne remonte plus que de +6,7 % (au lieu de +16,4 %). Analyse `campagnes/022_prix_divertor/analyse.md`.
**Validé si** : pour chaque campagne, un `analyse.md` répond à la question en citant les chiffres de
`resultats.csv` et nomme la contrainte responsable de chaque changement de régime.

#### A-06 · Le « prix » de chaque verrou · P2 · A FAIRE · dépend de A-05
Pour chaque contrainte saturée et chaque borne atteinte de la référence, relâcher la limite de
10 % (une config par limite) et mesurer le gain sur l'objectif (R0) et sur le coût de l'électricité.
C'est un classement *quantitatif* des verrous : lequel rapporterait le plus s'il était levé ?
**Validé si** : `fiches/prix_des_verrous.md` donne un tableau trié, et il est confronté au tableau
qualitatif de `docs/VERROUS.md` (accords et désaccords commentés).

### Couche 1,5D — TORAX

#### A-10 · Reproduire un cas publié de TORAX · P2 · VALIDE (2026-12-14 : cas ITER L-mode de la fig. 6, profils à ≤ 1,5 % de RAPTOR ; `pistes/tokamak/torax/a10_iter_lmode/`)
Le cas ITER hybrid de l'article TORAX (Citrin et al., arXiv 2406.06718), comparé à RAPTOR.
Exemples fournis : `iterhybrid_rampup.py`, `iterhybrid_predictor_corrector.py`. NB : l'exemple
de montée en courant tourne en 38 s ici, mais donne Q ≈ 0,14 en fin de simulation. C'est
normal pour une montée en courant, mais ce n'est pas un scénario de performance : trouver le
bon cas de référence.
**Validé si** : profils et grandeurs globales comparés aux figures de l'article, script commité.
**Fait (2026-12-14)** : le bon cas est l'ITER L-mode de la section V (fig. 6, config au tableau II), pas l'exemple de montée en courant. Courbes RAPTOR et TORAX 2024 lues comme vecteurs dans le PDF (NRMSD publiés retrouvés à 0,01 % près). TORAX 2.0.0 vs RAPTOR : Ti 1,304 %, Te 0,143 %, ne 0,043 %, ψ 0,086 %, q 0,554 %, traces ⟨T⟩ ≤ 1,46 % (`comparaison.json`). P_fus par espèce 14-22 % (comme TORAX 2024, partage α). Calcul : 12 s.
- **A-10b** *(A FAIRE ; P3)* Deux écarts nouveaux de TORAX 2.0.0 face à TORAX 2024 sur le cas A-10 : P_ohm (NRMSD 9,1 %) et ni au bord (0,4294 contre 0,4459e20). Tester l'hypothèse d'une charge moyenne du néon dépendant de Te (Zimp fixe = 10 dans le tableau II) : relancer avec une impureté de charge fixe, si TORAX 2.0.0 le permet, et comparer.
- **A-10c** *(A FAIRE ; P3)* Cas dynamique de la fig. 7 (300 s : montée 3 → 15 MA, plateau, descente ; 20 MW électrons modulés ; f_GW 0,5). Configuration non publiée : la reconstruire depuis le texte, extraire les courbes de la fig. 7 avec `extraire_fig6.py` adapté ; critère : NRMSD < 5 % sur ⟨Te⟩, ⟨Ti⟩ (valeur de l'article).

#### A-11 · Passerelle PROCESS → TORAX · P2 · EN COURS (2026-12-15 00:20) · dépend de A-02, A-10
Script qui transforme un point de fonctionnement PROCESS (R0, a, κ, δ, B0, Ip, densité, chauffage)
en configuration TORAX, puis compare le Q prédit en 0D et en 1,5D. Les écarts disent quelles
hypothèses 0D sont fragiles.
**Validé si** : la passerelle tourne sur SPARC et sur la référence, avec une analyse des écarts.

#### A-12 · Marge L–H de SPARC · P3 · A FAIRE · dépend de A-11
Des travaux de l'EPFL (arXiv 2605.00624) prédisent 26 MW minimum pour SPARC contre 25 MW prévus.
Explorer avec TORAX la sensibilité du scénario SPARC à cette marge.

### Zooms

#### A-20 · Régénération du tritium (TBR) sur la géométrie PROCESS · P3 · A FAIRE · dépend de V-03
Reprendre l'épaisseur et la composition des couvertures d'un point PROCESS, calculer le TBR avec
OpenMC (vérifier d'abord que l'installation par pip fonctionne ; sinon BLOQUE), et comparer à la
valeur supposée par PROCESS.

---

## Veille (au service de la piste A)

### V-01 · Lever les [à vérifier] · P1 · VALIDE (2026-12-08 : relecture achevée ; licences FESTIM Apache-2.0 et PROCESS MIT relues à la source, plus aucun [à vérifier] dans ETAT_DE_L_ART.md ni VERROUS.md)
Trouver une source primaire pour chaque mention **[à vérifier]** de `docs/ETAT_DE_L_ART.md` et
`docs/VERROUS.md`, ou supprimer la mention.
**Validé si** : plus aucun [à vérifier] dans ces fichiers, et chaque remplacement porte un lien.

### V-02 · Relecture croisée de l'état de l'art · P2 · VALIDE (2026-12-14 : 13 corrections, 8 chiffres « non relu » faute d'accès au domaine ; tableau en fin de `docs/SOURCES.md`)
Ouvrir chaque source de `docs/SOURCES.md` et vérifier le chiffre cité. Remplacer les sources secondaires.
**Validé si** : une note « relu le … » en tête du fichier et la liste des corrections dans le journal.

### V-02b · Chiffres de l'état de l'art non relus (domaines bloqués) · P3 · A FAIRE · dépend de V-02
8 mentions *non relu* dans `docs/ETAT_DE_L_ART.md` (PRL NIF, BEST IAEA, DeepMind/TORAX, Proxima 2031, Helion 2028, FIA 57/52/52 %, EUROfusion, et la contradiction 1006 s / 1066 s pour EAST). Domaines listés dans `docs/domaines_a_autoriser.md` : chercher une source ouverte équivalente, sinon attendre l'autorisation. Relire aussi les ajouts de V-02 (exécution différente).

### V-03 · Fiche verrou : tritium · P2 · A FAIRE
TBR requis, inventaire de démarrage, modèles ouverts, au moins 2 cas de référence reproductibles
(géométrie, matériaux, TBR publié). Elle prépare A-20.

### V-07 · Veille du mois · P3 · A RELIRE (veille 2026-12 écrite le 2026-12-01) · récurrente (1re exécution de chaque mois)
Actualités du mois (SPARC, BEST, NIF, ITER, W7-X, Helion, Proxima, UE, nouveaux codes ouverts).
Mettre à jour les sections 2 et 4 de l'état de l'art.

### V-10 · Équilibres MHD 3D après Grad · P3 · A FAIRE
Résumer arXiv 2609.26742, 2610.07304, 2609.24739 et les questions ouvertes. Elle prépare T-01.

---

## Piste B — ConStellaration (secondaire)

Juge déjà branché : `pistes/constellaration/evaluate.py` (environ 2 min par évaluation).

### B-01 · Première solution faisable, problème géométrique · P3 · A FAIRE
Reproduire `optimization_examples/launch_scipy_minimize_geometric_problem.py` (tag v0.2.6) avec un budget
réduit, puis `evaluate.py geometrical ... --update-best`. **Validé si** : score > 0 dans `best/`.

### B-02 · Classement public et méthodes · P3 · A FAIRE
### B-03 · Accès au jeu de données Hugging Face (160 000 frontières) · P3 · A FAIRE

---

## Théorie vérifiable

### T-01 · Reproduire une famille de solutions de Landreman · P3 · A FAIRE · dépend de V-10
Vérification symbolique de (∇×B)×B − ∇p = 0 et ∇·B = 0 (sympy), puis section de Poincaré.

---

## Décisions (Antoine)

### D-01 · Choisir le premier zoom après la couche 0D · A FAIRE · dépend de A-02, A-05, A-06
Selon ce que le « prix des verrous » fait ressortir : transport (TORAX), tritium (OpenMC) ou
divertor. L'agent prépare un comparatif dans `docs/decision_D01.md`.

### D-02 · Accès à Kovari 2014 (PROCESS, partie 1 : physique) · VALIDE (décision d'Antoine 02/12/2026, appliquée le 03/12/2026)
Bloque la fin de A-01 (donc A-05). Le texte de la partie 1 n'est pas récupérable : `scientific-publications.ukaea.uk` est refusé par le proxy de la session, et la copie `scipub.euro-fusion.org` trouvée est la partie 2. Options pour Antoine : (a) autoriser ce domaine dans la politique réseau de l'environnement ; (b) déposer le PDF dans `docs/sources/` ; (c) accepter que les 6 seuils de physique restent « choix du cas, non justifiés » et valider A-01 avec cette mention.

Décision d'Antoine (02/12/2026) :
- Domaine scientific-publications.ukaea.uk (et *.ukaea.uk) autorisé dans l'environnement.
- Sources acceptées en complément : documentation officielle PROCESS (ukaea.github.io/PROCESS),
  ITER Physics Basis (Nucl. Fusion 1999), articles EU-DEMO.
- Un seuil propre au cas d'exemple sans justification trouvée peut être validé avec la mention
  « choix du cas, non justifié dans les sources consultées ».
- Ne jamais committer de PDF d'article dans le dépôt (dépôt public, droits d'auteur).
