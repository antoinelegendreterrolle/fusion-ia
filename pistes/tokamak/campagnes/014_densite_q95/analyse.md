# Analyse — campagne 014 : q95 minimal et limite de densité du grand tokamak (A-05c, R0 libre)

> **Précision (2026-12-23, A-05i13)** : la « ⟨β⟩ upper limit » saturée ici est βN thermique ≤ 3,6 (Wesson, `i_beta_norm_max` 1 par défaut de PROCESS v3.4.2 ; la valeur 3,0 de la base est écrasée, voir `../058_figure7_levier_betaN/analyse.md` § 3). Avec une limite 3,0, les gains à densité ≥ ×1,1 et q95 ≤ 2,75 seraient plus petits : `../../calculs/a05i13_audit_beta/audit_beta.txt`.

> **Provisoire** (règle 3 de CLAUDE.md) : chaîne PROCESS reproduite sur SPARC (±10 %, A-02), pas sur ITER (A-03 non validée, voir `012_iter_eval/analyse.md`). Toutes les valeurs viennent de `resultats.csv` / `resultats.jsonl` de cette campagne (colonnes `R0_m`, `B0_T`, `Ip_MA`, `ne_m3`, `coe_mUSD_kWh_1990`, `capex_MUSD1990`, `Pinj_MW`, `bornes_atteintes`, `actives` ; `q95` et β lus dans `solution` du jsonl). Critère : minimiser R0 (`i_figure_merit = 1`), Pnet = 400 MWe. Question : de combien R0 et le coût varient-ils quand on relâche (ou durcit) la borne basse de q95 et la limite de densité (contrainte 5), quelle contrainte prend le relais, où devient-on infaisable vers le bas ?

## Résultat brut : 11 faisables sur 14
- Faisables : `ref`, série q (4/4), série `dnh` (5/5), `dnb0_9`. Non faisables : `dnb0_8`, `dnb0_7`, `dnb0_6` (`ifail` 5, 10-16 s).
- **Contrôle** : `ref` redonne exactement la `ref` des campagnes 005 à 010 (R0 7,926 m, coût 565,11 m$/kWh). `dnh1_1` diffère de `ref` (R0 7,585 m) : le facteur `f_nd_plasma_electron_limit_max` est bien pris en compte et la contrainte de densité était saturée à `ref` (contrainte « Electron density upper limit (nₑ<) » dans `actives` de `ref`).

## Tableau des points faisables (par rapport à `ref`)
| config | R0 (m) | ΔR0 | B0 (T) | Ip (MA) | nₑ (10¹⁹ m⁻³) | q95 | ⟨β⟩ (%) | capex (M$ 1990) | coût (m$/kWh) | Δcoût |
|---|---|---|---|---|---|---|---|---|---|---|
| dnb0_9 (×0,9) | 8,3413 | +5,2 % | 5,442 | 21,37 | 7,67 | 3,000 | 4,29 | 12157 | 615,6 | +8,9 % |
| **ref** (×1,0 ; q95 ≥ 3) | 7,9261 | — | 5,173 | 19,30 | 8,30 | 3,000 | 4,70 | 11168 | 565,1 | — |
| dnh1_1 (×1,1) | 7,5850 | −4,3 % | 4,973 | 17,76 | 8,96 | 3,000 | 5,06 | 10425 | 527,4 | −6,7 % |
| dnh1_2 (×1,2) | 7,2957 | −8,0 % | 4,823 | 16,56 | 9,66 | 3,000 | 5,38 | 9872 | 499,5 | −11,6 % |
| dnh1_4 (×1,4) | 6,8551 | −13,5 % | 4,688 | 14,88 | 11,11 | 3,049 | 5,76 | 9144 | 462,8 | −18,1 % |
| dnh1_6 (×1,6) | 6,6767 | −15,8 % | 4,961 | 13,78 | 12,09 | 3,395 | 5,13 | 8986 | 454,2 | −19,6 % |
| dnh2_0 (×2,0) | 6,5229 | −17,7 % | 5,346 | 12,65 | 13,65 | 3,893 | 4,42 | 8939 | 450,9 | −20,2 % |
| q2_75 (q95 ≥ 2,75) | 7,7474 | −2,3 % | 4,813 | 19,15 | 8,62 | 2,750 | 5,51 | 10659 | 540,3 | −4,4 % |
| q2_5 (q95 ≥ 2,5) | 7,5897 | −4,2 % | 4,440 | 19,04 | 8,92 | 2,500 | 6,54 | 10217 | 518,7 | −8,2 % |
| q2_25 (q95 ≥ 2,25) | 7,4537 | −6,0 % | 4,053 | 18,96 | 9,22 | 2,250 | 7,87 | 9851 | 500,9 | −11,4 % |
| q2_0 (q95 ≥ 2,0) | 7,4412 | −6,1 % | 4,009 | 18,96 | 9,25 | 2,222 | 8,04 | 9812 | 499,1 | −11,7 % |

Pinj = 199,99-200 MW partout (limite saturée, effet du critère R0, voir 011) ; Pnet = 400 MWe partout.

