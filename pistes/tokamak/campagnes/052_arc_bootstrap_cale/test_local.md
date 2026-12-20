# Test local de la campagne 052 (2026-12-20, 5 configurations, `runs/` non versionné)

But : vérifier que la campagne est bien formée (rien de conclusif). PROCESS v3.4.2 installé par
`scripts/setup.sh process`, `campagne.py --workers 4`, 46 s au total.

| Config | Faisable | Pfus (MW) | Q | Pinj (MW) | fBS (MFILE) | alphaj | ⟨Te⟩ (keV) | βN |
|---|---|---|---|---|---|---|---|---|
| `ctl_h1_80` | oui | 418,043 | 11,273 | 37,082 | 0,6450 | 1,0 | 12,374 | 2,668 |
| `aj_h1_80` | oui | 438,514 | 9,724 | 45,098 | 0,5680 | 2,79 | 12,777 | 2,768 |
| `aj_h2_10` | oui | 547,547 | 15,837 | 34,574 | — | 2,79 | 15,050 | 3,336 |
| `wes_h1_80` | oui | 445,027 | 9,298 | 47,863 | 0,5415 | 3,606 (calculé) | 12,907 | 2,800 |
| `sau_h1_80` | oui | 287,323 | 54,127 | 5,308 | 0,95 (plafond `f_c_plasma_bootstrap_max`) | 1,0 | 9,889 | 2,066 |

- Contrôle : `ctl_h1_80` = `049/a_h1_80` (Pfus 418,04331101692367 MW, Q 11,273393410111526, Pinj
  37,08229596970117 MW : mêmes chiffres que `049/resultats.csv`).
- Indices seulement : un bootstrap plus faible augmente Pinj, donc le chauffage, donc Pfus à H98 égal.
  Le modèle de Sauter de PROCESS, avec ces profils paraboliques et q parabolique, bute sur le plafond 0,95.
- Le fBS de la ligne `aj_h2_10` n'a pas été relu (colonne ajoutée après ce run).
