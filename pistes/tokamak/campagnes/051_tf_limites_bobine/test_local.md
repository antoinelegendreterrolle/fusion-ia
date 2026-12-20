# Test local de la campagne 051 (2026-12-20, 5 configurations, `runs/` non versionné)

But : vérifier que la campagne est bien formée (départ injecté depuis la solution de `050/t20`, noms
des limites acceptés par PROCESS v3.4.2). PROCESS v3.4.2 installé par `scripts/setup.sh process`,
4 workers. Ces chiffres ne servent pas à conclure : ils seront remplacés par `resultats.csv` calculé
par GitHub Actions.

| config | limite relâchée | R0 (m) | B_pk_T | coût (m$/kWh) | t_quench (s) | marge c32 | marge c33 | marge c36 |
|---|---|---|---|---|---|---|---|---|
| t20 | aucune (contrôle) | 8,253959 | 11,2559 | 542,526 | 7,697 | 0,0678 | 0 | 0,1072 |
| c31_105 | sig_tf_case_max ×1,05 | 8,228135 | 11,3032 | 538,954 | 7,564 | 0,0243 | 0 | 0,0897 |
| c33_105 | f_j_tf_wp_critical_max ×1,05 | 8,252952 | 11,2564 | 542,153 | 7,714 | 0,0682 | 0,0066 | 0 |
| c34_105 | v_tf_coil_dump_quench_max_kv ×1,05 | 8,250900 | 11,2559 | 542,071 | 7,421 | 0,0695 | 0 | 0,1073 |
| c35_105 | temp_tf_conductor_quench_max ×1,05 | 8,249229 | 11,2591 | 541,803 | 7,764 | 0,0698 | 0 | 0,1066 |

Contrôles :
- `t20` local = `050/t20` (8,25395880 m) à 1e-8 près : l'injection de la solution comme point de
  départ reproduit la continuation de 050.
- 5/5 faisables (`ifail` 1), 11 contraintes saturées chacune.
- À vérifier à l'analyse (indices, pas des conclusions) : avec `f_j_tf_wp_critical_max` relâché, c33
  se desserre et c'est la marge de température du supraconducteur (c36) qui sature ; avec le boîtier
  relâché, la contrainte du conduit (c32) se rapproche (0,0678 → 0,0243).
