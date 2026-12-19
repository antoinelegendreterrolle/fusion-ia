# Analyse — campagne 049 (A-04b, ARC : calage de H98 à Ip 7,8 MA)

**Résultat (provisoire) : 19/19 faisables. Aucune lecture ne redonne à la fois Pfus 525 MW et Q 13,6 :
Pfus 525 MW demande H98 2,03 à 2,10, et Q dépasse alors de +32 % à +115 % (le bootstrap déduit monte à
0,74-0,86 contre 0,63 publié, donc moins d'injection). En revanche, le critère du DESK (Pfus et Q à ±15 %)
est satisfait dans une fenêtre étroite : H98 1,88-1,96 (κ de séparatrice, δ 0,4), H98 1,86-1,92 (δ 0,6),
et dès le H98 publié 1,8 avec 3 % d'hélium (Pfus −11,5 %, Q −4,1 %). La lecture « κ 1,84 = κ95 » n'a pas
de fenêtre.**

Cible : Sorbom et al. 2015, arXiv:1409.3540, tableau 1 (Pfus 525 MW, Pext 38,6 MW → Q 13,6 ; Ip 7,8 MA ;
⟨T⟩ 14 keV ; βN 2,59 ; fBS 0,63 ; H98 1,8). Toutes les valeurs ci-dessous viennent de `resultats.csv` ; les
écarts, interpolations et fBS déduits sont calculés par `verif_049.py` (commité ; sortie complète dans
`verif_049.txt`).

## 1. Contrôle

`a_h1_80` est identique à `047/q95_5_6` sur toutes les colonnes communes (hors durée) : Pfus 418,04 MW,
Q 11,273, ⟨Te⟩ 12,374 keV, Pinj 37,08 MW. La chaîne est reproductible d'une campagne à l'autre.

## 2. Résultats par lecture de la géométrie (Ip ≈ 7,8 MA dans les quatre)

| Lecture | Ip (MA) | V (m³) | H98 où Pfus = 525 MW (interp.) | Q en ce point | βN en ce point | Fenêtre H98 où Pfus et Q sont à ±15 % |
|---|---|---|---|---|---|---|
| a : κ 1,84 séparatrice, δ 0,4, q95 5,6 | 7,770 | 138,06 | 2,103 | 20,85 (+53,3 %) | 3,212 (+24,0 %) | 1,876 – 1,964 |
| k : κ 2,06 (κ95 = 1,84), q95 6,645 | 7,795 | 152,05 | 2,029 | 29,17 (+114,5 %) | 2,954 (+14,1 %) | vide |
| t : δ 0,6, q95 6,04 | 7,802 | 140,56 | 2,084 | 22,77 (+67,4 %) | 3,150 (+21,6 %) | 1,862 – 1,916 |
| he3 : lecture a, He 3 % (Zeff 1,161) | 7,770 | 138,06 | 1,947 | 17,93 (+31,8 %) | 3,056 (+18,0 %) | ≤ 1,80 – 1,885 |

Points dans la tolérance (valeurs de `resultats.csv`) :

| Config | H98 | Pfus (MW) | Q | ⟨Te⟩ (keV) | βN | Pinj (MW) |
|---|---|---|---|---|---|---|
| `a_h1_90` | 1,90 | 455,05 (−13,3 %) | 13,75 (+1,1 %) | 13,11 | 2,850 | 33,10 |
| `a_h1_95` | 1,95 | 472,96 (−9,9 %) | 15,19 (+11,7 %) | 13,47 | 2,940 | 31,13 |
| `t_h1_90` | 1,90 | 460,36 (−12,3 %) | 15,04 (+10,6 %) | 13,05 | 2,825 | 30,61 |
| `he3_h1_80` | 1,80 | 464,57 (−11,5 %) | 13,04 (−4,1 %) | 12,51 | 2,770 | 35,61 |

## 3. Pourquoi Pfus et Q ne se calent pas ensemble

- Pinj n'est pas une entrée : la base impose un plasma 100 % non inductif avec γ_CD fixé (déduit du
  tableau 1), donc P_CD = (1 − fBS) Ip n20 R0 / γ_CD. Quand H98 monte, β monte, le bootstrap monte et
  Pinj baisse : lecture a, Pinj 37,08 → 25,33 MW entre H98 1,8 et 2,1 (`a_h1_80`, `a_h2_10`).
