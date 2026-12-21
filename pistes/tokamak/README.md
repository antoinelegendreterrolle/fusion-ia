# Piste A — Tokamak numérique

Simuler un tokamak par couches, faire varier automatiquement beaucoup de configurations, et
**lire les verrous dans les limites qui saturent**.

## Principe : l'agent réfléchit, les scripts calculent
Une exécution de l'agent coûte des tokens ; une exécution de PROCESS coûte 20 à 90 s de CPU
et zéro token. L'agent ne lance donc pas les simulations une par une : il **conçoit une
campagne** (une question, une liste de configurations), le moteur l'exécute en lot, puis
l'agent **analyse** le tableau de résultats et conçoit la campagne suivante.

```
question.md ──► campagne.json ──► campagne.py (sans LLM) ──► resultats.csv + verrous.md ──► analyse.md
     ▲                                                                                          │
     └────────────────────────────── prochaine question ◄──────────────────────────────────────┘
```

## Couches et outils (versions figées)
| Couche | Outil | Version | Temps mesuré ici (2 cœurs) |
|---|---|---|---|
| 0D, code système | PROCESS (UKAEA, Python, licence MIT) | v3.4.2 | 20 à 90 s par configuration |
| 1,5D, transport | TORAX (Google DeepMind, JAX) | 2.0.0 | 38 s pour l'exemple de montée en courant ITER (80 s simulées) ; 12 s pour le cas de vérification A-10 (10 s simulées, `torax/a10_iter_lmode/`) ; 15-50 s par point pour la passerelle PROCESS → TORAX avec QLKNN (A-11, `torax/a11_passerelle/`, provisoire) ; 16-30 s pour 100 s simulées avec dents de scie (A-11b, `torax/a11b_grand_tokamak_scie/`) ; 15-27 s avec rayonnement piloté (A-11f, `torax/a11f_rayonnement_pilote/`) |
| Équilibre libre | TokaMaker / FreeGS | à installer (A-11) | — |
| Neutronique, tritium | OpenMC | à installer (A-20) | — |

## Où tournent les calculs
Sur **GitHub Actions** : dès qu'une campagne sans `resultats.csv` arrive sur `main`, le workflow
`.github/workflows/campagnes.yml` la calcule sur 4 vCPU et pousse les résultats. L'agent n'attend
pas : il analysera à l'exécution suivante. Le moteur peut aussi tourner en local, comme ci-dessous.

## Le moteur de campagnes : `campagne.py`
```
source .venv-process/bin/activate
python -I pistes/tokamak/campagne.py pistes/tokamak/campagnes/001_continuation_puissance --workers 2
```
- `campagne.json` : une base (IN.DAT de référence) + des configurations explicites et/ou une
  grille (produit cartésien).
