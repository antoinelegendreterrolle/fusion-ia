# Analyse — campagne 044 : `hfact`, densité et q95 sur la branche Pinj 75 MW (A-05i7)

> **Mise à jour A-05i16 (2026-12-26) — limite de β sur le β total.** Depuis A-05i16, les bases appliquent βN ≤ 3,6 au β total (`i_beta_component = 0`). Les 13 points à βN total > 3,6 (`l_dn1_50` à `l_dn2_00`, `l_q2_00` à `l_q2_30`) sont recalculés dans `083_betatot_hfact_q95_densite_branche_basse/analyse.md` : contre `ref`, densité ×2 **R0 −14,59 % / coût −9,34 %** (au lieu de −16,00 % / −12,19 %), q95 2,0 **R0 −5,57 % / coût +0,89 %** (au lieu de −6,96 % / −3,13 %), q95 sort de sa borne sous ≈ 2,3 ; `hfact` 1,5 (037 `l_hf1_5`) −7,85 % / −9,98 % (au lieu de −8,43 % / −11,27 %, `084_*/analyse.md`). Classement au R0 inchangé.

> **Provisoire** (règle 3 de CLAUDE.md) : chaîne 0D reproduite sur SPARC et ITER (±15 %, rr 1,0), pas encore sur ARC (A-04) ; machine = « grand tokamak » d'exemple de PROCESS (base `references/large_tokamak_rr10_IN.DAT`, R0 ≤ 12 m, 400 MWe). Toutes les valeurs viennent de `resultats.csv` (tableaux et écarts imprimés par `tables_analyse.py`, `python3 -I tables_analyse.py`, qui lit aussi les `resultats.csv` de 043 et 037). Coûts en m$/kWh 1990 (colonne `coe_mUSD_kWh_1990`) : seules les variations relatives ont un sens.

**Question.** La cartographie de A-05i (037) a suivi la branche « Pinj 200 MW » de PROCESS, plus chère. Sur la branche « Pinj 75 MW » : (1) R0 et coût de `hfact` 0,86 à 1,20, par une chaîne montante (`m_c`) et une chaîne descendante depuis `ref` (`l_c`) ; (2) gain d'une densité ×1,05 à ×2,0 (`l_dn*`) et d'un q95 minimal 2,9 à 2,0 (`l_q*`) ; les chaînes restent-elles à Pinj ≈ 75 MW ?

## Résultat brut : 116 faisables sur 116
- **Contrôles** : les 35 configurations communes avec 043 (`ref`, `ref_h`, `ref_rr06/08`, `h_c118` … `h_c070`, `m_c071` … `m_c085`) ont le même R0 et le même coût **au bit près** (0 différence), dont `m_c085` 9,779021685779508 m. Sur 21 noms communs avec 037, 20 sont identiques ; `l_q2_25` diffère parce que la chaîne qui y mène n'est pas la même (pas de 0,05 au lieu de 0,25).

## 1. `hfact` 0,86 à 1,20 : une seule branche Pinj 75 MW, moins chère de 10-11 % que celle de 037

| H | `m_c` R0 (m) | `m_c` coût | `m_c` Pinj (MW) | `l_c` ΔR0 / Δcoût vs `m_c` | `h_c` coût (Pinj 200) | Δcoût `m_c`/`h_c` | `m_c` ΔR0 / Δcoût vs `ref` |
|---|---|---|---|---|---|---|---|
| 0,86 | 9,72124 | 688,53 | 75,35 | −0,01 % / −0,05 % | – | – | +16,45 % / +28,57 % |
| 0,90 | 9,49856 | 660,42 | 75,04 | −0,00 % / −0,00 % | 734,56 | −10,09 % | +13,79 % / +23,32 % |
| 0,96 | 9,20329 | 625,33 | 75,05 | −0,00 % / −0,01 % | – | – | +10,25 % / +16,77 % |
| 1,00 | 9,02901 | 605,65 | 75,05 | −0,01 % / −0,02 % | 677,08 | −10,55 % | +8,16 % / +13,10 % |
| 1,04 | 8,86917 | 588,11 | 75,05 | −0,00 % / −0,01 % | 658,94 | −10,75 % | +6,25 % / +9,82 % |
| 1,08 | 8,72401 | 572,68 | 75,06 | −0,00 % / −0,01 % | 642,72 | −10,90 % | +4,51 % / +6,94 % |
| 1,12 | 8,58884 | 558,81 | 75,07 | −0,00 % / −0,01 % | 628,27 | −11,06 % | +2,89 % / +4,35 % |
| 1,16 | 8,46225 | 546,26 | 75,07 | −0,00 % / −0,00 % | 615,29 | −11,22 % | +1,37 % / +2,01 % |
| 1,18 | 8,40208 | 540,42 | 75,08 | −0,00 % / −0,00 % | 609,29 | −11,30 % | +0,65 % / +0,92 % |
| 1,20 | 8,34383 | 534,89 | 75,08 | – | – | – | −0,05 % / −0,12 % |