- fBS déduit de Pinj par cette relation (déduction, pas une sortie de PROCESS) : 0,645 à H98 1,8
  (publié 0,63, cohérent), 0,758 à H98 2,1. Au point où Pfus = 525 MW, βN vaut 2,95 à 3,21 contre 2,59
  publié (+14 à +24 %).
- Donc, dans PROCESS, obtenir 525 MW à ⟨n⟩ 1,3e20 et B0 9,2 T demande nettement plus de β que l'article
  (βN +14 à +24 %). C'est la même chose vue autrement que l'écart de 047 : à βN ≈ 2,6-2,7 et H98 1,8,
  PROCESS donne ≈ 420-435 MW (`a_h1_80`, `k_h1_80`, `t_h1_80`). L'écart sur Pfus est un écart de
  puissance de fusion par unité de pression (profils, dilution, part de β due aux α rapides), pas
  seulement de confinement. Le terme précis n'est pas isolé ici.
- L'hélium est le levier le plus efficace par unité d'hypothèse non publiée : passer de 5 % à 3 %
  (Zeff 1,201 → 1,161, contre « Zeff ≈ 1,2 supposé » dans le texte) vaut le même gain que H98 +5 %
  (`he3_h1_80` 464,57 MW contre `a_h1_85` 436,74 et `a_h1_90` 455,05).

## 4. Lecture « κ 1,84 = κ95 »

Volume 152,05 m³ (+7,8 % sur 141 publié) et fBS déduit 0,727 dès H98 1,8 (`k_h1_80`, Q +12,0 % pour Pfus
−17,1 %) : Q sort de la tolérance avant que Pfus y entre. Cette lecture est la moins compatible avec le
tableau 1 (volume et fBS), ce qui confirme que κ 1,84 publié est un κ de séparatrice.

## 5. Conclusion (provisoire)

- Le critère de A-04 (Pfus et Q à ±15 %) est **satisfait formellement** dans deux cas : (i) entrées
  publiées + He 3 % (hypothèse non publiée, Zeff 1,16 au lieu de ≈ 1,2) ; (ii) H98 relevé de 4 à 9 %
  (1,876-1,964) au-dessus du H98 publié. Aucun des deux n'est une reproduction « aux entrées publiées
  seules » : ce sont des calages d'une entrée non publiée ou d'une entrée publiée dont la cohérence est
  déjà mise en doute (τE, 047).
- Pfus et Q ne peuvent pas être retrouvés exactement en même temps : à Pfus 525 MW, Q est trop haut de
  +32 % au moins. L'écart vient du couple « β nécessaire / bootstrap » : PROCESS a besoin de βN ≈ 3,0-3,2
  pour 525 MW là où l'article annonce 2,59.
- Cela nuance la PR #1 (« −20 % hors tolérance ») : l'écart de −20 % au H98 publié est réel, mais il
  tombe dans la tolérance avec des ajustements de 5 à 9 % ; le désaccord qui reste est celui du β (et du
  τE publié, 047).
- Statut proposé : A-04b VALIDE (chaque chiffre cité vient de `resultats.csv`) ; A-04 **A RELIRE** :
  une autre exécution doit juger si un calage He 3 % ou H98 1,9 est acceptable comme reproduction, en
  attendant la réponse d'Antoine sur la PR #1.
- Question ouverte (nouvelle unité A-04c) : isoler le terme de Pfus/β (profils αn/αT, Ti/Te, β des α
  rapides, définition de βN) qui porte l'écart de β de +14 à +24 % à Pfus égal.

## 6. Relecture (2026-12-19 01:30, exécution différente de l'analyse) — A-04

Contrôles : `verif_049.py` relancé, sortie identique octet pour octet à `verif_049.txt`. Interpolations
refaites à la main (Pfus 525 MW à H98 2,103 : entre `a_h2_10` 524,00 et `a_h2_20` 555,68 ; bornes de
fenêtre 1,876 et 1,964 ; He 3 % jusqu'à 1,885 ; lecture κ95 vide) : justes. fBS déduits (0,645, 0,758,
0,727) justes. Script de relecture `relu_049.py`, sortie `relu_049.txt`.

