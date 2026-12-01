# DESK — unités de travail

Statuts : `A FAIRE` · `EN COURS (date)` · `A RELIRE` · `VALIDE` · `REFUTE` · `ABANDONNE` · `BLOQUE (raison)`
Priorité : P1 (d'abord) > P2 > P3. Une unité ne démarre que si ses dépendances sont `VALIDE`.
Une unité `EN COURS` depuis plus de 24 h est considérée comme abandonnée et peut être reprise.

Préfixes : **V** = veille/compréhension · **C** = calcul · **T** = théorie vérifiable · **D** = décision (réservée à Antoine)

---

## Phase 1 — Comprendre

### V-01 · Lever les [à vérifier] · P1 · A FAIRE
Trouver une source primaire pour chaque mention **[à vérifier]** de `docs/ETAT_DE_L_ART.md` et
`docs/VERROUS.md` (record de JET, consommation électrique d'un tir de NIF, FESTIM, PROCESS,
BOUT++/Hermes-3), ou supprimer la mention.
**Validé si** : plus aucun [à vérifier] dans ces deux fichiers, et chaque remplacement porte un lien.

### V-02 · Relecture croisée de l'état de l'art · P2 · A RELIRE
`docs/ETAT_DE_L_ART.md` a été rédigé le 29/11/2026 par une seule exécution. Ouvrir chaque
source de `docs/SOURCES.md`, vérifier que le chiffre cité y figure bien, corriger sinon.
Remplacer les sources secondaires (par ex. SPARC à 80 %) par des sources primaires si possible.
**Validé si** : une note « relu le … » en tête du fichier et une liste des corrections dans le journal.

### V-08 · Classement ConStellaration et méthodes publiées · P1 · A FAIRE
Relever les meilleurs scores publics sur les 3 problèmes (leaderboard Hugging Face, page
dynamique : si elle est illisible, chercher les articles et dépôts qui citent arXiv 2506.19583).
Lister les méthodes utilisées (gradient, ALM, modèles génératifs, etc.).
**Validé si** : `pistes/constellaration/ETAT_DU_CLASSEMENT.md` donne un score de référence
par problème, avec ses sources.

### V-10 · Équilibres MHD 3D après Grad · P1 · A FAIRE
Lire arXiv 2609.26742 (Landreman), 2610.07304 (DeepMind) et 2609.24739. Résumer en une page :
ce qui a été montré, comment c'est vérifié, et **les questions ouvertes énoncées par les auteurs**.
**Validé si** : `docs/fiches/equilibres_analytiques.md` existe, avec au moins 3 questions
ouvertes citées précisément (section, page).

### V-03 · Fiche verrou : tritium · P2 · A FAIRE
TBR requis, inventaire de démarrage, temps de doublement, modèles ouverts (OpenMC, modèles
de cycle), chiffres publiés de référence, questions **calculables** encore ouvertes.
**Validé si** : `docs/fiches/tritium.md` contient au moins 2 cas de référence reproductibles
(géométrie, matériaux, TBR publié).

### V-06 · Plan Q > 1 de SPARC · P3 · A FAIRE
Ce que CFS a présenté à l'APS-DPP 2026 (blog CFS du 2/11/2026), et quelles incertitudes
(marge L–H, etc.) sont simulables avec TORAX.
**Validé si** : `docs/fiches/sparc.md` existe.

### V-04 · Fiche verrou : matériaux · P3 · A FAIRE
### V-05 · Fiche verrou : divertor et évacuation de puissance · P3 · A FAIRE

### V-07 · Veille du mois · P3 · récurrente (1re exécution de chaque mois)
Chercher les actualités du mois écoulé (SPARC, BEST, NIF, ITER, W7-X, Helion, Proxima,
stratégie UE, nouveaux benchmarks ouverts). Mettre à jour les sections 2 et 4 de l'état de
l'art. Ajouter des unités si un nouveau benchmark ou outil ouvert apparaît.

---

## Phase 2 — Calcul

### C-01 · Première solution faisable, problème géométrique · P1 · A FAIRE
Écrire `pistes/constellaration/approches/baseline_scipy/run.py`, qui reproduit
`optimization_examples/launch_scipy_minimize_geometric_problem.py` du dépôt officiel (tag
v0.2.6, à cloner dans `ext/`) avec un budget d'itérations réduit pour tenir dans le créneau.
Sauvegarder la frontière obtenue, puis :
`python -I pistes/constellaration/evaluate.py geometrical <fichier> --approche baseline_scipy --update-best`
**Validé si** : score > 0 (solution faisable) dans `best/geometrical.score.json`.

### C-03 · Accès au jeu de données (160 000 frontières) · P2 · A FAIRE
Tester le téléchargement depuis huggingface.co. S'il est bloqué : `BLOQUE (réseau)`, et noter
dans le journal qu'Antoine doit ajouter le domaine à l'allowlist ou lancer l'unité sur le VPS.

### C-02 · Première solution faisable, simple_to_build · P2 · A FAIRE · dépend de C-01
Même démarche avec `launch_alm_simple_to_build_stellarator.py`.

### C-04 · Démarrage à chaud depuis le jeu de données · P2 · A FAIRE · dépend de C-03
Filtrer les frontières du jeu de données qui satisfont déjà (ou presque) les contraintes de
chaque problème, les évaluer, et les utiliser comme points de départ.

### C-05 · Ligne de base mhd_stable · P3 · A FAIRE · dépend de C-02

---

## Théorie vérifiable

### T-01 · Reproduire une famille de solutions de Landreman · P2 · A FAIRE · dépend de V-10
Coder en sympy une famille de solutions de 2609.26742 et vérifier symboliquement que
(∇×B)×B − ∇p = 0 et ∇·B = 0. Vérifier numériquement l'existence de surfaces emboîtées
(tracé de lignes de champ, section de Poincaré).
**Validé si** : `pistes/equilibres/verif_landreman.py` s'exécute et affiche des résidus nuls ;
la figure de Poincaré est commitée.

---

## Décisions (Antoine)

### D-01 · Choisir la piste n°2 · A FAIRE · dépend de V-03, V-08, V-10
Candidates : équilibres analytiques (T), TBR et inventaire tritium, TokaMark. L'agent prépare
un comparatif dans `docs/decision_D01.md` ; Antoine tranche.
