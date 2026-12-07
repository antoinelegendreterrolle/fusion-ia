# Analyse — campagne 019 : puissance au-delà de 1250 MWe, R0 max 25 m, plafond de fusion 8000 MW (A-05d4)

> **Provisoire** (règle 3 de CLAUDE.md) : chaîne PROCESS reproduite sur SPARC (±10 %, A-02), pas sur ITER (A-03 non validée). Toutes les valeurs viennent de `resultats.csv` / `resultats.jsonl` de cette campagne (colonnes `R0_m`, `B0_T`, `Pfus_MW`, `Pnet_MW`, `Q`, `H`, `ne_m3`, `coe_mUSD_kWh_1990`, `Pinj_MW`, `bornes_atteintes`, `violees`, et marges de `contraintes` dans le jsonl).

## Résultat brut : 23 faisables sur 29
- Faisables (23) : chaîne `p400` à `p900` (6), `g925` à `g1200` (8), `e1210` à `e1250` (5), `f1300`, `f1350`, `h1300`, `h1350`.
- Non faisables (6, tous `ifail` 5) : `f1400`, `h1400` (le solveur a bougé, voir plus bas) ; `h1450`, `h1500`, `h1550`, `h1600` (non informatifs).
- **Contrôle** : `p400`, `p900`, `g925`, `g1000`, `g1100`, `g1200` redonnent 015 (R0 identique à 0,001 % près ; coût identique aux chiffres donnés) ; `e1250` redonne 017 (R0 12,40589 m, coût 357,65) ; `e1210` diffère de 017 de +0,0026 % sur R0 (11,87333 vs 11,87303 m) et de +0,07 % sur le coût (350,08 vs 349,82) : autre chemin de continuation (`g1200` → `e1210` ici, avec R0 max 15 m dans la chaîne), dans les 0,1 % du critère de la campagne.

## Au-delà de 1250 MWe : faisable jusqu'à 1350 MWe
| config | MWe | R0 (m) | B0 (T) | Pfus (MW) | Q | hfact | nₑ (m⁻³) | coût (m$/kWh) | Pinj (MW) | `ifail` |
|---|---|---|---|---|---|---|---|---|---|---|
| e1250 | 1250 | 12,406 | 5,930 | 3948,7 | 51,28 | 0,823 | 6,076e19 | 357,65 | 75,0 | 1 |
| f1300 | 1300 | 13,099 | 5,906 | 4110,5 | 53,30 | 0,789 | 5,731e19 | 370,91 | 75,0 | 1 |
| f1350 | 1350 | 13,839 | 5,882 | 4280,6 | 55,42 | 0,756 | 5,402e19 | 384,56 | 75,0 | 1 |
| f1400 | 1400 | 14,853 | 5,850 | 4503,3 | 58,19 | 0,716 | 5,006e19 | 489,10 | 75,0 | 5 |

- R0 : +5,6 % de 1250 à 1300 (12,406 → 13,099 m) et +5,6 % de 1300 à 1350 (→ 13,839 m) ; le coût augmente de +3,7 % à chaque palier de 50 MWe (357,65 → 370,91 → 384,56) ; à 1350 MWe il est de +16,4 % au-dessus du minimum de la série (330,3155 à 900 MWe, `p900`).
- **Les branches parallèles et la chaîne donnent le même résultat** : `f1300` = `h1300` (R0 13,09854 m identique) ; `f1350` vs `h1350` : R0 13,8394 vs 13,8392 m (0,0016 %), coût 384,56 vs 384,51 (0,01 %). Les deux points faisables ne dépendent donc pas du pas de continuation (50 ou 100 MWe depuis `e1250`).
- **Aucun plafond de la fiche ne limite** : Pfus 4280,6 MW à 1350 MWe pour un plafond relevé à 8000 MW ; R0 13,84 m pour un plafond de 25 m. Hfact baisse (0,823 → 0,756) : le besoin de confinement diminue quand la machine grossit.
- Q = 55,4 à 1350 MWe, avec Pinj = 75,0 MW (valeur `p_hcd_primary_extra_heat_mw` du cas) : c'est une machine presque ignitée, hors de ce que le modèle calibre sur ITER (Q = 10) : **extrapolation**, à ne pas lire comme une prédiction.

