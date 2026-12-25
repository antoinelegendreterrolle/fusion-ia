# A-05i13 — Audit de la limite de β dans les bases et les campagnes

**Question.** Toutes les bases (`references/iter*`, `sparc*`, `arc*`, `large_tokamak*`) portent
`beta_norm_max = 3.0` sans `i_beta_norm_max` ; PROCESS v3.4.2 applique alors l'échelle de Wesson,
βN thermique ≤ 4 lᵢ = 3,6 (diagnostic de `campagnes/058_figure7_levier_betaN/analyse.md`, § 3, vérifié par
le test local de `campagnes/059_figure7_betaN_saisi/test_local.md`). Quelles campagnes sont touchées, et
quelles conclusions citent « 3,0 » à tort ?

**Méthode (sans calcul).** `audit_beta.py` (sortie `audit_beta.txt`) lit tous les `campagnes/*/resultats.jsonl`
et, pour chaque configuration faisable, la marge de la contrainte 24 (« ⟨β⟩ upper limit », `i_beta_component`
1 = β thermique dans toutes les bases). Marge = 1 − β/β_max (contrôle : 058 `k_c7`, marge 0,33 pour βN thermique
2,422 / 3,6, `058/analyse.md`). Un point aurait violé une limite 3,0 si sa marge est < 1 − 3,0/3,6 = 0,1667.
Le βN thermique d'un point est 3,6 × (1 − marge) ; la colonne `betaN` des résultats est le βN **total**
(α rapides compris, `049/analyse.md` § 7). Exception : dans 059, `i_beta_norm_max` vaut 0 et la limite est la
valeur saisie ; le seuil 1/6 n'y a pas de sens.

## Résultats (`audit_beta.txt`)

- 1457 configurations faisables dans 60 campagnes (046 : aucune) ; β saturée (marge < 1e-3) dans 42, toutes
  dans 007, 014, 056, 058, 059 ; marge < 1/6 dans 110, toutes dans la machine de 400 MWe
  (`large_tokamak*`) : 007, 014, 037, 044, 048, 056, 058, 059.
- **Reproductions (A-02 à A-04) : non touchées.** Marge minimale SPARC 0,6509 (061 `an43_h1150_fni25`) ;
  004 0,6801, 006 0,7078, 031 0,7078, 036 0,7164, 057 0,7164, 060 0,7102. ITER : 012 0,4063, 026 0,4909,
  027 0,4978, 028 0,5182. ARC : 047 0,2977, 049 0,2266, 052 0,2172, 055 0,1899 (βN thermique 2,92 au plus,
  sous 3,0). Aucune n'aurait été limitée par une limite 3,0.
- **Base de la machine de 400 MWe** : marge 0,2140 au point de référence (`ref_rr06`, βN total 3,326,
  029-045), 0,3273 pour la base rr 1,0 (`ref` de 035 et 050, βN total 2,805) : la référence passe sous 3,0.
- **Leviers de A-05 (densité, q95, hfact)** : les points relâchés tournent à βN thermique 3,0-3,6 (détail en
  fin de `audit_beta.txt`). Exemples : 014 `dnh1_4` à `dnh2_0` et `q2_0` saturés (3,6) ; 044 `l_dn2_00`
  3,496, `l_q2_00` 3,421 ; 048 `p7_dn2_00` 3,406, `f7_q2_00` 3,241 ; 007 `h1_5` saturé, `h1_3` 3,109. Leurs
  gains (R0, capex) sont donc obtenus **avec une limite de 3,6** ; avec 3,0, ils seraient plus petits. Le seul
  chiffrage existant est celui de 059 (densité ×2, q95 2,0 : limite 3,0 → capex +8 %, `059/analyse.md`).

## Conclusions qui citent la limite

| Fichier | Ce qui est écrit | État |
|---|---|---|
| `campagnes/056_figure7_densite_q95/analyse.md` l. 12, 91, 95 | « `beta_norm_max` 3,0 » | **faux**, déjà corrigé par une note en tête (A-05i11, 2026-12-22) |
| `campagnes/007_confinement_hfact/analyse.md` l. 42 | « limite de β … celle de la référence (Troyon) ; sa valeur (6,0 %) … non sourcée » | imprécis : c'est βN thermique 3,6 (Wesson) ; note ajoutée en tête (2026-12-23) |
| `campagnes/014_densite_q95/analyse.md` l. 31, 39, 44 | « ⟨β⟩ upper limit » sans valeur | juste ; note ajoutée en tête (2026-12-23) pour la valeur |
| `campagnes/037`, `044`, `048` | β nommée sans valeur | justes |
| `049/analyse.md` l. 69 (« βN ≈ 3,0-3,2 ») | βN total nécessaire à ARC, pas la limite | sans rapport |

Aucune autre conclusion ne cite « 3,0 » comme limite appliquée (`grep` sur tous les `.md` de `pistes/`, `docs/`,
`STATUT.md`, 2026-12-23).

## Proposition (tranchée par l'agent dans S-03 le 2026-12-25 : option 1, voir `DESK.md`, S-03 et A-05i14)

Les bases disent 3,0 et appliquent 3,6. Deux choix, à trancher (changement de base = unité dédiée, A-05i14) :
1. `i_beta_norm_max = 1` écrit explicitement : rien ne change dans les résultats, la base dit ce qu'elle fait ;
2. `i_beta_norm_max = 0` et `beta_norm_max` choisi (3,0 ou autre, à sourcer) : les leviers de densité et de
   q95 de la machine de 400 MWe sont à recalculer (059 donne l'ordre de grandeur : +8 % de capex à densité ×2).
La valeur de la littérature pour la limite sans paroi (βN ≈ 2,8-3,5) est **[à vérifier]** (`058/analyse.md`).

**Statut** : provisoire (règle 3 : chaîne sur la machine de 400 MWe non reproduite sur une machine publiée de
même taille). Chaque chiffre ci-dessus est dans `audit_beta.txt`.
