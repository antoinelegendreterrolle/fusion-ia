# JOURNAL

Une entrée par exécution, la plus récente en bas. Format dans `CLAUDE.md`.

## 2026-11-29 14:40 — [INIT] Création du dépôt et recherches préliminaires
- Tenté : recherche documentaire sur l'état de la fusion (environ 25 requêtes web), mise en
  place de la structure du dépôt, installation et test du juge ConStellaration.
- Résultat :
  - `docs/ETAT_DE_L_ART.md`, `docs/VERROUS.md` et `docs/SOURCES.md` rédigés.
  - `constellaration==0.2.6` (VMEC++ 0.4.11) installé sous Ubuntu 24.04 / Python 3.13 après
    `apt install libnetcdf-dev`.
  - Test du juge sur la frontière d'exemple officielle : géométrique → score 0 (non faisable,
    feasibility 1,23, élongation max 5,38), en 122 s ; simple_to_build → score 0 (feasibility
    1,05), en 102 s. Le juge fonctionne ; l'exemple sert seulement à montrer le format.
  - huggingface.co n'est pas joignable depuis l'environnement de création (C-03 risque d'être bloqué).
- Conclusion : la piste n°1 est prête à être attaquée (C-01). La phase 1 de compréhension
  démarre avec V-01, V-08 et V-10.
- Statut : dépôt initialisé.
- Suite proposée : C-01 en premier (pour valider toute la chaîne), puis V-01.

## 2026-11-29 17:45 — [INIT-2] Réorientation vers le tokamak numérique
- Tenté : à la demande d'Antoine, la piste principale devient la simulation d'un tokamak par
  couches, avec exploration automatique des configurations. Installation et test de PROCESS
  v3.4.2 et de TORAX 2.0.0. Écriture du moteur de campagnes `pistes/tokamak/campagne.py`.
- Résultat :
  - PROCESS : le cas de référence « large tokamak » converge (solution faisable, 40 à 90 s).
    TORAX : l'exemple de montée en courant ITER tourne en 38 s (Q ≈ 0,14 en fin de montée : ce
    n'est pas un scénario de performance).
  - Campagne 001 (400 → 700 MWe, voir `pistes/tokamak/campagnes/001_continuation_puissance/`) :
    4 configurations faisables par continuation. 600 MWe demandé directement depuis le point
    par défaut échoue, mais converge en une vingtaine de secondes en passant par 500 MWe. Les contraintes toujours
    saturées sont les aimants TF (4 contraintes), la limite de densité, τα/τE et la puissance
    nette ; H = 1,2 et q95 = 3 restent en butée.
  - Bug corrigé : la base PROCESS définit `f_nd_impurity_electrons(13)` deux fois ; le moteur
    remplace désormais toutes les occurrences.
- Conclusion : la chaîne 0D est opérationnelle. Les conclusions physiques restent provisoires
  tant que SPARC et ITER ne sont pas reproduits (A-02, A-03). ConStellaration passe en piste B.
- Statut : DESK restructuré (piste A en tête).
- Suite proposée : A-01 (expliquer la référence), A-02 (SPARC), puis A-05a (champ maximal des aimants).

## 2026-11-30 20:45 — [INIT-3] Calcul sur GitHub Actions
- Tenté : dépôt public, les campagnes sont désormais calculées par GitHub Actions
  (`.github/workflows/campagnes.yml`) et non plus pendant les exécutions de l'agent. Ajout des
  scripts `campagnes_en_attente.sh` et `campagnes_a_analyser.sh`, du statut
  `ATTENTE CALCUL`, de la campagne de test `002_test_ci` et de l'unité S-01.
- Résultat : simulation locale des étapes du workflow sur 002 : 2 configurations faisables,
  `ref` identique à `001/p400` (écart 0 sur R0 et Pfus). Le dossier `runs/` est bien exclu du commit.
- Conclusion : chaîne prête. Reste à vérifier qu'elle fonctionne sur GitHub (S-01).
- Statut : en attente de la mise en place (SETUP.md).
- Suite proposée : S-01, puis A-01 et A-02.

## 2026-12-01 10:00 — [S-01 + V-07] Chaîne CI validée, veille de décembre
- Tenté : analyse de la campagne 002 ; veille mensuelle par recherche web.
- Résultat : S-01 : `002/ref` identique à `001/p400` (R0 8.000000000171037 des deux côtés, Pfus écart relatif ≈ 1e-10), 2 configurations faisables, pas d'ECHEC_CI (`pistes/tokamak/campagnes/002_test_ci/analyse.md`). V-07 : section ajoutée à `docs/ETAT_DE_L_ART.md` ; peu de nouveautés, sources secondaires. Domaine www.ans.org non résolu depuis la session (blocage noté, non contourné).
- Conclusion : la chaîne GitHub Actions est fiable ; la veille doit être relue avec accès aux sources primaires.
- Statut de l'unité : S-01 VALIDE ; V-07 A RELIRE (à relire par une autre exécution).
- Suite proposée : A-01 (comprendre la référence), puis A-02 (SPARC).

## 2026-12-02 00:45 — [A-01] Fiche du cas de référence (v1)
- Tenté : expliquer les 12 contraintes saturées et les 5 bornes atteintes de la campagne 001. V-07 non reprise (déjà faite le 2026-12-01). Aucune installation (inutile pour A-01).
- Résultat : `pistes/tokamak/fiches/reference_large_tokamak.md`. Les définitions (modèle, limite, valeur) viennent du code PROCESS v3.4.2 (`constraints.py`) et de la documentation en ligne. Marges et valeurs viennent de `campagnes/001_continuation_puissance/resultats.jsonl`. Deux faits utiles : la limite de champ TF (icc 25, 14 T) est active mais jamais saturée (marge 0,146 → 0,079 de p400 à p700) ; les contraintes « durée de palier » et « puissance injectée » ne sont saturées qu'à p500-p700 (marges 2,8·10⁻² et 9,5·10⁻² à p400).
- Conclusion : la documentation en ligne de PROCESS donne les modèles mais pas la raison physique des seuils (τα/τE ≥ 5, q95 ≥ 3, H = 1,2, PsepBt/qAR ≤ 10, 7200 s, 750 MPa). Ces points restent [à vérifier] dans la fiche, donc elle ne respecte pas encore « une source par explication ». Lecture d'ensemble provisoire (chaîne non validée) : blocs « aimants TF + solénoïde » et « hypothèses de scénario ».
- Statut de l'unité : A-01 repasse A FAIRE (reprise : sourcer les [à vérifier] avec Kovari 2014 et 2016). A-05 reste bloquée (dépend de A-01 VALIDE).
- Suite proposée : reprendre A-01 (articles Kovari) ; en parallèle A-02 (SPARC), qui n'a pas de dépendance, nécessitera l'installation de PROCESS (`bash scripts/setup.sh process`). V-07 est à relire par une autre exécution.

## 2026-12-02 03:20 — [A-01] Reprise : sourçage avec Kovari 2016 (partie 2)
- Tenté : lever les [à vérifier] de `fiches/reference_large_tokamak.md` avec Kovari 2014 et 2016. Aucune installation.
- Résultat : la partie 2 (arXiv 1601.06147, lue en texte intégral) source 5 lignes : la limite de contrainte est choisie par l'utilisateur (DEMO A : 660 MPa von Mises, tableau 5, contre 750 MPa Tresca ici : le 750 n'est pas justifié par l'article) ; tension de décharge V = 2E/(t_dump·I_op), DEMO A < 20 kV (ici 10 kV) ; quench : T < 150 K dans DEMO A ; marge de température CS décrite mais non appliquée dans DEMO A ; DEMO A utilise Psep/R ≤ 17 MW/m et non PsepBt/(q95·A·R0). La partie 1 (physique) est inaccessible : `scientific-publications.ukaea.uk` refusé (HTTP 403, non contourné), la copie EUROfusion trouvée est la partie 2. Six [à vérifier] restent (τα/τE ≥ 5, q95 ≥ 3, H = 1,2, `i_density_limit`, PsepBt/qAR ≤ 10, 7200 s).
- Conclusion : A-01 ne peut pas être validée sans la partie 1 ; question posée à Antoine (D-02). Entrée ajoutée au CIMETIÈRE.
- Statut de l'unité : A-01 reste A FAIRE (reprise 2).
- Suite proposée : A-02 (SPARC, sans dépendance, nécessite `bash scripts/setup.sh process`) ; V-01. Antoine : répondre à D-02.

## 2026-12-03 00:50 — [A-01] Reprise 3 : fiche du cas de référence validée (provisoire)
- Tenté : lever les 6 [à vérifier] restants de `fiches/reference_large_tokamak.md` avec Kovari 2014 partie 1, désormais accessible (D-02). Aucune installation. V-07 non reprise (déjà faite le 2026-12-01 ; reste A RELIRE).
- Résultat : (1) densité : `i_density_limit = 7` = Greenwald sur densité de ligne, multiplicateur par défaut 1,0 (constraint_variables.py v3.4.2) ; ITER à 0,85 et DEMO A/B à 1,08 dans Kovari 2014 (tableau 6) ; (2) τα/τE ≥ 5 = défaut du code = valeur ITER (τHe/τE = 5, PROCESS 4,58, tableau 5B) ; (3) H : loi n°34 = IPB98(y,2), H = 1,0 ITER / 1,1 DEMO A / 1,3 DEMO B ; plafond 1,2 du cas entre les deux DEMO ; (4) q95 = 3,0 pour ITER et DEMO A, 3,5 pour DEMO B ; (5) 7200 s = 2 h du cas d'étude DEMO 1 (figures 9-10), DEMO A = 1,65 h ; (6) PsepBt/qAR : défaut du code 9,5, cas 10, valeur de référence EU-DEMO non chiffrée par la doc. Restent marqués « choix du cas, non justifié dans les sources consultées » : PsepBt/qAR ≤ 10, justification MHD fine de q95 ≥ 3, 750 MPa, 10 kV, 200 MW injectés, gaine 0,008 m. Un PDF de 2,1 Mo a été téléchargé hors dépôt (non commité).
- Conclusion : la fiche couvre les 12 contraintes et les 5 bornes, avec une source ou la mention de D-02. Elle reste provisoire (règle 3). Constat utile pour A-05/A-06 : le cas est plus prudent que DEMO sur la densité (1,0 contre 1,08 de Greenwald) et sur H (1,2 contre 1,3 de DEMO B) : le « prix » de ces deux hypothèses est un test naturel pour A-05b/c. Un lien causal reste une hypothèse : c_tf_turn et tension de décharge.
- Statut de l'unité : A-01 VALIDE ; D-02 VALIDE ; A-05 débloquée.
- Suite proposée : A-05a (champ max des aimants TF, campagne par continuation), et A-02 (SPARC, installe PROCESS).


## 2026-12-03 03:15 — [A-05a + A-02] Campagnes 003 (champ TF) et 004 (SPARC en évaluation) lancées
- Tenté : unités A-05a (version Nb3Sn) et A-02, toutes deux passées en attente de calcul. PROCESS v3.4.2 installé dans la session pour tester la forme des campagnes. V-07 non reprise (déjà faite le 2026-12-01).
- Résultat :
  - Test local de 003 (5 configurations, scratchpad, non versionné) : ref R0 = 8,000 m, Pfus 2064 MW ; plafond `b_tf_inboard_max` abaissé à 12 T ou relevé à 20 T : R0 = 8,000 m et Pfus 2057 MW dans les deux cas (la limite de 14 T n'est pas saturée, cohérent avec la marge de 001) ; à 11 T : R0 = 8,13 m, Pfus 1665 MW, 12 contraintes saturées. Écart ref/b20 de 0,35 % sur Pfus : bruit de convergence de VMCON, à garder en tête pour l'analyse. Conducteur REBCO (`i_tf_sc_mat = 8`, 20 K) sur la formulation actuelle : échec (code_1, 5,6 s) : le pari HTS exige une autre formulation (nouvelle référence), noté dans DESK (A-05a2).
  - Campagne `003_champ_tf_et_temperature` (23 configurations : plafond de champ 9 → 16/20 T, température de l'hélium TF 3,5 → 6,5 K) poussée.
  - A-02 : Creely et al. 2020 lu en texte intégral (copie libre `resolve.cambridge.org`, PDF hors dépôt) : tableau 1 (R0 1,85 m, a 0,57 m, B0 12,2 T, Ip 8,7 MA, κsep 1,97, δsep 0,54, Paux,max 25 MW, Pfus 140 MW, Q 11) et tableau 2 (H98y2 = 1, <ne> = 3,1e20 m-3, P_RF 11,1 MW, Pohm 1,7 MW, Zeff 1,5, νT 2,5, τE 0,77 s). `references/sparc_IN.DAT` écrit à partir du gabarit officiel `large_tokamak_eval_IN.DAT`, avec les sources en en-tête ; la construction radiale et les aimants sont des choix non publiés, sans effet sur Pfus et Q. Un premier essai local de 5 configurations a échoué sur une validation d'entrée (`p_plant_electric_net_required_mw = 0` hors plage) : corrigé, puis lecture de l'entrée validée par l'analyseur de PROCESS (sans simulation). Campagne `004_sparc_eval` (balayage de q95 3,0-3,8 pour caler Ip sur 8,7 MA, sensibilités alphan, alphat, H = 0,7) poussée sans nouveau test local (budget de 5 configurations épuisé).
- Conclusion : rien à conclure avant les calculs. Risque : la configuration d'évaluation pourrait encore échouer à l'exécution (TF Nb3Sn à 12 T, bornes ixc) ; alors lire l'ECHEC_CI.
- Statut de l'unité : A-05 reste A FAIRE (A-05a ATTENTE CALCUL 003 ; A-05a2 ajoutée) ; A-02 ATTENTE CALCUL (campagne 004).
- Suite proposée : à la prochaine exécution, `bash scripts/campagnes_a_analyser.sh` : analyser 003 puis 004 (comparaison à Pfus 140 MW, Q 11, Ip 8,7 MA, Te 7,3 keV ; fiche `fiches/sparc_0D.md`).

## 2026-12-04 00:15 — [A-02 + A-05a] Campagne 003 analysée, campagne 004 (SPARC) diagnostiquée et relancée
- Tenté : traiter d'abord les campagnes revenues (`campagnes_a_analyser.sh` : 003 et 004). PROCESS v3.4.2 installé (`bash scripts/setup.sh process`) pour reproduire l'échec de 004. V-07 non reprise (déjà faite le 2026-12-01 ; reste A RELIRE, à relire par une autre exécution que celle du 01/12 : non prise ici car A-02 prioritaire).
- Résultat :
  - **003** (`campagnes/003_champ_tf_et_temperature/analyse.md`, provisoire) : la référence n'utilise que 11,9 T de champ crête ; plafond de 12 à 20 T : R0 = 8,000 m, Pfus 2057 MW partout (le plafond n'est pas le verrou) ; sous 12 T, R0 = 9,60 m à 9 T (+20 %) ; hélium TF 4,5 → 6,5 K : Pfus −0,25 %, coût de l'électricité +1,4 % ; 4 configs sous 4,5 K en code_1 (cause inconnue). Limite : R0 est bloqué sur `boundl(3) = 8 m`, donc le gain d'un champ plus élevé n'est pas mesurable ; test local avec la borne à 5 m : R0 = 7,93 m (ref), 7,92 m (15 T) → campagne **005** (R0 libre, 11 configs) poussée.
  - **004** : les 10 configurations ont échoué en code_1 (3-6 s) : `sparc_IN.DAT` plantait PROCESS pour 6 raisons enchaînées (détail au CIMETIÈRE). Après correction, un essai local (1 config, q95 = 3,4) : Ip 8,81 MA, Te 6,8 keV, Pfus 154,7 MW (+10,5 % vs 140), injection 11,14 MW + Pohm 1,31 MW → Q ≈ 12,4 (publié 11). Provisoire : un seul point local, la comparaison officielle viendra de la campagne relancée. Les anciens résultats sont conservés dans `004_sparc_eval/historique_echec_1/`.
  - `campagne.py` : les échecs enregistrent maintenant la dernière ligne de la console (`erreur`).
- Conclusion : le test d'exécution complète d'une config manquait avant la poussée de 004 (leçon au CIMETIÈRE). Le contournement du courant piloté (SPARC est inductif) est artificiel, à signaler dans la fiche SPARC.
- Statut de l'unité : A-02 ATTENTE CALCUL (004 relancée) ; A-05a analysée (003), 005 en attente ; A-05a3 ajoutée (P3).
- Suite proposée : prochaine exécution : `campagnes_a_analyser.sh` → analyser 004 (fiche `fiches/sparc_0D.md`, A-02) puis 005 ; ensuite A-03 (ITER) en réutilisant les 6 corrections de `sparc_IN.DAT`.

## 2026-12-04 00:40 — [A-02] Campagne 004 relancée, analysée : SPARC reproduit à ±10 % (suite de l'entrée précédente)
- Tenté : le robot de calcul a rendu la campagne 004 corrigée pendant l'exécution ; analyse immédiate. Campagne 006 (2 configs) ajoutée pour versionner Ip, Te, τE, Pohm, Pinj (colonnes ajoutées à `campagne.py`, testées sur un MFILE local).
- Résultat : `campagnes/004_sparc_eval/analyse.md`, `fiches/sparc_0D.md`. Au point de calage q95 = 3,44 : Pfus 147,8 MW (+5,6 % vs 140), Q 11,88 (+8,0 % vs 11). Pfus ∝ q95^−3,6 : le test vaut ce que vaut le calage d'Ip (±4 % d'Ip = ±15 % de Pfus). Sensibilités : αT 1,2/1,8 → −15 %/+13 % de Pfus ; H = 0,7 → Q 2,4. 2 configs en code_1 (αn = 0,8 ; q95 = 3,8), cause non capturée.
- Conclusion : critère de A-02 (≤ 15 %) satisfait ; limites : Ip déduit (pas dans le csv), contournement artificiel du courant piloté, ingénierie non publiée. Pas de désaccord avec la publication → pas de PR.
- Statut de l'unité : A-02 VALIDE (provisoire pour le grand tokamak) ; A-02b ATTENTE CALCUL (campagne 006).
- Suite proposée : analyser 005 (R0 libre) et 006 ; A-03 (ITER) avec les corrections de `sparc_IN.DAT` ; V-07 reste à relire.

## 2026-12-04 08:30 — [A-05 + A-02b] Campagnes 005 (champ TF, R0 libre) et 006 (valeurs de calage SPARC) analysées
- Tenté : `campagnes_a_analyser.sh` → 005 et 006 revenues du calcul ; analysées sans rien installer. V-07 non reprise (déjà faite le 2026-12-01 ; reste A RELIRE, sa relecture par une exécution différente n'est pas passée devant ces analyses prioritaires).
- Résultat :
  - **005** (`campagnes/005_champ_tf_r0_libre/analyse.md`, provisoire) : 11/11 faisables. Avec R0 libre, relâcher le plafond de 14 à 20 T donne R0 7,926 → 7,920 m (−0,08 %), et rien au-delà de 15 T (B_pk = 12,21 T, Pfus 2143 MW). Ce qui arrête : courant critique, quench (tension, point chaud), boîtier TF, avec `c_tf_turn` à 90 kA et `dx_tf_turn_steel` à 8 mm sur leurs bornes, puis densité, τα/τE, PsepBt/qAR, Paux 200 MW, q95 et hfact. Vers le bas : plafond 10 T → R0 8,748 m (+9,9 % vs 7,960 m à 12 T). Coût de l'électricité minimal à 11 T (518,6 m$/kWh), comme en 003. Les points ≥ 11 T recoupent 003.
  - **006** (`campagnes/006_sparc_calage/analyse.md`) : q95 = 3,44 → Ip 8,705 MA (publié 8,7), τE 0,764 s (0,77), Pinj 11,12 MW (11,1), Pohm 1,32 MW (1,7, −22 %). Pfus 154,68 MW à q95 = 3,4 : identique à 004 et à l'essai local. Te publié (7,3 keV cité au journal du 03/12) sans source : marqué [à vérifier] dans l'analyse.
  - Fiche `sparc_0D.md` : limite 1 remplacée par les valeurs versionnées. README de la piste : tableau des campagnes mis à jour.
- Conclusion : le plafond de champ n'est pas le verrou de la référence Nb3Sn ; c'est le conducteur (ou ses bornes), puis la physique. Le désaccord avec une publication n'existe pas : pas de PR. Pas de résultat surprenant.
- Statut de l'unité : A-02b VALIDE ; A-05 reste A FAIRE (A-05a analysée ; A-05a4 ajoutée, P2 ; A-05b à A-05d, A-05a2 et A-05a3 restent à faire).
- Suite proposée : A-05a4 (bornes du conducteur) ; A-03 (ITER) pour valider le grand tokamak ; V-07 à relire par une autre exécution.

## 2026-12-04 05:30 — [A-05 + V-01] Campagne 007 (confinement) poussée ; mentions [à vérifier] des docs sourcées
- Tenté : `campagnes_a_analyser.sh` : rien à traiter. V-07 déjà faite ce mois-ci (reste A RELIRE). A-05b : PROCESS v3.4.2 installé pour un test local (3 configurations), puis V-01.
- Résultat :
  - **A-05b** : constat de départ : `hfact` est bloqué sur `boundu(10) = 1,2` dans toutes les configs de 003 et 005. Campagne `007_confinement_hfact` (11 configurations, R0 libre, continuation depuis `ref`) : borne haute de hfact de 0,8 à 1,5. Test local (`ref`, `h1_25`, `h1_3`, faisables) : R0 = 7,926 m à 1,2 (identique à 005/ref), 7,773 m à 1,25, 7,637 m à 1,3 ; Pfus 2143 → 2138 → 2134 MW ; coût de l'électricité 565,1 → 552,0 → 541,1 (provisoire : 3 points locaux, la campagne complète décidera). Poussée sur `main` ; README de la piste mis à jour. Remarque : le DESK parlait de 1,0 à 1,4, la référence étant à 1,2, la campagne couvre 0,8 à 1,5.
  - **V-01** : les 10 mentions [à vérifier] de `docs/ETAT_DE_L_ART.md` (7, dont l'avertissement d'en-tête reformulé) et `docs/VERROUS.md` (3) sont levées, avec des sources lues directement : NIF 300 à 400 MJ du réseau (LLNL, J.-M. Di Nicola) et ratio 100:1 (S&TR 2026) ; JET 69 MJ sur 5 s (WNN) ; IAEA WFO 2026 (ANS) ; STEP/First Light (ANS) ; programme allemand Milestone (ANS) ; PROCESS MIT (GitHub) ; FESTIM Apache-2.0 (OSTI) ; Hermes-3 GPL-3 (arXiv 2303.12131). Correction : le WFO a été diffusé lors de la réunion du 12 novembre (l'article ANS date du 13). Sources ajoutées dans `docs/SOURCES.md`. Limites : une recherche web indique le 18 novembre pour l'annonce First Light sur UKRI, mais www.ukri.org et www.gov.uk ne se résolvent pas depuis la session (domaines à autoriser, ajoutés à `docs/domaines_a_autoriser.md`) ; j'ai retenu la date de l'article ANS (12/11).
- Conclusion : rien de surprenant, pas de PR.
- Statut de l'unité : A-05 ATTENTE CALCUL (campagne 007) ; V-01 A RELIRE.
- Suite proposée : analyser 007 ; A-03 (ITER) ; relecture de V-01, V-07 et V-02 par une autre exécution.

## 2026-12-05 00:15 — [A-05b + A-05b2] Campagne 007 (confinement) analysée ; campagne 008 poussée
- Tenté : `campagnes_a_analyser.sh` → 007 revenue du calcul ; analyse sans rien installer. Les échecs du bas de plage justifient une nouvelle campagne (règle 4). V-07 non reprise (déjà faite ce mois-ci, reste A RELIRE).
- Résultat : `campagnes/007_confinement_hfact/analyse.md` (provisoire). 7/11 faisables. R0 7,926 m (hfact 1,2) → 7,412 m à 1,4 (−6,5 %), coût 565,1 → 523,2 m$/kWh (−7,4 %) ; à 1,1 R0 8,260 m (+4,2 %), coût 594,4 (+5,2 %). Rendements décroissants (−4,0 % de R0 par +0,1 vers 1,15, −2,9 % vers 1,35). Avec borne 1,5 : hfact = 1,472 (borne non atteinte), ⟨β⟩ = 6,00 % saturée : la limite de β prend le relais. Échecs `h1_15`, `h1_0`, `h0_9`, `h0_8` : code_1 en < 5 s, alors que `h1_1` converge à froid : pas une infaisabilité démontrée → CIMETIÈRE + campagne `008_hfact_bas` (18 configs, pas de 0,02 depuis ref, 3 démarrages à froid).
- Conclusion : le confinement est un levier de même ordre que le champ vers le bas, mais saturé par β vers le haut. Aucun désaccord avec une publication : pas de PR.
- Statut de l'unité : A-05b VALIDE (analyse, chaque affirmation citée à `resultats.csv`/`jsonl`) ; A-05b2 ATTENTE CALCUL (campagne 008) ; A-05 reste A FAIRE (A-05a4, A-05c, A-05d).
- Suite proposée : analyser 008 ; A-03 (ITER) pour lever le « provisoire » ; A-05a4 ; relectures V-01, V-02, V-07.

## 2026-12-05 00:50 — [V-01] Relecture partielle des sources ajoutées
- Tenté : rouvrir chaque lien ajouté par V-01 (SOURCES.md) et revérifier le chiffre, sans rien installer.
- Résultat : confirmés à la source : NIF 300 à 400 MJ du réseau (LLNL) et facteur 100 (S&TR mars 2026) ; JET 69 MJ sur 5 s, record précédent 59 MJ, annonce du 9/2/2024, août-octobre 2023 (WNN) ; WFO : réunion du 12/11, 128 pages, 134 → 174 installations, 4,5 Md$, environ 22 Md$ (ANS, article du 13/11) ; STEP jusqu'à 115 M£, contrats de deux ans, cinq domaines, First Light × Central Laser Facility, allumage rapide (ANS 12/11) ; Milestone : SPRIND/BMFTR, 500 M€ jusqu'à 2029, jusqu'à 2,5 Md€ après, dernier jalon = rapport de conception technique (ANS 14/10) ; Hermes-3 : GPL-3, simulations 1D de divertor (arXiv 2303.12131). **Non relues** : licence Apache-2.0 de FESTIM (www.osti.gov ne se résout pas ; l'arXiv 2509.24760 la mentionne pas) et licence MIT de PROCESS (le dépôt ukaea/PROCESS est hors du périmètre GitHub de la session ; la doc ne la donne pas). Remises en [à vérifier] dans `docs/VERROUS.md` ; domaines ajoutés à `docs/domaines_a_autoriser.md`.
- Conclusion : V-01 ne peut pas passer VALIDE tant que ces deux licences ne sont pas relues.
- Statut de l'unité : V-01 reste A RELIRE (relecture partielle).
- Suite proposée : relire les deux licences quand l'accès existe ; A-03 (ITER) ; A-05a4 ; analyser 008.

## 2026-12-05 02:15 — [A-05b2 + A-05b3 + A-05a4] Campagne 008 analysée (échecs = erreur d'entrée) ; campagnes 009 et 010 poussées
- Tenté : `campagnes_a_analyser.sh` → 008 revenue. Analyse, puis diagnostic des 14 échecs : installation de PROCESS v3.4.2 (réussie) pour un essai local de 2 configurations (borne `hfact` 1,0 avec départ 1,1 puis 0,95). V-07 non reprise (déjà faite ce mois-ci, A RELIRE).
- Résultat :
  - `campagnes/008_hfact_bas/analyse.md` (provisoire) : 4/18 faisables (ref 7,926 m ; h116 8,053 ; h112 8,188 ; froid_h115 8,086, cohérents avec 007). Les 14 échecs (2,6-5,2 s) suivent une règle exacte : `hfact` de départ > nouvelle borne. Essai local : `ValueError: x is initially in an infeasible region because at least one x is greater than an upper bound` (pyvmcon). Même cause pour les 4 échecs de 007. Donc pas d'infaisabilité démontrée (règle 4).
  - Essai local hors campagne : borne 1,0, départ 0,95 → faisable, R0 8,792 m, Pfus 1641 MW, Q 21,5, coût 577,6 (149 s) : probablement un autre optimum local que la tendance de 007 (Pfus 2143 MW) ; à vérifier par la campagne 009.
  - `campagne.py` : la colonne `erreur` est maintenant remplie aussi quand un MFILE partiel existe (elle était vide pour 007/008).
  - Campagne `009_hfact_bas_continuation` (24 configs : chaîne 1,18 → 0,6 avec `hfact` de départ sous la borne + 5 démarrages à froid) et campagne `010_tf_bornes_conducteur` (17 configs : A-05a4, `c_tf_turn` max et `dx_tf_turn_steel` min à plafond 20 T) poussées ; 010 non testée localement (analyse syntaxique des params seulement, bornes en direction relâchée, donc sans le piège de 008).
- Conclusion : rien de surprenant côté physique (pas de PR). Leçon de méthode inscrite au CIMETIÈRE : un échec en < 5 s est une erreur d'entrée avant d'être une limite.
- Statut de l'unité : A-05b2 VALIDE (analyse citée à `resultats.csv`, provisoire) ; A-05b3 ATTENTE CALCUL (009) ; A-05a4 ATTENTE CALCUL (010) ; A-05 reste A FAIRE (A-05c, A-05d).
- Suite proposée : analyser 009 puis 010 ; A-03 (ITER, réutiliser les 6 corrections de sparc_IN.DAT) ; A-05c/A-05d ; relectures V-01, V-02, V-07.

## 2026-12-05 11:00 — [A-05b3 + A-05a4] Campagnes 009 (bas de hfact) et 010 (bornes du conducteur TF) analysées
- Tenté : `campagnes_a_analyser.sh` → 009 et 010 revenues du calcul ; analyse sans rien installer (aucun test local nécessaire). V-07 non reprise (déjà faite ce mois-ci, reste A RELIRE).
- Résultat :
  - **009** (`campagnes/009_hfact_bas_continuation/analyse.md`, provisoire) : 24/24 faisables (les échecs de 008 étaient bien une erreur d'entrée). Chaîne 1,2 → 0,6 : R0 7,926 → 11,612 m (+46,5 %), coût 565,1 → 1032,3 m$/kWh (+82,7 %), Pnet = 400 MW partout. Changements de régime : à 0,85 la densité de courant BOP du CS remplace la marge de température du supraconducteur du CS ; à 0,75 τα/τE cesse d'être saturé et `f_nd_alpha_thermal_electron` atteint sa borne basse (0,05). Les démarrages à froid (1,0 à 0,7) donnent un autre optimum local : R0 +0,1 à +1,6 %, mais Pfus ~1650-1720 MW (au lieu de ~2170-2250), Pinj 75 MW (au lieu de 200), coût −6,7 à −8,6 % ; à 0,6 les deux coïncident (11,612 m).
  - **010** (`campagnes/010_tf_bornes_conducteur/analyse.md`, provisoire) : 17/17 faisables. À plafond 20 T, relâcher `c_tf_turn` max (200 kA) ou `dx_tf_turn_steel` min (4 mm) ne rend que −1,3 % de R0 (7,9195 → 7,8158 m en combinant 120 kA et 4 mm) ; `dr_tf_wp_with_insulation` min (0,4 m) prend ensuite le relais ; les mêmes 12 contraintes restent saturées ; le coût varie de moins de 1 %. B_pk n'est pas enregistré dans les sorties : non revérifié.
  - DESK : A-05a4 et A-05b3 VALIDE (provisoire) ; nouvelles unités A-05a5 (B_pk, borne `dr_tf_wp`) et A-05e (critère de coût). README de la piste et CIMETIÈRE mis à jour.
- Conclusion : le plateau de champ de la référence Nb3Sn est structurel (conducteur, quench, boîtier), pas dû aux bornes ; le confinement reste un levier plus fort que le champ vers le bas (+9,2 % de R0 à hfact 1,0). Le critère de minimisation de R0 et celui du coût donnent des machines différentes (009) : point à surveiller. Aucun désaccord avec une publication, rien de surprenant au sens de la règle 9 : pas de PR.
- Statut de l'unité : A-05a4 VALIDE ; A-05b3 VALIDE ; A-05 reste A FAIRE (A-05a5, A-05c, A-05d, A-05e).
- Suite proposée : A-03 (ITER, réutiliser les 6 corrections de sparc_IN.DAT) pour lever le « provisoire » ; A-05d (puissance électrique jusqu'à la perte de faisabilité) ; relectures V-01, V-02, V-07.

## 2026-12-06 00:35 — [A-05d] Campagne 011 (puissance électrique jusqu'à la perte de faisabilité) poussée
- Tenté : `campagnes_a_analyser.sh` : rien à analyser (001-010 toutes analysées). V-07 non reprise (déjà faite ce mois-ci, reste A RELIRE). A-05d (P1) : conception de la campagne, sans installer PROCESS (bornes toutes modifiées en direction relâchée, leçon de 008 ; `p400` est identique à `001/p400`, ce qui sert de contrôle de la chaîne).
- Résultat : `campagnes/011_puissance_electrique/campagne.json` : 39 configurations par continuation depuis `p400` : série p (500 à 2000 MWe, pas de 100, R0 max 12 m), série L (mêmes puissances, R0 max 20 m : sépare la taille imposée de la physique), série d (350 à 100 MWe, pas de 50, R0 min 8 → 5 m). Poussée sur `main`, calcul par GitHub Actions. Non testée localement (aucun résultat à citer).
- Conclusion : rien à conclure avant le retour du calcul.
- Statut de l'unité : A-05d ATTENTE CALCUL (campagne 011) ; A-05 reste A FAIRE (A-05a5, A-05c, A-05e).
- Suite proposée : analyser 011 (règle 4 : si une chaîne casse, la relancer par pas plus fins avant de parler d'infaisabilité) ; A-03 (ITER) pour lever le « provisoire » ; A-05c ; relectures V-01, V-02, V-07.

## 2026-12-06 01:15 — [A-03] ITER en 0D : `iter_IN.DAT` écrit, campagne 012 poussée
- Tenté : lecture des sources accessibles (iter.org Loarte 2025 ; IAEA FEC 2008 Hawryluk IT/1-2 ; TORAX arXiv) ; fire.pppl.gov, idus.us.es, ANU, QST : refusés ou 403 (ajoutés à `docs/domaines_a_autoriser.md`). PROCESS v3.4.2 installé (`setup.sh process`). `references/iter_IN.DAT` construit à partir de `sparc_IN.DAT` (6 corrections conservées), épaisseurs du grand tokamak. Essais locaux : 6 configurations en tout.
- Résultat :
  - Sourcés : R0 6,2 m, B ≤ 5,3 T, Ip ≤ 15 MA, volume > 800 m³, Pfus 500 MW, Pheat ≤ 50 MW, H98 = 1, q95 ≥ 3, courant non inductif ~ 35 % (Loarte 2025) ; densité 0,85 nGW, Q = 10 avec 40 MW de chauffage, τE = 3,8 s, 73 MW installés (Hawryluk 2008). **Non lus** (marqués [à vérifier] dans le fichier) : a = 2,0 m, κsep 1,85, δsep 0,49, profils, Te, Zeff.
  - v1 en échec (division par zéro du bloc CD, f_non_inductive 0,2 < bootstrap) → CIMETIÈRE ; avec 0,35 : faisable.
  - Essai local q95 = 2,85, Pinj 51,3 MW : Ip 15,06 MA, **Pfus 650 MW (+30 %), Q 12,5 (+25 %)**, τE 2,42 s (publié 3,8 s à 40 MW : non comparable tel quel), Te 9,6 keV. À 42 MW injectés : Pfus 607 MW, Q 14,1. Hors du critère de 15 %.
  - Campagne `012_iter_eval` (20 configurations : q95, chauffage, profils, densité, hélium, impuretés, hfact) poussée pour expliquer l'écart terme par terme (critère A-03).
- Conclusion : rien d'établi avant l'analyse ; un écart de +25-30 % est plausiblement dû aux profils et à la densité non publiés, pas à un désaccord avec une publication (pas de PR pour l'instant).
- Statut de l'unité : A-03 ATTENTE CALCUL (campagne 012) ; A-05d ATTENTE CALCUL (campagne 011).
- Suite proposée : analyser 011 et 012 ; si l'écart demeure, compléter les paramètres ITER avec un accès aux domaines listés.

## 2026-12-06 12:00 — [A-05d + A-03 + A-05c] Campagnes 011 et 012 analysées ; campagnes 013 et 014 poussées
- Tenté : `campagnes_a_analyser.sh` → 011 et 012 revenues du calcul ; analyse sans rien installer (aucun test local nécessaire). V-07 non reprise (déjà faite ce mois-ci, reste A RELIRE). Puis conception de 013 (suite de A-05d) et de 014 (A-05c). Nom et défaut du paramètre de limite de densité vérifiés dans la doc PROCESS (`f_nd_plasma_electron_limit_max`, défaut 1,0).
- Résultat :
  - **011** (`campagnes/011_puissance_electrique/analyse.md`, provisoire) : 17/39 faisables. Faisable de 100 à 900 MWe : R0 7,102 → 9,427 m, coût 1798 → 330,3 m$/kWh, capex 9103 → 14400 M$ (économie d'échelle, plate de 800 à 900 : −0,7 %). Pinj à la limite de 200 MW de 100 à 700 MWe (critère R0), puis 78,7 MW à 800 (régime de faible chauffage, coût −15,6 %, 690 s de calcul). p1000 : `ifail` 5, PsepBt/qAR (−0,309) puis Pnet (897 MW) les plus violées, mais pas de conclusion d'infaisabilité (un seul pas de +100 MWe, règle 4) ; p1100+ = valeurs de l'entrée de base, non informatifs. p500-p700 reproduisent 001 (R0 à 0,005 % près). Correction : p400 n'est pas identique à 001/p400 (borne R0 min relâchée : 7,926 contre 8,000 m).
  - **012** (`campagnes/012_iter_eval/analyse.md`, provisoire) : 20/20. À Ip 15,06 MA : Pfus 649,8 MW (+30,0 %), Q 12,48 (+24,8 %). À q95 = 3,0 : Ip 14,31 MA, Pfus 545,4 MW (+9,1 %), Q 10,64 (+6,4 %). Les entrées non lues déplacent Pfus de +60,9 % (alphan 0,3), +51,7 % (alphat 1,5), −12,0 à +19,6 % (impuretés), −8,4 à +10,2 % (hfact 0,90-0,95). A-03 non validé (point au courant publié hors tolérance ; point dans la tolérance sur paramètres non lus).
  - Campagne **013** (22 configurations : pas de 25 MWe de 900 à 1075, démarrages à froid à 600/900/1000, remontée de p900 à 400 par 100 MWe, q95 min à 2,5 à 1000 MWe) et campagne **014** (14 configurations, A-05c : q95 min 2,75 → 2,0 et facteur de densité 0,6 → 2,0) poussées, non testées localement.
- Conclusion : 900 MWe est le dernier point faisable connu du grand tokamak, la perte de faisabilité à 1000 est à confirmer. Le coût à basse puissance est un majorant (critère R0 → Pinj 200 MW). ITER : l'écart est compatible avec les entrées inconnues ; pas de désaccord établi avec une publication, donc pas de PR (règle 9) ; le grand tokamak reste provisoire.
- Statut de l'unité : A-05d ATTENTE CALCUL (campagne 013) ; A-05c ATTENTE CALCUL (campagne 014) ; A-03 A FAIRE (non validé) ; nouvelle unité A-03b.
- Suite proposée : analyser 013 et 014 ; A-03b (a, κ95, δ95, profils d'ITER ; domaines à demander) ; A-05a5, A-05e ; relectures V-01, V-02, V-07.

## 2026-12-06 18:00 — [A-05d + A-05c] Campagnes 013 et 014 analysées ; campagnes 015 et 016 poussées
- Tenté : `campagnes_a_analyser.sh` → 013 et 014 revenues du calcul ; analyses sans rien installer (aucun test local). V-07 non reprise (déjà faite ce mois-ci, reste A RELIRE). Puis conception de 015 (suite de A-05d) et 016 (suite de A-05c), non testées localement (paramètres déjà utilisés par 013 et 014 ; liens `depart_de` vérifiés par script).
- Résultat :
  - **013** (`campagnes/013_puissance_fin_faisabilite/analyse.md`, provisoire) : 11/22 faisables ; chaîne p400-p900 reproduit 011 (R0 9,4268 m à 900 MWe). `f925` : `ifail` 5 mais quasi faisable (Pnet 924,73 MW, violations ≤ 0,16 %) avec Pfus 2999,93 MW = plafond `p_fusion_total_max_mw` = 3000 MW du fichier d'entrée (choix du cas, non physique) ; `f950+`, `f1000_q25` et démarrages à froid (même à 600 MWe) non informatifs. Branche à faible Pinj en descente jusqu'à 700 MWe (Pinj 159,7 MW, coût 381,03 contre 394,03 m$/kWh, −3,3 % ; R0 +0,23 %), coïncidence avec la montée à 600 MWe et au-dessous : hystérésis.
  - **014** (`campagnes/014_densite_q95/analyse.md`, provisoire) : 11/14. Limite de densité ×1,2 : R0 −8,0 %, coût −11,6 % ; ×2,0 : −17,7 % / −20,2 % (β dès ×1,4, puis champ TF crête et charge neutronique au mur) ; q95 min 2,25 : R0 −6,0 %, coût −11,4 % (B0 −21,6 %), puis `dr_tf_wp_with_insulation` min et β (⟨β⟩ 8,04 % à q95 libre = 2,22). ×0,9 faisable (R0 +5,2 %, coût +8,9 %) ; ×0,8 : échec sans déplacement du solveur, ×0,7 et ×0,6 non informatifs.
  - Campagne **015** (21 configurations, plafond de fusion 4000 MW, 900 → 1500 MWe, `g1000_q25`) et campagne **016** (16 configurations, densité ×0,9 → ×0,7 par pas de 0,02 et départs à densité abaissée) poussées. CIMETIÈRE complété (2 entrées).
- Conclusion : la fin de faisabilité à ~900-925 MWe tient probablement au plafond de fusion de 3000 MW du cas, pas à la physique (à confirmer par 015). Aucun désaccord avec une publication, rien de surprenant au sens de la règle 9 : pas de PR. Le grand tokamak reste provisoire (A-03).
- Statut de l'unité : A-05c VALIDE pour la partie 014 (analyse citée à `resultats.csv`/jsonl, provisoire) ; A-05d idem pour 013 ; nouvelles unités A-05c2 (ATTENTE CALCUL 016) et A-05d2 (ATTENTE CALCUL 015) ; A-05 reste A FAIRE (A-05a5, A-05e, A-05c2, A-05d2).
- Suite proposée : analyser 015 et 016 ; A-03b (a, κ95, δ95, profils d'ITER ; domaines à demander) ; A-05a5, A-05e ; relectures V-01, V-02, V-07.

## 2026-12-07 00:55 — [A-05d2 + A-05c2] Campagnes 015 et 016 analysées ; campagnes 017 et 018 poussées
- Tenté : `campagnes_a_analyser.sh` → 015 et 016 revenues du calcul ; analyses sans rien installer (aucun test local). V-07 non reprise (déjà faite ce mois-ci, reste A RELIRE). Puis conception de 017 (suite de A-05d2) et 018 (suite de A-05c2) en branches parallèles depuis le dernier point faisable (leçon des 011, 013, 014), liens `depart_de` vérifiés par script, non testées localement.
- Résultat :
  - **015** (`campagnes/015_plafond_fusion/analyse.md`, provisoire) : 15/21 faisables. Contrôle p400-p900 = 013 (à 0,03 %). Plafond relevé : g925 faisable avec Pfus 3057,5 MW (> ancien plafond de 3000 MW) : l'échec de 013 venait du plafond du cas. Faisable jusqu'à 1200 MWe (R0 11,743 m, Pfus 3791,1 MW, Pinj 75,0 MW = `p_hcd_primary_extra_heat_mw`, Q 49,3, coût 348,6 m$/kWh, capex 21383 M$) ; coût minimal vers 900-925 MWe (330,3-330,8), +5,5 % à 1200. À 1150-1200 MWe, `c_tf_turn` min (65 kA) et cuivre max atteints ; hfact descend à 0,859. g1250 : `ifail` 5 sans déplacement du solveur (Pnet −4 %), g1300+ non informatifs. g1000_q25 : R0 8,983 m (−9,7 %), coût 295,6 (−11,9 %), avec bascule de branche de chauffage (Pinj 200 MW).
  - **016** (`campagnes/016_densite_bas_fin/analyse.md`, provisoire) : 6/16 faisables. Contrôle ref et dnb0_90 = 014. Chaîne : +1,2 % de R0 par pas de 0,02 jusqu'à ×0,86 (R0 8,544 m, coût 642,8) ; à ×0,84 bascule sur la branche à faible chauffage (Pinj 75,1 MW, Pfus 1637 MW) : R0 8,564 m (+8,1 % vs ref), coût 571,1 (+1,1 %). ×0,82 : `ifail` 5, solveur non déplacé, densité violée de 2,4 % ; ×0,80 et au-delà non informatifs ; les essais à densité de départ abaissée partaient du mauvais point.
  - Campagne **017** (22 configurations : chaîne p400-g1200 de contrôle, pas de 10 MWe de 1210 à 1250, s1225, r1250 avec R0 max 15 m, r1250_cond avec bornes du conducteur TF relâchées) et campagne **018** (12 configurations : chaîne jusqu'à dnb084 puis ×0,835 / 0,83 / 0,825 / 0,82 en parallèle, deux départs à densité abaissée) poussées. README, CIMETIÈRE (2 entrées) complétés.
- Conclusion : dans ce modèle, aucun plafond de puissance n'apparaît avant 1200 MWe ; les limites d'ingénierie TF/CS saturent partout et l'économie d'échelle s'arrête vers 900 MWe. La limite de densité baisse sans grand coût sur la branche à faible chauffage. Les fins de faisabilité (1250 MWe, ×0,82) ne sont pas encore établies (règle 4). Aucun désaccord avec une publication, rien de surprenant au sens de la règle 9 : pas de PR. Le grand tokamak reste provisoire (A-03).
- Statut de l'unité : A-05d2 VALIDE ; A-05c2 VALIDE (analyses citées à `resultats.csv`/jsonl, provisoire) ; nouvelles unités A-05c3 (ATTENTE CALCUL 018) et A-05d3 (ATTENTE CALCUL 017) ; A-05 reste A FAIRE (A-05a5, A-05c3, A-05d3, A-05e).
- Suite proposée : analyser 017 et 018 ; A-03b (a, κ95, δ95, profils d'ITER ; domaines à demander) ; A-05a5, A-05e (critère de coût, la branche à faible chauffage y gagne) ; relectures V-01, V-02, V-07.

## 2026-12-07 02:15 — [A-05d3 + A-05c3] Campagnes 017 et 018 analysées ; campagnes 019 et 020 poussées
- Tenté : `campagnes_a_analyser.sh` → 017 et 018 revenues du calcul ; analyses sans rien installer (aucun test local). V-07 non reprise (déjà faite ce mois-ci, reste A RELIRE). Puis conception de 019 (suite de A-05d3) et 020 (suite de A-05c3), liens `depart_de` vérifiés par script, non testées localement.
- Résultat :
  - **017** (`campagnes/017_puissance_1200_1250/analyse.md`, provisoire) : **22/22 faisables**. Contrôle p400/p900/g1200 = 015 (R0 à 0,01 %). e1210 à e1250 : R0 11,873 → 12,406 m, coût 349,82 → 357,65, Pfus 3822 → 3948,7 MW ; `r1250` (1 pas de 50 MWe) = `e1250` à 0,001 % sur R0. **Cause de l'échec de 015 à 1250 MWe : la borne R0 max = 12 m du cas** (R0 12,406 m à 1250 MWe). Bornes du conducteur TF relâchées (`r1250_cond`) : R0 −0,12 %, coût +1,1 %, aucun gain. Plafond de fusion 4000 MW à 1,3 % de marge à `e1250`.
  - **018** (`campagnes/018_densite_fin_pas_fins/analyse.md`, provisoire) : 6/12 faisables ; chaîne de contrôle = 016. Les 4 pas de ×0,835 à ×0,82 depuis `dnb084` et les 2 départs abaissés échouent (`ifail` 5) avec R0 8,5643 m identique : même le pas de −0,6 % ne bouge pas, `dnb084` est un coin (11 marges < 1e-7 ; `hfact` max, `c_tf_turn` max, `q95` min, `dx_tf_turn_steel` min atteintes). Pas d'infaisabilité établie.
  - Campagne **019** (29 configurations : chaîne de contrôle jusqu'à e1250 puis R0 max 25 m, plafond de fusion 8000 MW, branches 1300/1350/1400 et chaîne de 50 MWe jusqu'à 1600) et **020** (15 configurations : chaîne jusqu'à dnb084 puis `hfact` max 1,5 et/ou `c_tf_turn` max 150 kA, densité ×0,83 à ×0,74) poussées. README, CIMETIÈRE (2 entrées : borne R0 max prise pour un échec du solveur ; pas fins sans effet) et DESK (correction de A-05d2) complétés.
- Conclusion : dans ce modèle, aucune perte de faisabilité en puissance jusqu'à 1250 MWe ; **l'« infaisabilité » de 015 était une borne de l'entrée, pas un verrou** (leçon : comparer la solution aux bornes du cas avant d'interpréter un échec). La limite de densité sous ×0,84 reste non établie : hypothèse `hfact` max testée par 020. Aucun désaccord avec une publication, rien de surprenant au sens de la règle 9 : pas de PR. Le grand tokamak reste provisoire (A-03).
- Statut de l'unité : A-05d3 VALIDE ; A-05c3 VALIDE (analyses citées à `resultats.csv`/jsonl, provisoire) ; nouvelles unités A-05c4 (ATTENTE CALCUL 020) et A-05d4 (ATTENTE CALCUL 019) ; A-05 reste A FAIRE (A-05a5, A-05c4, A-05d4, A-05e).
- Suite proposée : analyser 019 et 020 ; A-03b (a, κ95, δ95, profils d'ITER ; domaines à demander) ; A-05a5, A-05e ; relectures V-01, V-02, V-07.

## 2026-12-07 04:50 — [A-05d4 + A-05c4] Campagnes 019 et 020 analysées ; campagne 021 poussée
- Tenté : `campagnes_a_analyser.sh` → 019 et 020 revenues du calcul ; analyses sans rien installer (aucun test local). V-07 non reprise (déjà faite ce mois-ci, reste A RELIRE). Puis conception de 021 (36 configurations, suite des deux unités), liens `depart_de` vérifiés par script, non testée localement.
- Résultat :
  - **019** (`campagnes/019_puissance_1250_plus/analyse.md`, provisoire) : 23/29 faisables. Contrôles = 015 et 017 (R0 à 0,003 % près au pire). Faisable jusqu'à 1350 MWe : R0 13,839 m, Pfus 4280,6 MW, coût 384,56 (+16,4 % vs le minimum 330,3 à 900 MWe) ; plafonds R0 25 m et fusion 8000 MW non en cause. 1400 MWe : `f1400` et `h1400` `ifail` 5, solveur déplacé (R0 14,85 m), violations < 0,7 % (PsepBt/qAR −0,68 % ou τα/τE −0,09 %), avec `dr_cs` min, `dr_tf_nose_case` min (0,05 m contre 0,48 m à 1350), quench max et `c_tf_turn` max atteintes. `h1450` à `h1600` non informatifs (départ rejeté).
  - **020** (`campagnes/020_densite_hfact_relache/analyse.md`, provisoire) : 6/15 faisables (chaîne de contrôle = 018). Les 5 essais avec `hfact` max 1,5 et/ou `c_tf_turn` max 150 kA donnent exactement la solution de `dnb084` (`hfact` 1,2000, `c_tf_turn` 89999,99997 A) : hypothèse de A-05c4 réfutée. Anomalie relevée : leurs violations (boîtier TF −0,84 %, courant critique TF −0,16 %) n'existent pas dans `dnb084` (marges +2,6e-11 et +2,9e-10) : le redémarrage `depart_de` est suspect.
  - Campagne **021** (36 configurations) : chaîne puissance p400 → h1350 (17), 1375 et 1400 MWe avec chaque borne relâchée seule ou toutes (8), 1450 depuis le cas relâché ; chaîne densité ref → dnb084 (6), `rep084` (test du redémarrage), `s083`/`s0825`/`s080` depuis `dnb086`. README et CIMETIÈRE (2 entrées) complétés.
- Conclusion : le plafond de puissance du modèle 0D se situe entre 1350 et 1400 MWe et ressemble à l'ingénierie (solénoïde, nez du boîtier TF, courant par spire) plus qu'à la physique ; à tester. Sur la densité, ni `hfact` ni `c_tf_turn` n'expliquent le blocage : si `rep084` échoue, une partie des « échecs » de 014 à 020 serait un artefact de la méthode de continuation (grande conséquence pour les conclusions). Aucun désaccord avec une publication, rien de surprenant au sens de la règle 9 : pas de PR. Le grand tokamak reste provisoire (A-03).
- Statut de l'unité : A-05d4 VALIDE ; A-05c4 VALIDE (analyses citées à `resultats.csv`/jsonl, provisoire) ; nouvelles unités A-05c5 et A-05d5 (ATTENTE CALCUL 021) ; A-05 reste A FAIRE (A-05a5, A-05c5, A-05d5, A-05e).
- Suite proposée : analyser 021 ; A-03b (a, κ95, δ95, profils d'ITER ; domaines à demander) ; A-05a5, A-05e ; relectures V-01, V-02, V-07.

## 2026-12-08 00:45 — [A-05d5 + A-05c5] Campagne 021 analysée ; campagne 022 poussée
- Tenté : `campagnes_a_analyser.sh` → 021 revenue du calcul ; analyse sans rien installer (aucun test local). V-07 non reprise (faite le 2026-12-01, ce mois-ci ; reste A RELIRE). Puis conception de 022 (42 configurations, suites A-05d6 et A-05c6), liens `depart_de` vérifiés par script, non testée localement (paramètres tous déjà utilisés par 014 et 021).
- Résultat (`pistes/tokamak/campagnes/021_verrous_1400_et_redemarrage/analyse.md`, provisoire) : 32/36 faisables ; contrôles = 019 et 020 (R0 à 0,003 % près).
  - Puissance : 1375 MWe faisable sans rien relâcher (R0 14,291 m, coût 391,48). 1400 MWe faisable avec `dr_cs` min 0,2 m (R0 14,627 m, coût 402,39), quench max 200 s (14,718 m, 434,87) ou `c_tf_turn` max 150 kA (14,872 m, 492,71) ; `dr_tf_nose_case` 0,02 m : `ifail` 5 quasi faisable (violations ≤ 0,07 %). **PsepBt/qAR max 10 → 12 : R0 11,934 m, coût 347,56 à 1400 MWe (−18,4 % et −13,6 % vs `b1400_dr`)** ; même effet à 1375 MWe (−18,5 %, −13,6 %) ; tout relâcher : R0 11,881 m (−0,4 % de plus) ; 1450 MWe faisable toutes bornes relâchées (R0 12,399 m, coût 361,16).
  - Densité : `rep084` faisable (R0 8,5618 m, −0,03 % vs `dnb084`) → le redémarrage n'est pas en cause ; `s083`, `s0825`, `s080` depuis `dnb086` immobiles (densité violée −3,61 / −4,24 / −7,50 %). Le redémarrage ne reconstruit pas exactement l'état (à x identique, marge du boîtier TF +9e-12 dans `dnb086`, +4,4e-4 dans `s083`).
  - Campagne **022** : chaîne p400 → h1350 (17), limite PsepBt/qAR à 9,5 / 11 / 12 / 14 depuis p400, p900, g1200, h1350 (15), chaîne ref → dnb084 (6), densité ×0,82 avec PsepBt/qAR 12, Pnet 390 MWe, q95 min 2,9 ou les trois (4). README, CIMETIÈRE (2 entrées), DESK complétés.
- Conclusion : au-dessus de ~1375 MWe, la taille du grand tokamak est fixée par la limite d'évacuation de puissance au divertor (seuil de 10 = choix du cas), bien plus que par les bornes d'ingénierie des bobines. C'est cohérent avec `docs/VERROUS.md` (divertor ★★★) : pas de désaccord avec une publication, résultat provisoire, donc pas de PR (règle 9). La limite de densité sous ×0,84 reste non établie.
- Statut de l'unité : A-05d5 VALIDE ; A-05c5 VALIDE (analyse citée à `resultats.csv`/jsonl, provisoire) ; nouvelles unités A-05d6 et A-05c6 (ATTENTE CALCUL 022) ; A-05 reste A FAIRE (A-05a5, A-05c6, A-05d6, A-05e).
- Suite proposée : analyser 022 (prix du divertor selon la puissance) ; A-06 pourra s'appuyer sur ces mesures ; A-03b (ITER) ; A-05a5, A-05e ; relectures V-01, V-02, V-07.

## 2026-12-08 00:55 — [V-01] Relecture achevée : licences FESTIM et PROCESS
- Tenté : relire à la source les deux dernières mentions [à vérifier] de `docs/VERROUS.md` (laissées par la relecture partielle du 2026-12-05, exécution différente), par `curl` des fichiers de licence publics.
- Résultat : FESTIM : `LICENSE` du dépôt festim-dev/FESTIM = Apache License 2.0 (https://raw.githubusercontent.com/festim-dev/FESTIM/main/LICENSE). PROCESS : `LICENSE` absent (HTTP 404) mais `LICENSE.txt` de la v3.4.2 = MIT License, et `license = "MIT"` dans `pyproject.toml` (https://raw.githubusercontent.com/ukaea/PROCESS/v3.4.2/LICENSE.txt). Les deux chiffres cités étaient justes ; mentions remplacées par les liens. `grep "à vérifier"` : 0 dans `docs/ETAT_DE_L_ART.md` et `docs/VERROUS.md`.
- Conclusion : critère de V-01 rempli (plus aucun [à vérifier], chaque remplacement porte un lien).
- Statut de l'unité : V-01 VALIDE.
- Suite proposée : relectures V-02 et V-07 (par une autre exécution que leurs auteurs) ; analyser 022.

## 2026-12-08 12:00 — [A-05d6 + A-05c6] Campagne 022 analysée ; campagne 023 poussée
- Tenté : `campagnes_a_analyser.sh` → 022 revenue du calcul ; analyse sans rien installer (aucun test local). V-07 non reprise (faite le 2026-12-01, ce mois-ci ; reste A RELIRE). Puis conception de 023 (23 configurations, suite A-05c7), liens `depart_de` vérifiés par script, non testée localement (paramètres tous déjà utilisés par 021-022).
- Résultat (`pistes/tokamak/campagnes/022_prix_divertor/analyse.md`, provisoire) : 38/42 faisables ; contrôles = 021 (R0 7,92605 / 9,42683 / 11,7429 / 13,8392 m ; `dnb084` 8,56428 m).
  - Divertor (15/15 faisables) : PsepBt/qAR 10 → 14 donne R0 −2,34 % / coût −3,13 % à 400 MWe, −4,27 % / −6,93 % à 900, −10,18 % / −9,63 % à 1200, −17,81 % / −14,67 % à 1350 MWe. À 1350 MWe, le premier pas (→ 11) rend déjà −10,54 %. Limite abaissée à 9,5 : +0,21 % / +0,56 % / +5,94 % de R0. Mécanisme : la marge de Psep > PLH vaut 0,539 (400), 0,149 (900), ≈ 0 (1200, 1350) ; au-dessus de ~1200 MWe, Psep est coincée entre seuil de mode H et limite de divertor ; relâcher le divertor détend Psep > PLH. À 14, le coût ne remonte plus que de +6,7 % entre 900 et 1350 MWe (au lieu de +16,4 %).
  - Densité : `c082_pd12`, `c082_p390`, `c082_q29`, `c082_all` : `ifail` 5, vecteur solution identique à `dnb084` (aucun pas) alors que les relâchements sont pris en compte. Hypothèse de A-05c6 réfutée.
  - Campagne **023** : chaîne p400 → p900 (6), `p400_pd12`, puis densité ×0,95 → ×0,84 et ×0,82 / ×0,80 en parallèle depuis `p400_pd12` (branche a) et depuis `p900` (branche b) (16). README, CIMETIÈRE (1 entrée), DESK complétés.
- Conclusion : le divertor est le verrou dominant du grand tokamak **au-dessus de ~1200 MWe seulement** ; à 400 MWe (point de la référence) il pèse près de 8 fois moins sur R0. Le classement des verrous de A-06 dépendra donc de la puissance visée (à mesurer à 400 et à ~1350 MWe). Cohérent avec `docs/VERROUS.md` (divertor ★★★), qui ne dit rien de la dépendance en puissance : pas de désaccord avec une publication, résultat provisoire, donc pas de PR (règle 9). La limite de densité sous ×0,84 reste non établie.
- Statut de l'unité : A-05d6 VALIDE ; A-05c6 VALIDE (analyse citée à `resultats.csv`/jsonl, provisoire ; hypothèse réfutée) ; nouvelle unité A-05c7 (ATTENTE CALCUL 023) ; A-05 reste A FAIRE (A-05a5, A-05c7, A-05e).
- Suite proposée : analyser 023 ; A-06 à deux puissances (400 et 1350 MWe) ; A-03b (ITER) ; A-05a5, A-05e ; relectures V-02, V-07.

## 2026-12-08 04:15 — [A-05c7] Campagne 023 analysée : le mur de densité à ×0,84 est expliqué ; campagne 024 poussée
- Tenté : `campagnes_a_analyser.sh` → 023 revenue du calcul ; analyse sans rien installer. V-07 non reprise (faite le 2026-12-01, ce mois-ci). Comme les deux nouvelles branches butaient au même ×0,84, recherche d'une cause commune : marge de la contrainte 81 (n₀ ≥ n_piédestal) en fonction de f_lim sur les jsonl de 016, 022, 023, puis lecture du source PROCESS v3.4.2 (raw.githubusercontent.com : `physics_variables.py`, `constraints.py`, `plasma_profiles.py`, `input.py` ; l'API GitHub n'est pas accessible pour ce dépôt). Script `campagnes/023_densite_autres_branches/verif_mur_piedestal.py`. Conception de 024 (24 configurations), liens `depart_de` vérifiés par script, variable `f_nd_plasma_pedestal_greenwald` vérifiée dans la table d'entrée de PROCESS (plage 0,1-1,5), non testée localement.
- Résultat (`pistes/tokamak/campagnes/023_densite_autres_branches/analyse.md`, provisoire) : 17/23 faisables ; contrôles = 022 (`p400` 7,926059, `p900` 9,426833, `p400_pd12` 7,828459 m). `a84` R0 8,3999 m (+7,30 % vs `p400_pd12`, coût −0,11 %) ; `b84` R0 11,7606 m (+24,76 %, coût +48,48 % vs `p900`), `hfact` 0,8507 (non saturé, τα/τE active). Les 6 essais sous ×0,84 : aucun pas. **Marge de con081 = fonction de f_lim seule** (écart 3,4e-10 entre branches, 20 points), linéaire, zéro en f_lim = 0,83950 ; seuil analytique 0,94 × 0,85 + 0,06 × (0,85 + 0,5)/2 = 0,8395 (piédestal 0,85 n_GW par défaut PROCESS, séparatrice 0,5 n_GW, ρ_ped 0,94, Greenwald sur la densité linéique) : écart 8e-12.
- Conclusion : la « limite basse de densité » étudiée depuis 016 (6 campagnes) est une incompatibilité entre deux hypothèses du cas d'entrée, pas une limite physique ni un défaut du solveur ; les échecs sous ×0,84 sont des infaisabilités réelles du problème posé (règle 4 satisfaite par la démonstration). Pas de désaccord avec une publication : pas de PR. Leçon notée au CIMETIÈRE (suivre les marges des contraintes actives et lire leur définition).
- Statut de l'unité : A-05c7 VALIDE (analyse citée à `resultats.csv`/jsonl, vérification numérique commitée, provisoire) ; nouvelle unité A-05c8 (ATTENTE CALCUL 024) ; A-05 reste A FAIRE (A-05a5, A-05c8, A-05e).
- Suite proposée : analyser 024 (prix du piédestal, seuils prédits 0,7425 et 0,6455) ; chercher une source sur n_ped/n_GW dans les machines actuelles ; A-06 à deux puissances ; A-03b ; relectures V-02, V-07.

## 2026-12-09 00:20 — [A-05c8] Campagne 024 analysée : seuil de piédestal confirmé à f_ped 0,75 ; campagne 025 poussée
- Tenté : `campagnes_a_analyser.sh` → 024 revenue du calcul ; analyse sans rien installer. V-07 non reprise (faite le 2026-12-01, ce mois-ci). Script `campagnes/024_piedestal_densite/verif_seuil_piedestal.py` (zéro de la marge con081 par f_ped, R0 à f_lim égal). Recherche web sur n_ped/n_GW (trois sources ouvertes repérées, valeurs non relevées : [à vérifier]). Conception de 025 (30 configurations), liens `depart_de` vérifiés par script, non testée localement (paramètres déjà utilisés en 001 et 024).
- Résultat (`pistes/tokamak/campagnes/024_piedestal_densite/analyse.md`, provisoire) : 16/24 faisables ; contrôle `dnb084` R0 8,564286 m = 022. f_ped 0,75 : zéro de con081 en 0,74250 (analytique 0,7425, écart 4e-11, 6 points) ; `fp75_075` faisable (R0 8,9239 m, coût 629,9), `fp75_074` infaisable (densité −1,35 %). À f_lim égal, f_ped 0,65-0,95 change R0 de ≤ 0,43 %. De `ref` à `fp75_075` : R0 +12,6 %, capital +11,0 %, coût +11,5 %. f_ped 0,65 : `fp65_084`, `fp65_080` faisables ; `fp65_076` et `ref_fp65` timeout ; `fp65_072_de84` à R0 = 9,000 m (borne de la base), Pnet −5,8 %, PsepBt/qAR −10,9 %, densité et piédestal satisfaits.
- Conclusion : la formule du plancher (0,97 f_ped + 0,015 avec ce profil) est confirmée ; l'hypothèse de piédestal ne coûte presque rien à densité fixée, elle borne seulement l'espace. Le test à f_ped 0,65 est bloqué par la borne R0 ≤ 9 m et par des timeouts (pas une impossibilité, règle 4). Rien de surprenant ni de contraire à une publication : pas de PR.
- Statut de l'unité : A-05c8 VALIDE (provisoire, analyse citée à `resultats.csv`/jsonl, script commité) ; nouvelle unité A-05c9 (ATTENTE CALCUL 025) ; CIMETIÈRE (1 entrée), README complétés.
- Suite proposée : analyser 025 ; lire les sources sur n_ped/n_GW avant A-06 ; A-06 à deux puissances ; A-03b ; relectures V-02, V-07.

## 2026-12-09 02:45 — [A-05c9] Campagne 025 analysée : seuil 0,6455 confirmé, prix d'une limite de densité à 0,65 n_GW
- Tenté : `campagnes_a_analyser.sh` → 025 revenue du calcul ; analyse sans rien installer (aucun test local). V-07 non reprise (faite le 2026-12-01, ce mois-ci). Script `campagnes/025_piedestal_r0_libre/verif_seuil_piedestal.py` (copie de celui de 024, qui saute les f_ped à un seul point). Pas de nouvelle campagne.
- Résultat (`pistes/tokamak/campagnes/025_piedestal_r0_libre/analyse.md`, provisoire) : 27/30 faisables, aucun timeout. Contrôles : `dnb084` R0 8,564208 m (−0,0009 % vs 024), `fp75_075` 8,923932 m (+0,0004 %), `fp75_074` infaisable. f_ped 0,65 : `fp65_066` et `fp65_065` faisables, `fp65_064` infaisable (densité −1,56 %, aucun pas) ; zéro de con081 en 0,64550 sur 10 points (analytique 0,6455, écart 1,8e-12) ; aussi 0,74250 (f_ped 0,75) et 0,83950 (0,85). Prix (vs `ref`, R0 7,9261 m, coût 565,1) : 0,74 n_GW R0 9,0056 m (+13,6 %), coût +14,2 % ; 0,66 n_GW R0 10,128 m, coût 823,0 (+45,6 %) ; 0,65 n_GW R0 10,333 m (+30,4 %), coût 859,3 (+52,1 %). Pente dR0/df_lim de −10,5 à −20,5 m par unité. Sous f_lim ≈ 0,72, `hfact` quitte sa borne (1,16 → 0,964) et `f_nd_alpha_thermal_electron` max est atteinte. Continuation `ref` → `ref_fp65` par pas de 0,05 : 8-11 s par point (timeout en 024). `fp65_076` (`ifail` 5, 525 s) est encadré par `fp65_078` et `fp65_074` (démarré à froid) faisables : échec du solveur (CIMETIÈRE).
- Conclusion : la série densité (016-025) est close : le plancher de piédestal est confirmé à trois valeurs de f_ped, et la limite de densité elle-même a un prix croissant (coût +52 % à 0,65 n_GW). Rien de surprenant ni de contraire à une publication : pas de PR.
- Statut de l'unité : A-05c9 VALIDE (provisoire, analyse citée à `resultats.csv`/jsonl, script commité) ; A-05 reste A FAIRE (A-05a5, A-05e).
- Suite proposée : lire les sources sur n_ped/n_GW (JET, AUG) ; A-05a5 ou A-05e pour clore A-05, puis A-06 à deux puissances ; A-03b (ITER) ; relectures V-02, V-07.
