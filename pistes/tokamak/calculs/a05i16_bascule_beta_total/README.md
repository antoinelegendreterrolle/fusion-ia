# A-05i16 — Bascule des 8 bases au β total (`i_beta_component = 0`)

**Statut** : ATTENTE CALCUL (campagnes 073 à 084), écrit le 2026-12-26.

**Changement.** Les 8 bases `references/*.DAT` passent de `i_beta_component = 1` (limite de Wesson
βN ≤ 4 lᵢ = 3,6 sur le β thermique) à `0` (β total, α rapides compris), convention retenue en A-05i15
(`calculs/a05i15_beta_total/README.md` : défaut de PROCESS v3.4.2, documentation `plasma_beta.md` ; βN mesurés de
Sips, arXiv:physics/0410263, p. 19-20). Le commentaire de `i_beta_norm_max` est corrigé (« total »).

**Portée attendue** (balayage des `resultats.csv` fait le 2026-12-26 : points faisables à βN total > 3,6 sans
`i_beta_component` saisi) : seules 7 campagnes sur la base `large_tokamak_rr10` en ont : 037 (10/75 points),
044 (13/116), 048 (6/54), 056 (36/52), 058 (10/14), 059 (6/16), 072 (2/9, contrôles). 058, 059 et 072 portent sur
la limite de β elle-même (déjà relues en A-05i15). Les reproductions SPARC, ITER et ARC (mode évaluation) ont un
βN total ≤ 3,565 (055).

**Campagnes** (générées par `genere_campagnes.py`, configurations copiées à l'identique) :

| Campagne | Copie de | Rôle |
|---|---|---|
| 073-080 | 064-071 | contrôle de base, 2 points par base ; βN total ≤ 3,33 : inchangés attendus (critère de A-05i14 : bit près à un calcul antérieur, ou ≤ 1e-12) |
| 081 | 048 (54) | figure 7 : leviers densité, q95, hfact |
| 082 | 056 (52) | figure 7 : addition densité + q95 |
| 083 | 044 (33 sur 116) | figure R0, branche Pinj 75 MW : chaînes `l_dn`, `l_q` |
| 084 | 037 (32 sur 75) | figure R0 : chaînes `h/l_hf`, `h/l_q`, `h/l_dnh` |

**À l'analyse** : comparer point par point à la campagne d'origine ; vérifier que les points à βN total ≤ 3,6
d'origine sont inchangés (≤ 0,04 %, bruit des chaînes), que 082 `d_dn2_q2_00` et `p7_dn2_00` retrouvent 072
`t_dn2_q2_00` (8646,16 M$) et `t_dn2_00` (8644,95 M$), puis corriger ou annoter les analyses, `STATUT.md` et
`composants.json` qui citent les leviers (−19,20 %, −20,97 %, −9,02 %).