## 1. Limite de densité : un levier fort, à rendements décroissants
- Relever le facteur de la limite de 1,0 à 1,2 fait gagner 8,0 % de R0 (7,926 → 7,296 m) et 11,6 % de coût ; jusqu'à 2,0, −17,7 % de R0 (6,523 m) et −20,2 % de coût (450,9). Le gain marginal de R0 par +0,1 de facteur décroît : −4,3 % (1,0 → 1,1), −3,8 % (1,1 → 1,2), −3,1 % (1,2 → 1,4, moyenne géométrique par 0,1), −1,3 % (1,4 → 1,6), −0,6 % (1,6 → 2,0).
- Le mécanisme : la densité est saturée à `ref` ; avec une limite plus haute, la machine monte en densité (8,30 → 13,65 × 10¹⁹ m⁻³) et baisse le courant (19,30 → 12,65 MA) et la température (Te 16,6 → 9,4 keV) à puissance de fusion presque constante (2142,9 → 2098,5 MW).
- **Contrainte qui prend le relais** (colonnes `actives` et `bornes_atteintes`) :
  - jusqu'à ×1,2 : mêmes 12 contraintes et mêmes variables bloquées que `ref` (dont q95 au plancher 3,0) ;
  - à ×1,4 : q95 (3,049) **quitte** son plancher, et la limite de β (⟨β⟩ upper limit, 5,76 %) devient saturée ;
  - à ×2,0 : la limite de densité elle-même n'est plus saturée (marge 0,032) ; sont saturées à sa place la limite de **champ toroïdal crête TF** (« TF peak toroidal field upper limit »), la marge de température du supraconducteur TF et β ; τα/τE, la marge de température du CS et le courant critique TF ne le sont plus ; `f_nd_alpha_thermal_electron` est à sa borne basse ; la charge neutronique au mur est proche (marge 0,013). Donc, **au-delà d'un facteur d'environ 1,6-2,0, le verrou n'est plus la densité mais le champ TF et la charge neutronique**.
- Vers le bas : ×0,9 est faisable (R0 +5,2 %, coût +8,9 %, nₑ 7,67 × 10¹⁹ m⁻³). **×0,8 : `ifail` 5 en 10,6 s, et la solution renvoyée est le point de départ inchangé** (R0 8,3413 m, Pfus 2160,5 MW identiques à `dnb0_9`) avec la densité violée de −0,125 : le solveur n'a pas bougé. ×0,7 et ×0,6 sont des non-informations (départ échoué, repris à froid : valeurs de l'entrée de base R0 8,0 m, Pfus 1051,2 MW, `actives` sans signification). **Pas de conclusion d'infaisabilité (règle 4)** : un seul pas de −0,1 a été tenté après ×0,9 ; il faut des pas plus fins (A-05c2).

## 2. q95 minimal : −6 % de R0 au mieux, puis un plancher de bobinage et de β
- Abaisser la borne de 3,0 à 2,75 / 2,5 / 2,25 donne −2,3 % / −4,2 % / −6,0 % de R0 et −4,4 % / −8,2 % / −11,4 % de coût. Le gain de coût est supérieur à celui de R0 parce que B0 baisse fortement (5,173 → 4,053 T, −21,6 %) avec Ip presque inchangé (19,30 → 18,96 MA) : q95 plus bas = plus de courant par champ, donc une bobine TF moins sollicitée.
- **À q95 ≥ 2,0 le plancher n'est plus atteint** : q95 = 2,222 (colonne `solution`, `bornes_atteintes` sans q95) : R0 7,4412 m, seulement −0,16 % par rapport à q2_25. La machine est arrêtée par :
  - la borne basse `dr_tf_wp_with_insulation` (0,4 m), atteinte dès q2_25, qui remplace `dx_tf_turn_steel` min comme borne de bobinage active (même relais qu'en 010) ;
  - la limite de **β** (⟨β⟩ = 8,04 % à q2_0, contrainte « ⟨β⟩ upper limit » saturée ; proche à q2_25 avec 7,87 %).
- Avertissement : q95 < 3 sort du domaine habituel (le plancher du cas est la valeur ITER, choix non justifié dans les sources consultées : `fiches/reference_large_tokamak.md`, ligne `q95`). Ces points mesurent le gain théorique et le relais des contraintes, pas des machines réalistes (kink, disruptions non modélisés).

## Réponse aux questions de A-05c
1. **R0 et coût** : le levier le plus fort est la limite de densité (×1,2 : −8,0 % / −11,6 % ; ×2,0 : −17,7 % / −20,2 %), puis q95 (2,25 : −6,0 % / −11,4 %). Les deux dépassent le gain du champ TF au-delà de 14 T (campagne 005 : −0,08 %) et sont du même ordre que `hfact` (007 : −6,5 % à 1,4).
2. **Contrainte qui prend le relais** : pour la densité, β (×1,4) puis champ TF crête / charge neutronique (×2,0) ; pour q95, `dr_tf_wp_with_insulation` min et β (q95 ≈ 2,2).
3. **Infaisabilité vers le bas** : non établie. ×0,9 faisable ; ×0,8 est un échec de convergence sans déplacement (règle 4), ×0,7 et ×0,6 non informatifs.
4. Lecture pour les verrous (`docs/VERROUS.md`) : la limite de densité (type Greenwald) pèse autant que les hypothèses de confinement dans ce modèle ; **provisoire** (non validé sur ITER, A-03).

## Suite
- **A-05c2** : descendre la limite de densité de ×0,9 par pas de 0,02-0,05 depuis `dnb0_9` (règle 4), et tester ×0,8 par un démarrage à froid ; non fait ici.
- Pas de désaccord avec une publication, pas de PR (règle 9).
