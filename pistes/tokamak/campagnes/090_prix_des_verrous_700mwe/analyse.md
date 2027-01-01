# Analyse — campagne 090 : prix des verrous au point de coût minimal, 700 MWe (A-06c, **provisoire**)

**Question** (`campagne.json`) : le classement des verrous de 089 (machine de 400 MWe) tient-il au point où
l'électricité coûte le moins dans la même base (`r700` de 086 : 700 MWe) ? Chaque limite est relâchée de 10 %
dans le sens favorable (mêmes valeurs que 089). Chiffres : `resultats.csv`, recalculés par `prix.py` → `prix.txt`.
Provisoire : valeurs de la couche 0D, à la convention de la base (règle 3 ; tendances relatives seulement, S-03).

## Contrôles
- `r700` (chaîne p400 → r500 → r600 → r700 copiée de 086) : R0 9,42005951762363 m, coût 403,4546497815705,
  **identiques au bit près** à `r700` de 086 (`prix.txt`, ligne 1). `p400` = `ref` de 089 (R0 8,347724 m, coût 535,520).
- À `r700`, hfact vaut 1,0907 (**sous** sa borne 1,2) et la borne `f_nd_alpha_thermal_electron` (fraction
  d'hélium thermique, max 0,10) est atteinte (`resultats.csv`, colonnes `H` et `bornes_atteintes`).
- Les 17 démarrages à froid `f_` rendent `ifail` 5 aux valeurs d'entrée (R0 8,0 m, Pnet 96,2 MW) : aucun pas,
  comme `froid700` en 035 (A-05h). Pas d'infaisabilité (règle 4 : la continuation `s_` est faisable pour les 17).

## Prix pour 10 % (départ `r700`), trié par coût

| Limite | ΔR0 | Δcoût | H | 089 à 400 MWe (ΔR0 / Δcoût) |
|---|---|---|---|---|
| Densité (Greenwald 1,0 → 1,1) | −5,96 % | −10,75 % | 1,1808 | −2,38 / −4,55 % |
| q95 min (3,0 → 2,7) | −3,82 % | −8,34 % | 1,1327 | −1,58 / −4,11 % |
| **τα/τE min (5 → 4,5)** | **−4,45 %** | **−7,24 %** | 1,2000 | −0,42 / −1,00 % |
| **Fraction d'hélium max (0,10 → 0,11)** | **−3,63 %** | **−5,09 %** | 1,2000 | (borne inactive à 400 MWe) |
| Divertor PsepBt/qAR (10 → 11) | −2,08 % | −3,21 % | 1,1210 | −1,25 / −1,81 % |
| Boîtier TF (750 → 825 MPa) | −0,83 % | −2,05 % | 1,0919 | −0,61 / −1,46 % |
| Tresca CS | −1,29 % | −1,06 % | 1,0904 | −0,88 / −0,66 % |
| 6 autres limites TF/CS | ≤ −0,21 % | ≤ −0,39 % | 1,088-1,091 | ≤ −0,22 / ≤ −0,38 % |
| **hfact max (1,2 → 1,32)** | **−0,00 %** | **−0,01 %** | 1,0907 | **−3,81 / −5,40 %** |
| Palier (7200 → 6480 s) | −1,45 % | **+1,49 %** | 1,0903 | −1,39 / +1,46 % |
| Tout (15 limites, sans c16) | −16,60 % | −12,94 % | 1,3185 | −12,13 / +1,00 % |
| Échelle : Pnet 700 → 630 MWe | −5,14 % | +0,40 % | 1,1900 | −1,31 / +7,55 % |

## Lecture
1. **Le confinement n'est plus un verrou au point de coût minimal** : relâcher hfact max ne rapporte rien
   (−0,00 % de R0, −0,01 % de coût, H inchangé à 1,0907), alors qu'il était le verrou n° 1 à 400 MWe
   (−3,81 / −5,40 %).
2. **Ce qui plafonne le confinement utile, ce sont les cendres d'hélium** : relâcher τα/τE min (5 → 4,5) ou la
   fraction d'hélium max (0,10 → 0,11) fait remonter H jusqu'à sa borne (1,2000) et rapporte −4,45 / −7,24 %
   et −3,63 / −5,09 % ; dans les deux cas la borne hfact (max) redevient active (`prix.txt`, colonne relais).
   Lecture de l'agent (à contre-expertiser) : dans PROCESS, la contrainte 62 impose τα* ≥ 5 τE ; un
   meilleur confinement allonge τE, donc exige plus d'hélium retenu, et la fraction d'hélium est plafonnée
   à 0,10 : l'optimiseur préfère s'arrêter à H ≈ 1,09. À 400 MWe, cette paire pesait −0,42 / −1,00 %.
3. **Densité et q95 gagnent en prix** : −5,96 / −10,75 % et −3,82 / −8,34 % (2,5 fois et 2,4 fois leur
   gain en R0 de 089) ; divertor −2,08 / −3,21 %.
4. **Aimants TF : inchangé** : chaque limite TF pèse au plus −0,83 % de R0, comme à 400 MWe (≤ −0,61 %) ;
   le faible prix des limites TF n'est pas propre au point de 400 MWe.
5. **Tout relâché** : −16,60 % de R0 (somme des isolés −24,29 %) ; relais : β, chauffage max (Pinj 200 MW),
   marge en température du supraconducteur TF.
6. **Palier** : comme à 400 MWe, raccourcir le palier réduit R0 (−1,45 %) mais renchérit l'électricité (+1,49 %).

## Conséquence pour le projet
Le classement de 089 (« le confinement domine ») dépend du point de fonctionnement : au point de coût minimal
de la même base, le verrou physique qui commande est l'**évacuation des cendres d'hélium** (τα/τE et fraction
d'hélium), avec la densité et q95, et un meilleur confinement seul ne rapporte rien. C'est un changement de
conclusion : il passe par une PR `[À VÉRIFIER PAR ANTOINE]` et une contre-expertise (règle 9). À vérifier par
celle-ci : l'équation de la contrainte 62 de PROCESS v3.4.2 (`ext/`), l'origine des valeurs 5 et 0,10 de la
base, et si la même bascule apparaît à 400 MWe en abaissant la fraction d'hélium max.

---
## Relecture (contre-expertise de la PR #10, exécution du 2027-01-01 04:15 UTC, différente de celle qui a ouvert la PR)

**Verdict : résultat confirmé comme calcul PROCESS ; sa portée physique dépend d'une hypothèse de la base (fraction
d'hélium max 0,10), à chiffrer par A-06d. Provisoire (règle 3).** Fichiers : `relecture/cendres_independant.py`
→ `relecture/cendres_independant.txt`.

1. **Source primaire (PROCESS v3.4.2, tag `v3.4.2` de github.com/ukaea/PROCESS)**
   - `process/core/solver/constraints.py`, `constraint_equation_62` : « Lower limit on f_t_alpha_energy_confinement
     the ratio of alpha particle to energy confinement times » ; `return geq(data.physics.f_t_alpha_energy_confinement,
     data.constraints.f_t_alpha_energy_confinement_min, ...)`.
   - `process/models/physics/physics.py`, l. 1556-1563 et 1592 : « # Alpha particle confinement time (s) / # Number of
     alphas / alpha production rate » ; `t_alpha_confinement = ... nd_plasma_alphas_thermal_vol_avg / fusden_alpha_total` ;
     `f_t_alpha_energy_confinement = t_alpha_confinement / t_energy_confinement`.
   - `process/core/solver/iteration_variables.py`, l. 103 : `109: IterationVariable("f_nd_alpha_thermal_electron",
     "physics", 0.05, 0.15)` (bornes par défaut 0,05-0,15) ; `process/data_structure/constraint_variables.py`, l. 114 :
     `f_t_alpha_energy_confinement_min: float = 5.0` (défaut du code).
   - Origine de 5 et 0,10 : `references/large_tokamak_rr10_IN.DAT`, l. 112-113 (`icc = 62`,
     `f_t_alpha_energy_confinement_min = 5.0`) et l. 236-238 (`* Helium fraction (f_nd_alpha_electron)`, `ixc = 109`,
     `boundu(109) = 0.1`), copiées du fichier d'exemple UKAEA « Generic large tokamak file, James Morris, UKAEA,
     28/06/23 » (`examples/data/large_tokamak_IN.DAT` de PROCESS). Aucune source physique n'y est donnée : 5 est le défaut
     du code, 0,10 un choix du fichier d'exemple, plus strict que le défaut 0,15.
   - Ordre de grandeur publié : un point ITER-FEAT pris par Vitela et Martinell (arXiv:physics/0410118, p. 3-4) :
     « The helium ash fraction nominal value is f0 = 0.045 » et « the ratio r = τα/τE [...] mean value r̄ = 4.5 ».
     La référence τ*He/τE ≤ 5 des documents ITER (ITER Physics Basis, Nucl. Fusion 39, 1999) n'a pas été lue :
     **[à vérifier]** (scipub.euro-fusion.org et lac913.epfl.ch refusés par le réseau).

2. **Mécanisme, refait indépendamment** : en régime stationnaire, la définition de PROCESS donne
   f_He = n_He/n_e ≥ 5 τE S_α / n_e (S_α = P_α / (3,52 MeV · V)). Recalculé sur les colonnes `Palpha_MW`, `V_m3`,
   `tauE_s`, `ne_m3` seules : **f_He minimal = 0,1006 à `r700`** (borne 0,10, écart 0,6 % dû à P_α et à n_e moyens) ;
   0,0751 à `p400`, 0,0862 à `r500`, 0,0978 à `r600` (tous à H = 1,2, borne f_He inactive) ; 0,0966 pour
   `s_c62_cendres_he` (r_min 4,5, borne inactive, H 1,2) ; 0,1103 pour `s_b_fraction_he_max` (borne 0,11 active). La
   colonne `bornes_atteintes` concorde dans les 8 cas. Le H que permet la borne 0,10 est estimé à 1,084 (PROCESS : 1,0907).
   La lecture de la PR (« τα* ≥ 5 τE plus f_He ≤ 0,10 plafonnent τE, donc H ≈ 1,09 ») est exacte.

3. **Hypothèse qui renverserait la conclusion, chiffrée** : la borne f_He max.
   - Avec le défaut de PROCESS (0,15), il faudrait f_He ≈ 0,111 pour H = 1,2 à 700 MWe : la borne hélium serait
     inactive, hfact redeviendrait le verrou, et le classement de 089 reviendrait (090 le montre déjà à 0,11 :
     `s_b_fraction_he_max`, H = 1,2000).
   - Dans l'autre sens, la bascule existe aussi à 400 MWe dès que f_He max < 0,075 ; avec l'ordre de grandeur ITER-FEAT
     (0,045), la borne hélium commanderait aux deux puissances (estimation à contraintes actives fixées, à calculer).
   - Donc le résultat n'est pas « à 700 MWe le confinement ne sert plus à rien » dans l'absolu, mais : **dans cette
     base, le confinement utile est limité par l'évacuation de l'hélium dès que la centrale dépasse ≈ 600-700 MWe, et le
     seuil dépend directement de la fraction d'hélium tolérée**. La conclusion de la PR reste juste à la convention de
     la base ; elle doit être énoncée avec cette dépendance.

4. **Dépassement par des unités plus récentes** : non. 091 et 092 (A-06b, analysées après l'ouverture) sont à 400 MWe,
   où H reste en butée à 1,2 et la borne hélium inactive (f_He minimal 0,075) : cohérent avec la PR.

**Suite** : A-06d (balayage de la borne f_He max 0,05-0,15 et de τα/τE min 4,5-10 aux points 400 et 700 MWe) devient
l'unité qui tranche la portée ; la phrase de conclusion de `analyse.md` est à lire avec le point 3.
