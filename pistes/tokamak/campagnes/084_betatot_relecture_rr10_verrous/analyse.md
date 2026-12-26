# Analyse — 084_betatot_relecture_rr10_verrous (A-05i16)

**Question** (`campagne.json`) : les chaînes `hfact` (`h/l_hf`), q95 (`h/l_q`) et densité (`h/l_dnh`) de
`037_relecture_rr10_verrous` (figure de mérite R0, machine de 400 MWe) avec la limite βN ≤ 3,6 sur le β **total**.

Chiffres : `resultats.csv` de 084 et 037 ; `calculs/a05i16_bascule_beta_total/compare.py` (→ `compare.txt`),
`leviers.py` (→ `leviers.txt`). « coût » = `coe_mUSD_kWh_1990`, comme dans l'analyse de 037. **Provisoire** (règle 3).

## 1. Contrôles
32/32 faisables, statuts inchangés. Les 22 points à βN total ≤ 3,6 dans 037 sont inchangés à ≤ 3,9e-7 en relatif
(`ref` 8,34772 m, `ref_h` 8,30607 m).

## 2. Points touchés (10), contre `ref_h` (convention du tableau de 037) puis `ref`

| Point | 037 R0 / coût vs `ref_h` | 084 R0 / coût vs `ref_h` | 084 vs `ref` | Pinj 037 → 084 |
|---|---|---|---|---|
| `h_dnh1_6` | −12,97 % / −19,20 % | −12,47 % / −18,31 % | −12,90 % / −7,92 % | 200 → 200 |
| `h_dnh2_0` | −15,58 % / −22,10 % | **−14,16 % / −19,56 %** | −14,59 % / −9,34 % | 200 → 200 |
| `h_q2_25` | −5,63 % / −11,62 % | −5,09 % / −10,48 % | −5,57 % / +0,91 % | 200 → 200 |
| `h_q2_0` | −6,48 % / −14,02 % | **−5,10 % / −10,49 %** | −5,57 % / +0,89 % | 200 → 200 |
| `h_hf1_5` | −8,77 % / −10,06 % | −7,39 % / −20,15 % | −7,85 % / −9,99 % | 200 → **75,1** |
| `l_hf1_5` | −7,97 % / −21,28 % | −7,39 % / −20,14 % | −7,85 % / −9,98 % | 75,1 → 75,1 |

- « ⟨β⟩ upper limit » est active sur les 10 points (colonne `actives`). **La phrase de 037 « la limite de β n'est
  jamais active à rr 1,0 » est fausse avec le β total** pour les leviers poussés (densité ≥ ×1,6, q95 ≤ 2,25,
  `hfact` 1,5).
- `h_hf1_5` change de branche : il quitte Pinj 200 MW pour Pinj 75,1 MW et rejoint `l_hf1_5` (R0 7,69225 contre
  7,69258 m) ; son coût baisse (542,89 → 482,00) bien que R0 monte (+1,52 %).
- `h_dnh2_0` = `l_dnh2_0` (7,13012 m) et `h_q2_0` = `l_q2_0` (7,88267 m) : les deux chaînes se rejoignent comme dans 037 ;
  égaux aussi à 083 `l_dn2_00` (7,12995 m, −0,002 %) et `l_q2_00` (7,88267 m).

## Conclusion (provisoire)
Au R0, l'ordre des leviers de 037 tient (densité ×2 −14,6 % > `hfact` 1,5 −7,9 % > q95 2,0 −5,6 %, contre `ref`), mais
chacun perd 0,6 à 1,4 point de R0 et la limite de β devient le relais de la densité, de q95 et de `hfact` poussés. La
phrase « β jamais active à rr 1,0 » de `037_*/analyse.md` est annotée. Effet attendu après 072, pas de PR.
