# A-05i16 — Bascule des 8 bases au β total (`i_beta_component = 0`)

**Statut** : VALIDE (provisoire), campagnes 073 à 084 analysées le 2026-12-26.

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

## Résultat (2026-12-26)

Scripts : `compare.py` (→ `compare.txt`, point par point contre la campagne d'origine), `compare_historique.py`
(→ `compare_historique.txt`, contrôles contre tous les calculs antérieurs), `leviers.py` (→ `leviers.txt`).

- **Contrôles 073-080 (16/16)** : SPARC, ITER, ARC (mode évaluation) identiques au bit près à un calcul antérieur ;
  les 4 points optimisés du grand tokamak (073, 074) à ≤ 5,0e-10, sous la tolérance du solveur (`epsvmc` 1e-7) :
  la contrainte 24, inactive, a changé de valeur (CIMETIÈRE, tolérances).
- **Points à βN total ≤ 3,6 d'origine** : inchangés à ≤ 1,9e-6 en figure R0 (083, 084) ; bruit de chaîne ≤ 0,21 %
  en figure 7 (081, 082).
- **Leviers au β total** (limite active sur les 63 points touchés recalculés) :

| Levier | Figure 7 (capex vs `c7`) | Figure R0 (R0 / coe vs `ref`) |
|---|---|---|
| densité ×2 | −19,20 % → **−17,96 %** (081 `p7_dn2_00`) | −16,00 / −12,19 % → **−14,59 / −9,34 %** (083 `l_dn2_00`) |
| q95 2,0 | −9,02 % → **−8,97 %** (081 `f7_q2_00`) | −6,96 / −3,13 % → **−5,57 / +0,89 %** (083 `l_q2_00`) |
| densité ×2 + q95 2,0 | −20,97 % → **−18,10 %** (082 `d_dn2_q2_00`) | — |
| `hfact` 1,5 | (βN ≤ 3,04, inchangé) | −8,43 / −11,27 % → **−7,85 / −9,98 %** (084 `l_hf1_5`) |

- 082 `d_dn2_q2_00` 8642,15 M$ = 072 `t_dn2_q2_00` 8646,16 à −0,046 %.
- Analyses 037, 044, 048, 056 annotées en tête (« Mise à jour A-05i16 »).