(Tableau complet, pas de 0,01, imprimé par `tables_analyse.py`.)
- Les 35 pas de `m_c086` à `m_c120` restent sur Pinj 75,04-75,35 MW ; la chaîne descendante `l_c` depuis `ref` retombe sur les mêmes points à ≤ 0,013 % de R0 et ≤ 0,051 % de coût : **la branche basse est unique et sans hystérésis** sur 0,86-1,20.
- `m_c120` ne retrouve pas `ref` au bit près : R0 −0,05 %, coût −0,12 % ; il est identique (0,00 %) à `l_b15` de 037 (borne de `hfact` relevée, départ `ref`). `ref` (démarrage à froid) est donc un point voisin, non tout à fait convergé au même endroit que les continuations.
- À chaque `hfact` commun de 0,90 à 1,18, la branche basse est moins chère de **10,09 à 11,30 %** que la chaîne `h_c` de 037 ; avec 043 (0,75-0,85 : −9,08 à −9,84 %), l'écart est établi sur toute la plage 0,75-1,20 et croît régulièrement avec H.
- **Prix du confinement, branche basse** : de H 1,2 à H 1,0, R0 +8,16 % et coût +13,10 % (contre `ref`) ; A-05i donnait, sur la branche Pinj 200, R0 +8,88 % contre `ref_h`. Les écarts relatifs de R0 tiennent à 0,7 point près ; la forme coût(`hfact`) est la même, translatée de −10 à −11 %.

## 2. Densité ×1,05 à ×2,0 : la chaîne quitte la branche basse à ×1,25

| config | R0 (m) | coût | Pinj (MW) | nₑ (10²⁰ m⁻³) | ΔR0 / Δcoût vs `ref` |
|---|---|---|---|---|---|
| `l_dn1_05` | 8,24213 | 522,17 | 75,10 | 0,755 | −1,26 % / −2,49 % |
| `l_dn1_10` | 8,14843 | 511,07 | 75,11 | 0,778 | −2,39 % / −4,57 % |
| `l_dn1_15` | 8,06312 | 501,58 | 75,13 | 0,801 | −3,41 % / −6,34 % |
| `l_dn1_20` | 7,98157 | 492,95 | 75,42 | 0,826 | −4,39 % / −7,95 % |
| `l_dn1_25` | 7,68811 | 531,05 | 200,00 | 0,959 | −7,90 % / −0,84 % |
| `l_dn1_40` | 7,44569 | 507,18 | 200,00 | 1,055 | −10,81 % / −5,29 % |
| `l_dn1_60` | 7,22774 | 487,63 | 200,00 | 1,188 | −13,42 % / −8,94 % |
| `l_dn2_00` | 7,01200 | 470,23 | 200,00 | 1,455 | −16,00 % / −12,19 % |

- Jusqu'à ×1,20 la chaîne reste à Pinj ≈ 75 MW ; à ×1,25 elle **saute** sur la branche Pinj 200 MW : R0 −3,68 % mais coût **+7,73 %** en un seul pas de 0,05. Au-delà, elle retombe exactement sur les points Pinj 200 de 037 (`l_dn2_00` = `h_dnh2_0` à 0,00 % ; `l_dn1_40`, `l_dn1_60` à ≤ 0,04 %). Il faut ×1,6 sur la branche Pinj 200 (`l_dn1_60`, 487,63) pour faire moins cher que ×1,2 sur la branche basse (492,95).
- **Écarts de A-05i** : ×2,0 donne R0 −15,58 % contre `ref_h` (inchangé), soit **−16,00 % de R0 et −12,19 % de coût contre `ref`**, la référence la moins chère (A-05i : −22,10 % de coût contre `ref_h`, gonflé par la référence chère). Le gain de coût du levier densité est donc à peu près moitié moindre qu'en lisant 037 contre `ref_h`.
- Aucun point Pinj 75 MW n'existe dans 044 au-delà de ×1,20 : on ne sait pas si la branche basse continue (et serait moins chère) ou s'arrête. → **A-05i8**.