- `depart_de` : **continuation**. Une config démarre à chaud depuis la solution d'une autre.
  C'est indispensable pour s'éloigner de la référence (voir l'analyse de la campagne 001).
- Sorties :
  - `resultats.csv` : une ligne par configuration ;
  - `resultats.jsonl` : toutes les marges de contraintes et la solution ;
  - `verrous.md` : contraintes saturées (marge normalisée < 0,001) ou proches (< 0,02), et
    variables bloquées contre leur borne ;
  - `runs/` : fichiers bruts, non versionnés.
- Débit sur 2 cœurs : environ 100 à 300 configurations par heure selon la difficulté.

## Organisation
- `references/` : fichiers d'entrée de référence. `large_tokamak_IN.DAT` (exemple officiel PROCESS), `sparc_IN.DAT` (A-02), `iter_IN.DAT` (A-03 v1, campagne 012) et `iter_pub_IN.DAT` (A-03 v2, entrées du plasma lues dans IAEA 2002, campagnes 026-028 ; reproduit Pfus et Q à 4 % près avec les profils à piédestal de 027 et `f_p_plasma_core_rad_reduction` = 1,0, voir `fiches/iter_0D.md`). `large_tokamak_rr10_IN.DAT` et `sparc_rr10_IN.DAT` (A-05h, validées par 035 et 036) : mêmes fichiers avec `f_p_plasma_core_rad_reduction` = 1,0 ; **bases à utiliser pour toute nouvelle campagne** (contrôle `ref` à froid du grand tokamak : R0 8,34772 m, coût 535,52). ARC viendra avec A-04.
  **Une référence n'est utilisable pour conclure qu'une fois validée** (voir le DESK).
- `campagnes/NNN_nom/` : `campagne.json`, `analyse.md`, et les sorties du moteur.
- `fiches/` : explications physiques (A-01), comparaisons avec les machines publiées, prix des verrous.

## Campagnes
| N° | Question | Statut |
|---|---|---|
| 001 | Que sature-t-il quand on passe de 400 à 700 MWe ? | Calculée, analyse préliminaire |
| 002 | Test de la chaîne GitHub Actions (unité S-01) | Calculée, validée |
| 003 | Champ crête TF et température de l'hélium (Nb3Sn) | Calculée, analysée (provisoire) |
| 004 | SPARC en mode évaluation (A-02) | Calculée, analysée |
| 005 | Champ crête TF avec R0 libre (14 → 20 T) | Calculée, analysée (provisoire) : plateau à 12,2 T, R0 −0,08 % |
| 006 | Valeurs de calage SPARC (A-02b) | Calculée, analysée |
| 007 | Facteur de confinement : borne de hfact de 0,8 à 1,5, R0 libre (A-05b) | Analysée le 2026-12-05 (`analyse.md`, provisoire) : 7/11 faisables ; R0 −6,5 % à hfact 1,4 ; ⟨β⟩ arrête à 1,47 |
| 008 | Bas de plage de hfact (1,2 → 0,8, pas de 0,02 + 3 démarrages à froid) (A-05b2) | Analysée le 2026-12-05 (`analyse.md`, provisoire) : 4/18 faisables ; 14 échecs = `hfact` de départ au-dessus de la borne (erreur d'entrée), pas une infaisabilité |
| 009 | Bas de plage de hfact, départ sous la borne (1,18 → 0,6, + 5 démarrages à froid) (A-05b3) | Analysée le 2026-12-05 (`analyse.md`, provisoire) : 24/24 faisables, faisable jusqu'à hfact = 0,6 (R0 +46,5 %) ; deux optima locaux (froid : R0 +0,1-1,6 %, coût −6,7 à −8,6 %) |
| 010 | Bornes du conducteur TF (c_tf_turn max, dx_tf_turn_steel min) à plafond de champ 20 T (A-05a4) | Analysée le 2026-12-05 (`analyse.md`, provisoire) : 17/17 faisables ; relâcher les bornes rend au plus −1,3 % de R0 ; `dr_tf_wp` min (0,4 m) prend le relais |
| 011 | Puissance électrique nette de 100 à 2000 MWe (séries p : R0 max 12 m ; L : R0 max 20 m ; d : vers le bas) (A-05d) | Analysée le 2026-12-06 (`analyse.md`, provisoire) : 17/39 faisables (100-900 MWe) ; échec de convergence à 1000 MWe (`ifail` 5, pas de 100 MWe : non concluant) ; p1100+ non informatifs ; régime à faible Pinj dès 800 MWe |
| 012 | ITER en mode évaluation : calage d'Ip, chauffage, profils, densité, impuretés, hfact (A-03) | Analysée le 2026-12-06 (`analyse.md`, provisoire) : 20/20 ; Pfus +30,0 % / Q +24,8 % à Ip 15,06 MA, +9,1 % / +6,4 % à q95 = 3,0 (Ip 14,31 MA) ; A-03 non validé (A-03b) |
| 013 | Fin de faisabilité en puissance : pas de 25 MWe de 900 à 1075, démarrages à froid, remontée de p900, q95 min abaissé (A-05d) | Analysée le 2026-12-06 (`analyse.md`, provisoire) : 11/22 faisables ; 925 MWe échoue au plafond de fusion de 3000 MW du cas (violations ≤ 0,2 %), f950+ et démarrages à froid non informatifs ; branche à faible Pinj jusqu'à 700 MWe en descente (coût −3,3 %) |
| 014 | Limite de densité (facteur 0,6 à 2,0) et q95 minimal (3,0 à 2,0) (A-05c) | Analysée le 2026-12-06 (`analyse.md`, provisoire) : 11/14 faisables ; densité ×2,0 : R0 −17,7 %, coût −20,2 % ; q95 ≥ 2,25 : R0 −6,0 %, coût −11,4 % ; ×0,9 faisable (R0 +5,2 %), ×0,8 échec sans déplacement du solveur |
| 015 | Plafond de fusion relevé (4000 MW) : chaîne de 900 à 1500 MWe, q95 min à 1000 MWe (A-05d2) | Analysée le 2026-12-07 (`analyse.md`, provisoire) : 15/21 faisables ; faisable jusqu'à 1200 MWe (R0 11,743 m, Pfus 3791 MW, coût 348,6, minimum 330,3 vers 900 MWe) ; 1250 échoue sans déplacement du solveur (Pnet −4 %), 1300+ non informatifs ; q95 ≥ 2,5 à 1000 MWe : R0 −9,7 %, coût −11,9 % |
| 016 | Limite de densité vers le bas par pas de 0,02, densité de départ abaissée (A-05c2) | Analysée le 2026-12-07 (`analyse.md`, provisoire) : 6/16 faisables ; faisable jusqu'à ×0,84 (R0 +8,1 %, coût +1,1 % sur la branche à faible chauffage) ; ×0,82 échoue sans déplacement du solveur ; ×0,80 et au-delà non informatifs |
| 017 | Fin de faisabilité en puissance : pas de 10 MWe de 1200 à 1250 MWe, R0 max relevé, bornes du conducteur TF relâchées (A-05d3) | Analysée le 2026-12-07 (`analyse.md`, provisoire) : 22/22 faisables jusqu'à 1250 MWe (R0 12,406 m, coût 357,65) ; l'échec de 015 à 1250 MWe venait de la borne R0 max = 12 m du cas ; bornes du conducteur TF sans effet notable (R0 −0,12 %) |
| 018 | Limite de densité : pas de 0,005 à 0,01 depuis ×0,84 et densité de départ abaissée (A-05c3) | Analysée le 2026-12-07 (`analyse.md`, provisoire) : 6/12 faisables ; les 4 pas fins (×0,835 à ×0,82) et 2 départs abaissés échouent sans déplacer le solveur (R0 8,5643 m identique) : pas d'infaisabilité établie |
| 019 | Puissance au-delà de 1250 MWe, R0 max 25 m, plafond de fusion 8000 MW : branches et chaîne de 50 MWe (A-05d4) | Analysée le 2026-12-07 (`analyse.md`, provisoire) : 23/29 faisables ; faisable jusqu'à 1350 MWe (R0 13,839 m, Pfus 4280,6 MW, coût 384,56) ; 1400 MWe : `ifail` 5, violations < 0,7 %, quatre bornes atteintes (`dr_cs`, `dr_tf_nose_case`, temps de quench, `c_tf_turn`) ; 1450+ non informatifs |
| 020 | Limite de densité sous ×0,84 avec `hfact` max 1,5 et `c_tf_turn` max 150 kA relâchés (A-05c4) | Analysée le 2026-12-07 (`analyse.md`, provisoire) : 6/15 faisables (chaîne de contrôle) ; les 9 autres échouent sans déplacer le solveur (`hfact` reste 1,2000, `c_tf_turn` 90 kA) : hypothèse réfutée ; les descendants de `dnb084` voient le boîtier TF à −0,84 % alors que `dnb084` est faisable → test `rep084` en 021 |
| 021 | Puissance 1400 MWe avec chaque borne relâchée (A-05d5) ; test de redémarrage `rep084` et départs depuis `dnb086` (A-05c5) | Analysée le 2026-12-08 (`analyse.md`, provisoire) : 32/36 faisables ; 1375 MWe faisable sans relâcher ; 1400 MWe passe avec 4 bornes sur 5 ; **PsepBt/qAR 10 → 12 : R0 −18,4 %, coût −13,6 % à 1400 MWe** (la limite de divertor fixe la taille) ; `rep084` faisable : le redémarrage n'est pas en cause ; `s083`-`s080` immobiles |
| 022 | Prix de la limite de divertor PsepBt/qAR (9,5 à 14) à 400, 900, 1200, 1350 MWe (A-05d6) ; densité ×0,82 avec une deuxième contrainte relâchée (A-05c6) | Analysée le 2026-12-08 (`analyse.md`, provisoire) : 38/42 faisables ; PsepBt/qAR 10 → 14 : R0 −2,3 % (400 MWe), −4,3 % (900), −10,2 % (1200), −17,8 % (1350) : le divertor ne commande la taille qu'au-dessus de ~1200 MWe, quand Psep > PLH devient active ; densité ×0,82 avec un 2e relâchement : solveur immobile (4/4) |
| 023 | Limite de densité sous ×0,84 depuis deux autres branches (400 MWe PsepBt/qAR 12 ; 900 MWe) (A-05c7) | Analysée le 2026-12-08 (`analyse.md`, provisoire) : 17/23 faisables ; les deux branches s'arrêtent aussi à ×0,84. **Mur expliqué** : piédestal fixé à 0,85 n_GW (défaut PROCESS) + contrainte n₀ ≥ n_ped ⇒ n_line/n_GW ≥ 0,8395 (zéro de la marge con081 à 8e-12 près, `verif_mur_piedestal.py`) : incompatibilité des hypothèses d'entrée, pas limite physique |
| 024 | Prix de l'hypothèse de piédestal (`f_nd_plasma_pedestal_greenwald` 0,95 / 0,75 / 0,65) et descente de la limite de densité sous ×0,84 ; test des seuils prédits 0,7425 et 0,6455 (A-05c8) | Analysée le 2026-12-09 (`analyse.md`, provisoire) : 16/24 faisables. Seuil 0,7425 confirmé (zéro con081 0,74250, `fp75_075` faisable, `fp75_074` non, `verif_seuil_piedestal.py`). À f_lim égal, f_ped change R0 de ≤ 0,43 %. f_lim 1,0 → 0,75 : R0 +12,6 %, coût +11,5 %. f_ped 0,65 sous ×0,80 : borne R0 ≤ 9 m atteinte + timeouts |
| 025 | Piédestal 0,65 avec R0 ≤ 12 m : descente jusqu'au seuil prédit 0,6455, continuation ref → f_ped 0,65 (A-05c9) | Analysée le 2026-12-09 (`analyse.md`, provisoire) : 27/30 faisables. Seuil 0,6455 confirmé (`fp65_065` faisable, `fp65_064` non ; zéro con081 0,64550). Prix à f_ped 0,65 : R0 10,128 m et coût +45,6 % à 0,66 n_GW, +30,4 % / +52,1 % à 0,65 n_GW (vs `ref`). `fp65_076` : échec du solveur encadré par deux points faisables |
| 026 | ITER v2 (entrées sourcées IAEA 2002) : point publié, retour terme par terme aux valeurs v1, incertitude des profils, rayonnement, q95, hfact, chauffage 50 MW (A-03) | Analysée le 2026-12-10 (`analyse.md`, provisoire) : 25/26 ; `pub` Pfus 598,07 MW (+49,5 %), Q 14,605 ; cause : profil parabolique (alphat 1,0 : −22,4 % ; +16 % de fusion à moyennes égales, calcul à la main) |
| 027 | ITER, profils à piédestal ajustés à la figure publiée (A-03 reprise 3) | Analysée le 2026-12-10 (`analyse.md`) : 21/21 ; `ped_rr10` Pfus 415,69 MW (+3,9 %), Q 9,927 (−0,7 %) : **ITER reproduit** ; rr 1,0 justifié par le bilan publié (73 % de Prad retiré ; PROCESS 71 %) ; rr 0,6 : +16,0 % |
| 028 | ITER, rr 1,0 : robustesse à l'incertitude de lecture des profils, q95, hfact, Ti/Te (A-03c) | Analysée le 2026-12-10 (`analyse.md`) : 16/16 ; Pfus 381,55-450,95 MW sur la bande de lecture et q95 2,95-3,05 (±15 % tenu) ; hors critère seulement hfact ±5 % |
| 029 | Grand tokamak avec rr 1,0 : puissance 400-1375 MWe, divertor 12/14, densité et piédestal (A-05f) | Analysée le 2026-12-11 (`analyse.md`, provisoire) : 40/51. 400 MWe : R0 +4,8 %, coût +6,8 %. L'écart croît avec la puissance : +15,7 % / +27,4 % à 900 MWe, +31,7 % / +43,0 % à 1100 ; coût minimal vers 700 MWe (403,57) au lieu de 900 (330,31) ; divertor 14 à 900 MWe : R0 −8,1 %, coût −13,3 % (double de rr 0,6) ; seuils de densité inchangés ; 0,65 n_GW : R0 +33,5 %, coût +63,3 %. `r1150` : crash scipy (NaN), descendants à froid : ≥ 1150 MWe non informatif |
| 030 | Grand tokamak rr 1,0 au-dessus de 1100 MWe : pas fins (10 puis 25 MWe), chemin alternatif, divertor 12/14 à 1100, 1200, 1350 MWe (A-05f2) | Analysée le 2026-12-11 (`analyse.md`, provisoire) : 21/41. Dernier faisable 1130 MWe (R0 14,604 m) ; `f1140` viole Psep > PLH de 0,34 % ; ≥ 1150 non informatif (départs à froid). Divertor 12 / 14 à 1100 MWe : R0 −13,84 % / −17,51 %, coût −11,27 % / −18,01 % |
| 031 | SPARC en mode évaluation avec rr 0,6 / 0,8 / 1,0 (q95 3,44 et 3,4), q95 3,3 / 3,5 à rr 1,0 (A-05g) | Analysée le 2026-12-11 (`analyse.md`) : 8/8. rr 1,0 au calage Ip 8,705 MA : Pfus 129,16 MW (−7,7 %), Q 9,815 (−10,8 %), dans la tolérance ; τE +14,2 % à expliquer (A-05g2) |
| 032 | Grand tokamak rr 1,0 : continuation fine depuis 1130 MWe, chaînes divertor 12 (→ 1350) et 14 (→ 1400) (A-05f3) | Analysée le 2026-12-11 (`analyse.md`, provisoire) : 40/47. Plafond selon le divertor : 1135 MWe à 10 (R0 14,76 m), ≥ 1275 à 12, ≥ 1375 à 14 (échecs 1300 / 1400 numériques). À divertor égal vs rr 0,6 : R0 +15 à +19 %, coût +30 à +38 % à 1200-1350 MWe |
| 033 | Grand tokamak rr 1,0 : plafonds fins à divertor 10 (pas 1 MWe), 12 et 14 (pas 5 MWe, → 1325 / 1500) (A-05f4) | Analysée le 2026-12-12 (`analyse.md`, provisoire) : 47/78. Plafond 1138 MWe à divertor 10 (`h1138`, R0 14,8604 m) ; 1295 à 12 ; 1385 à 14 (coin du solveur, voir 034) |
| 034 | Grand tokamak rr 1,0 : pas de 1 MWe **parallèles** à divertor 12 et 14, relâchement de `c_tf_turn` (150 kA) et du quench (200 s) à 1390-1400 MWe (A-05f5) | Analysée le 2026-12-12 (`analyse.md`, provisoire) : 48/56. Plafond 1296 MWe à divertor 12 (fenêtre de Psep fermée) ; 1387 à 14 avec `c_tf_turn` ≤ 90 kA ; avec 150 kA, 1400 MWe faisable (R0 13,684 m, coût 459,37, marge Psep > PLH 0,020). Quench > 100 s refusé par la validation d'entrée de PROCESS en redémarrage |
| 035 | Contrôle de la base `large_tokamak_rr10_IN.DAT` contre 029 (A-05h) | Analysée le 2026-12-12 (`analyse.md`) : 7/9. Continuation 600-900 MWe : R0 ≤ 0,07 %, coût ≤ 0,27 % (≤ 0,03 % dès 700). `ref` à froid : autre optimum local (Pinj 75 MW), R0 8,34772 m (+0,50 %), coût 535,52 (−11,28 %) ; `froid700`/`froid900` sans pas |
| 036 | Contrôle de la base `sparc_rr10_IN.DAT` contre 031 (A-05h) | Analysée le 2026-12-12 (`analyse.md`) : 5/5, identique à 031 au bit près (calage : Pfus 129,16 MW, Q 9,815) |
| 037 | Relecture à rr 1,0 des verrous champ TF, `hfact`, q95, densité, q95 2,5 à 1000 MWe (A-05i) | Analysée le 2026-12-12 (`analyse.md`, provisoire) : 74/75. Contrôles retrouvés. Plateau B_pk 12,20 T (branche Pinj 200) ; branche Pinj 75 : 11,06 T suffit (plafond 11 T : R0 +0,20 %). `hfact` 1,5 : R0 −8,77 %, β plus jamais active. Densité ×2,0 : R0 −15,58 % (−17,70 à rr 0,6), densité toujours saturée. q95 2,5 à 1000 MWe : R0 −12,04 %, coût −19,25 %. `h_c060` bloqué par R0 ≤ 12 m → 038 |
| 038 | Plancher de `hfact` à rr 1,0 avec R0 ≤ 25 m (A-05i2) | Analysée le 2026-12-13 (`analyse.md`, provisoire) : 29/30. L'échec de 037 venait de la borne R0 ≤ 12 m : `hfact` 0,60 faisable (R0 12,0763 m, coût +75,87 % vs `ref_h`), 0,55 aussi (13,3447 m, +108,15 %) ; Psep > PLH active dès 0,60 ; `r_c050` (pas de 0,05) `ifail` 5 → 039 |
| 039 | Plancher de `hfact` sous 0,55 à rr 1,0, pas de 0,01 (A-05i3) | Analysée le 2026-12-13 (`analyse.md`, provisoire) : 34/35. Faisable jusqu'à `hfact` 0,51 (`t_c051`, R0 14,7292 m, coût ×2,80 de `ref_h`) ; falaise de coût +21,67 % de 0,52 à 0,51 (boîtier TF et `dr_cs` sur leurs bornes min) ; `t_c050` arrêté sans pas (non informatif) |
| 040 | Plancher de `hfact` sous 0,51 : pas de 0,005, bornes min du boîtier TF et du CS relâchées (A-05i4) | Analysée le 2026-12-13 (`analyse.md`, provisoire) : 37/44. La falaise de coût de 039 venait de la borne `dr_cs` ≥ 0,30 m (relâchée : coût −15,09 % à 0,51, pente régulière) ; faisable jusqu'à `hfact` 0,49 (R0 15,4289 m, coût ×2,52 de `ref_h`), `c_tf_turn` sur sa borne de 90 kA ; arrêts sans pas à 0,48 et 0,50 (non informatifs) |
| 041 | Prix de la borne `dr_cs` (0,55-0,52) et plancher de `hfact` sous 0,49 avec `c_tf_turn` ≤ 150 kA (A-05i5) | Analysée le 2026-12-14 (`analyse.md`, provisoire) : 50/53, contrôles identiques à 040. La borne `dr_cs` ≥ 0,30 m ne coûte que 0,16 % à 0,53 et 0,11 % à 0,52 ; avec `c_tf_turn` ≤ 150 kA, faisable jusqu'à `hfact` 0,42 (R0 18,9126 m, coût ×3,60 de `ref_h`), pente régulière, aucune contrainte plasma active ; arrêt sans pas à 0,41 (protection au quench TF : 100 s, 10 kV) |
| 050 | Champ crête TF (colonne `B_pk_T` lue dans le MFILE) et borne `dr_tf_wp_with_insulation` min relâchée jusqu'à 0,20 m, après les bornes du conducteur, base rr 1,0 (A-05a5) | Poussée le 2026-12-19, en attente de calcul (test local de 5 configurations : `test_local.md`) |
| 056 | Leviers densité (×2,0) et q95 minimal (→ 2,0) combinés en figure de mérite 7 ; borne min du bobinage TF (0,40 → 0,20 m) et `c_tf_turn` min (65 → 40 kA) relâchées (A-05i10) | Poussée le 2026-12-21, en attente de calcul (test local de 4 configurations : `test_local.md`) |