## Ce qui sature à 1350 MWe
- `f1350` : dix marges de contraintes sont inférieures à 1e-5 en valeur absolue (jsonl), parmi lesquelles PsepBt/(q95·A·R0) (5,2e-10), Psep > P_LH, τα/τE, puissance nette, boîtier TF, tension de décharge et densité de courant du point chaud du quench, Tresca du CS. Bornes de variables atteintes : q95 min (3,0), `t_tf_superconductor_quench` max (100 s), `dx_tf_turn_steel` min, `f_a_tf_turn_cable_copper` max, `f_nd_alpha_thermal_electron` max.
- `dr_cs` = 0,3031 m à 1350 MWe : à 1 % de la borne min (0,3 m, `boundl(16)`).

## La perte de faisabilité à 1400 MWe : le solveur a bougé, mais ne converge pas
| config | départ | R0 (m) | Pnet (MW) | Pfus (MW) | violations principales | bornes atteintes |
|---|---|---|---|---|---|---|
| f1400 | e1250 (pas de 150 MWe) | 14,8535 | 1397,4 | 4503,3 | PsepBt/qAR −0,68 % ; puissance nette −0,19 % | `dr_cs` min (0,3 m), `dr_tf_nose_case` min (0,05 m), `t_tf_superconductor_quench` max, `c_tf_turn` max (90 kA), q95 min |
| h1400 | h1350 (pas de 50 MWe) | 14,8512 | 1400,0 | 4528,0 | τα/τE −0,091 % ; Psep > P_LH −0,033 % | mêmes bornes |

- Les deux essais aboutissent à des points voisins (R0 14,85 m, écart 0,015 %) mais **différents** (Pfus 4503 vs 4528 MW) ; les violations sont toutes inférieures à 0,7 %. Ce n'est pas un solveur immobile (contrairement à 018 et 020) : R0 passe de 13,84 à 14,85 m.
- Quatre bornes de variables sont atteintes en même temps à 1400 MWe, dont trois qui ne l'étaient pas à 1350 (`dr_cs` min, `dr_tf_nose_case` min, `c_tf_turn` max ; `dr_tf_nose_case` vaut 0,05 m dans `f1400` contre 0,4812 m dans `f1350`). **Hypothèse (non testée)** : le mur est l'épaisseur du solénoïde central et du nez du boîtier TF, plus la limite PsepBt/qAR, et non le plafond de puissance ou le confinement. À tester en relâchant ces bornes (campagne 021). Il s'agit de points non convergés (`ifail` 5) : les bornes affichées sont celles du dernier itéré.
- **Pas d'infaisabilité établie** (règle 4) : deux points non convergés à moins de 0,7 % de violation.

## Les configurations `h1450` à `h1600` ne disent rien
Départ `h1400` non faisable → démarrage à froid sur les valeurs de l'entrée (R0 8,0 m, Pfus 1051,2 MW, 8,9 à 9,3 s) : mêmes valeurs identiques pour les quatre, comme en 011, 013, 015 (CIMETIÈRE). Cette suite n'aurait pas dû être lancée (la description le disait déjà : « à lire seulement jusqu'au premier échec »).

## Réponses aux questions de A-05d4
1. **Où commence la perte de faisabilité ?** Dernier point faisable : 1350 MWe (R0 13,839 m, Pfus 4280,6 MW, coût 384,56) ; à 1400 MWe, deux essais s'arrêtent à moins de 0,7 % de violation. Seuil entre 1350 et 1400 MWe, non établi au-delà de cette fourchette (aucun pas intermédiaire testé).
2. **Quelle contrainte casse ?** Non établi : au 1400, PsepBt/qAR ou τα/τE selon la branche, avec `dr_cs`, `dr_tf_nose_case` et `c_tf_turn` en butée. Le plafond de fusion (8000 MW) et R0 max (25 m) ne sont pas en cause.
3. **Le coût ?** Il remonte de +3,7 % par palier de 50 MWe au-dessus de 1250 : l'économie d'échelle est épuisée depuis 900 MWe (A-05d2).

## Conclusion (provisoire)
Dans ce modèle 0D, la puissance nette n'a pas de plafond physique à 1250 MWe (015 corrigé par 017) : elle monte à 1350 MWe avec R0 13,84 m ; le prochain obstacle se situe entre 1350 et 1400 MWe, du côté de l'ingénierie des aimants (CS, nez du boîtier TF) et de la métrique de protection du divertor. Rien de surprenant au sens de la règle 9 : pas de PR. Suite : A-05d5 (campagne 021).