## 3. q95 2,9 à 2,0 : même saut, à q95 2,5

| config | R0 (m) | coût | Pinj (MW) | ΔR0 / Δcoût vs `ref` |
|---|---|---|---|---|
| `l_q2_90` | 8,29912 | 527,36 | 75,09 | −0,58 % / −1,52 % |
| `l_q2_70` | 8,21535 | 513,47 | 75,11 | −1,59 % / −4,12 % |
| `l_q2_60` | 8,17712 | 507,16 | 75,25 | −2,04 % / −5,30 % |
| `l_q2_50` | 7,97402 | 553,32 | 200,00 | −4,48 % / +3,32 % |
| `l_q2_25` | 7,83787 | 533,36 | 200,00 | −6,11 % / −0,40 % |
| `l_q2_00` | 7,76665 | 518,74 | 200,00 | −6,96 % / −3,13 % |

- De 2,9 à 2,6, Pinj ≈ 75 MW ; à 2,5, saut sur la branche Pinj 200 (R0 −2,48 %, coût **+9,10 %**), puis les points de 037 (`l_q2_50`/`h_q2_5`, `l_q2_25`/`h_q2_25`, `l_q2_00`/`h_q2_0` à ≤ 0,04 %). **Aucun** point Pinj 200 jusqu'à q95 2,0 n'est moins cher que q95 2,6 sur la branche basse (518,74 contre 507,16).
- Pourtant la branche basse existe à q95 2,5 : en 037, `l_q2_5` (départ q95 2,75, pas de 0,25) y est resté (Pinj 77,34 MW, R0 8,14956 m, coût 502,22, −6,22 % contre `ref`). À la même borne q95 ≥ 2,5, PROCESS a donc deux solutions : R0 7,97402 / coût 553,32 (044) et R0 8,14956 / coût 502,22 (037). Le pas fin n'empêche pas le saut.
- **Écarts de A-05i** : q95 2,0 donnait −6,49 % de R0 et −14,06 % de coût contre `ref_h` ; contre `ref`, c'est −6,96 % de R0 mais **seulement −3,13 % de coût**. Sur la branche basse, q95 2,5-2,6 donne −5,3 à −6,2 % de coût pour −2,0 à −2,4 % de R0.

## 4. Lecture : les deux branches sont un compromis R0 contre coût
- Les deux sauts (densité ×1,25, q95 2,5) réduisent R0 et augmentent le coût, comme `ref` → `ref_h` à H 1,2 (R0 −0,50 %, coût +12,7 %, A-05h). La figure de mérite de la base est R0 d'après A-05e (DESK) ; elle n'est pas écrite dans `references/large_tokamak_rr10_IN.DAT`, c'est donc le défaut de PROCESS (**[à vérifier]** dans la doc v3.4.2). Dans ce cas, l'optimiseur fait ce qu'on lui demande : la branche Pinj 200 est celle du plus petit R0 dès que la densité ou q95 est relâché, la branche Pinj 75 celle du moindre coût. CIMETIÈRE (A-05b3) parlait déjà de « minimiser R0 ».
- **Classement des leviers contre `ref`, au coût, sur la meilleure branche calculée** : densité ×2,0 −12,19 % (R0 −16,00 %), `hfact` 1,5 −11,27 % (R0 −8,43 %, 037 `l_hf1_5`, Pinj 75), densité ×1,2 −7,95 % (R0 −4,39 %), q95 2,5 −6,22 % (R0 −2,37 %, 037 `l_q2_5`). Au R0, l'ordre de A-05i ne change pas (densité > `hfact` > q95).
- Seule une optimisation du coût (`i_figure_merit` = coût, A-05e) trancherait entre les branches pour chaque levier → **A-05i8**.

## Conclusion (provisoire)
1. Sur 0,86-1,20, la branche Pinj 75 MW est unique (montée et descente identiques à 0,05 % près) et moins chère de 10-11 % que celle de 037 ; les écarts relatifs de R0 de A-05i tiennent à moins d'un point.
2. Les leviers densité et q95 font repasser l'optimiseur sur la branche Pinj 200 (×1,25 ; q95 2,5) : R0 plus petit, coût plus haut (+7,7 % et +9,1 % au saut). Contre la référence la moins chère, q95 2,0 ne fait gagner que 3,1 % de coût (A-05i : 14,1 % contre `ref_h`), densité ×2 12,2 % (22,1 %).
3. Pas de désaccord avec une publication (cas d'exemple PROCESS, optima multiples déjà connus depuis A-05h) : pas de PR.
