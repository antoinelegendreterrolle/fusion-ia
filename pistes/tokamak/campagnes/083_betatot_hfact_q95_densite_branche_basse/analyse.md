# Analyse — 083_betatot_hfact_q95_densite_branche_basse (A-05i16)

**Question** (`campagne.json`) : les chaînes densité (`l_dn*`) et q95 (`l_q*`) de `044_hfact_q95_densite_branche_basse`
(figure de mérite R0, machine de 400 MWe, départ `ref`) avec la limite βN ≤ 3,6 sur le β **total**.

Chiffres : `resultats.csv` de 083 et 044 ; `calculs/a05i16_bascule_beta_total/compare.py` (→ `compare.txt`),
`leviers.py` (→ `leviers.txt`). « coût » = `coe_mUSD_kWh_1990`, comme dans l'analyse de 044. **Provisoire** (règle 3).

## 1. Contrôles
33/33 faisables, statuts inchangés. Les 20 points à βN total ≤ 3,6 dans 044 (`ref*`, `l_dn1_05` à `l_dn1_40`,
`l_q2_35` à `l_q2_90`) sont inchangés à ≤ 1,9e-6 en relatif ; `ref` R0 8,34772 m.

## 2. Leviers contre `ref` (même campagne)

| Point | 044 (β thermique) R0 / coût | 083 (β total) R0 / coût | βN total 044 → 083 |
|---|---|---|---|
| `l_dn1_50` | −12,26 % / −7,36 % | −12,16 % / −7,16 % | 3,616 → 3,600 |
| `l_dn1_60` | −13,42 % / −8,94 % | −12,91 % / −7,94 % | 3,682 → 3,600 |
| `l_dn2_00` | −16,00 % / −12,19 % | **−14,59 % / −9,34 %** | 3,855 → 3,600 |
| `l_q2_30` | −5,86 % / +0,27 % | −5,57 % / +0,89 % | 3,650 → 3,600 |
| `l_q2_00` | −6,96 % / −3,13 % | **−5,57 % / +0,89 %** | 3,963 → 3,600 |

- La contrainte « ⟨β⟩ upper limit » est active sur les 13 points touchés (colonne `actives`), absente dans 044.
- **q95** : de `l_q2_30` à `l_q2_00`, même point (R0 7,88267-7,88269 m) : q95 quitte sa borne basse (« q95 (min) »
  absent de `bornes_atteintes` de `l_q2_00` à `l_q2_30`, présent à `l_q2_35`, R0 7,88649 m). Le plancher utile de
  q95 est donc ≈ 2,3 avec le β total. Sur la branche Pinj 200 MW, le levier q95 est désormais **plus cher que `ref`**
  (+0,89 % de coût pour −5,57 % de R0).
- **Densité ×2,0** : R0 −16,00 % → −14,59 %, coût −12,19 % → −9,34 % ; la branche reste Pinj 200 MW (199,9 MW).

## Conclusion (provisoire)
Avec la limite sur le β total, la densité ×2 reste le premier levier au R0 (−14,6 %), q95 2,0 tombe à −5,6 % de R0 et
ne rapporte plus rien au coût. Le saut de branche Pinj 75 → 200 MW (×1,25, q95 2,5) n'est pas touché (βN ≤ 3,6 à ces
points). Corrections reportées dans `044_*/analyse.md`. Effet attendu après 072, pas de PR.