**Une correction.** § 3 : « He 3 % vaut le même gain que H98 +5 % » est imprécis. `he3_h1_80`
(464,57 MW) se place entre `a_h1_90` (455,05) et `a_h1_95` (472,96), soit H98 **1,927 (+7,0 %)** par
interpolation (`relu_049.txt`).

**Une réserve que l'analyse ne mentionnait pas.** La base est en mode évaluation
(`i_process_run_mode = -2`, `references/arc_IN.DAT` l. 1) : seules les égalités sont résolues, les
inégalités sont seulement évaluées. `faisable = True` veut dire ici `ifail` = 1, pas « toutes les
contraintes tenues ». Sur les 19 points, 4 contraintes sont violées partout (`ineq_con035` quench TF
−9,273, `ineq_con031` et `ineq_con032` contraintes mécaniques TF −0,493 et −0,15 : aimant ARTIFICIEL,
sans effet sur Pfus et Q), plus deux contraintes physiques : PsepBt/qAR (`ineq_con068`, −0,34 à −0,86)
et τα/τE ≥ 5 (`ineq_con062`, borne `f_t_alpha_energy_confinement_min` 5 de la base). Point utile pour le
jugement : **τα/τE est satisfaite à He 5 % et H98 1,8 (`a_h1_80`), violée à He 3 % (`he3_h1_80` −0,426,
la pire valeur des 19 points)**. Le calage « He 3 % » est donc moins cohérent avec l'hypothèse de
confinement des cendres de la base que le choix He 5 % initial (`relu_049.txt`, § 3).

**Mesure de l'écart de β** (pour A-04c) : Pfus/βN² vaut 78,3 MW au tableau 1 (525 / 2,59²), et 51,0 à
66,6 MW dans PROCESS (`a_h2_10` 51,0, `a_h1_80` 58,7, `he3_h1_80` 60,6, `t_h1_80` 60,4, `k_h1_80` 66,6 avec
V +10 %) : à β égal, PROCESS produit 15 à 35 % de fusion de moins que l'article. C'est cet écart, et non
le confinement, qu'il faut expliquer terme par terme.

**Jugement sur A-04 : non validée.**
1. Précédent A-03 (DESK, reprise 1) : un point dans la tolérance obtenu en déplaçant une entrée non lue
   dont l'effet est plus grand que l'écart n'a pas été accepté comme reproduction ; ITER n'a été validé
   qu'avec des entrées toutes sourcées. He 5 % → 3 % déplace Pfus de +11,1 % (`a_h1_80` → `he3_h1_80`),
   autant que l'écart restant : même situation.
2. He 3 % est en plus pénalisé par τα/τE (ci-dessus) ; H98 1,90-1,96 contredit une entrée publiée (1,8).
3. L'autre voie du critère (« écart expliqué terme par terme ») n'est pas remplie : le terme qui porte
   Pfus/βN² n'est pas isolé (A-04c).
Ce qui est acquis (provisoire) : avec les entrées publiées et un choix d'impuretés compatible avec
Zeff ≈ 1,2, PROCESS donne ARC à −20 % sur Pfus et −17 % sur Q (047), et l'incertitude des entrées non
publiées (He, δ) suffit à couvrir l'écart. A-04 passe à `A FAIRE`, dépendante de A-04c.

## 7. Correction (A-04c, 2026-12-19 02:40)
La comparaison Pfus/βN² du § 6 est faussée par la définition : le `betaN` de PROCESS inclut 14,0-17,1 %
de pression non thermique (α rapides), alors que le βN publié (2,59) est thermique. Avec le βN thermique,
la physique de PROCESS au point publié (⟨n⟩ 1,3e20, ⟨T⟩ 14 keV, V 141 m³) donne Pfus 508,7 MW (−3,1 %) et
Pfus/βN_th² 76,6 MW contre 78,3 : il n'y a pas de déficit de fusion par unité de pression. L'écart de
`a_h1_80` vient pour −16,1 % de ⟨Te⟩ (12,37 au lieu de 14 keV). Voir `../../calculs/a04c_arc_pfus_beta/README.md`.
