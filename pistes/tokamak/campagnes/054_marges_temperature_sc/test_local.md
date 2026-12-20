# Test local de la campagne 054 (2026-12-20, 4 configurations, `runs/` non versionné)

But : vérifier que la campagne est bien formée et que `tmargmin = 0` rend effectives les marges saisies
(rien de conclusif). PROCESS v3.4.2 (`scripts/setup.sh process`), `campagne.py --workers 4`, 8 min 52 s au total.
4/4 faisables, 11 contraintes saturées chacune.

| Config | R0 (m) | B_pk (T) | coe (m$/kWh 1990) | marge c60 | marge c36 | durée (s) |
|---|---|---|---|---|---|---|
| `ctl` (marges 1,5/1,5 K) | 8,162016 | 11,3343 | 525,343 | 1,4e-9 | 2,8e-8 | 51,9 |
| `cs_135` (CS 1,35 K) | 8,154780 | 11,3477 | 524,935 | 1,8e-10 | 5,2e-10 | 33,9 |
| `tf_135` (TF 1,35 K) | 8,161546 | 11,3442 | 525,670 | 1,4e-9 | 6,3e-9 | 422,3 |
| `t150` (Tresca ×1,5, 1,5/1,5 K) | 7,960095 | 11,7359 | 519,807 | 2,0e-11 | 2,5e-9 | 109,6 |

- Contrôles : `ctl` = `053/ctl` (8,162017 m) à −1e-5 % ; `t150` = `053/cs_150` (7,960237 m) à −0,0018 % :
  le basculement `tmargmin = 1.5` → `tmargmin = 0` + marges saisies à 1,5 K est neutre.
- Le défaut de 053 est corrigé : `cs_135` bouge (R0 −0,089 %), alors que `053/c60_110` ne bougeait pas.
- Indice seulement : `tf_135` ne rend que −0,006 % de R0 et prend 422 s (à surveiller dans la campagne).
