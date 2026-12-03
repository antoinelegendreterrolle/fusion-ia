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

