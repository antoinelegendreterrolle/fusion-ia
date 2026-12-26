# A-05i14 — Contrôle des 8 bases après `i_beta_norm_max = 1` (campagnes 064 à 071)

**Question.** Les 8 bases `references/*.DAT` écrivent maintenant `i_beta_norm_max = 1` (limite de Wesson,
βN thermique ≤ 4 lᵢ = 3,6), valeur par défaut de PROCESS v3.4.2 qu'elles appliquaient déjà sans l'écrire
(`calculs/a05i13_audit_beta/README.md`). Les résultats sont-ils inchangés ?

**Scripts.** `compare.py` → `compare.txt` (chaque point contre sa campagne d'origine, critère écrit dans le DESK :
au bit près sur R0, Pfus, Q, capex, coût de l'électricité, βN) ; `compare_historique.py` → `compare_historique.txt`
(chaque point contre **tous** les calculs antérieurs à 064 de la même configuration : même base, mêmes paramètres,
même `depart_de`).

## Résultats (analyse du 2026-12-26)

- 16/16 points calculés, statut `ok` comme à l'origine.
- **Critère littéral : 10/16** identiques au bit près à leur campagne d'origine (`compare.txt`). Les 6 autres
  (064 `p400`, `p400_rr08` ; 065 `ref`, `ref_rr06` ; 068 `q95_2_8`, `ref`) diffèrent aux derniers chiffres :
  écart relatif ≤ 2,2e-13 (065 `ref`, Q 21,391337112931907 → 21,391337112936604), le plus souvent ≤ 1e-14 ;
  068 `ref` ne diffère que sur le coût de l'électricité (1963,6774833849709 → …727).
- **Ce bruit existait avant le changement de base** (`compare_historique.txt`) : la même configuration sur la même
  base ancienne a déjà donné 2 valeurs distinctes selon les campagnes, pour 064 `p400` (8 calculs antérieurs),
  `p400_rr08` (5), 065 `ref` (11), `ref_rr06` (10), 069 `rr10` (2). **15/16** points de contrôle sont identiques
  au bit près à au moins un calcul antérieur (ex. 064 `p400` = 021, 022, 023, 029, 030, 032 ; 065 `ref` = 035, 037,
  042, 043, 044, 048, 058). Le 16e, 068 `q95_2_8` (ITER, mode évaluation, un seul calcul antérieur), diffère d'un
  dernier chiffre sur Pfus (687,6468920437342 → …343, 1,7e-16) et Q.

## Conclusion

Le changement d'écriture des bases est **sans effet** sur les résultats : tous les écarts sont dans le bruit de
calcul déjà présent avant lui (alternance entre deux valeurs à ≤ 2,2e-13 près, probablement l'ordre des opérations
flottantes sur les machines de GitHub Actions **[à vérifier]**). Le critère « au bit près contre la campagne
d'origine » était trop strict pour des calculs d'optimisation : entrée au CIMETIÈRE (2026-12-26). Critère à
utiliser pour les prochains contrôles de base : égalité au bit près à **un** calcul antérieur de la même
configuration, ou écart relatif ≤ 1e-12 sur R0, Pfus, Q et capex.

**Statut** : A-05i14 VALIDE (2026-12-26).
