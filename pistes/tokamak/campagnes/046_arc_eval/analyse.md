# Analyse — campagne 046 (A-04, reproduction d'ARC) : échec complet, base corrigée

**Résultat : 0/32 configuration calculée. Aucune conclusion physique.**

## Ce qui s'est passé (lu dans `resultats.jsonl`, colonne `erreur`)

- 31/32 configurations (`pub` et toutes les variantes sauf `pub_bc45`) : `ProcessValidationError: Variable 'bcritsc' at line 382 is not on the prescribed range (10.0, 50.0) (value = 60.0)` — PROCESS v3.4.2 refuse l'entrée avant tout calcul (7,4 à 8,6 s, `ci.log`).
- `pub_bc45` (`bcritsc` 45 T, `tcritsc` 30 K) : passe la validation, puis `RuntimeError: Failed to converge after 50 iterations, value is nan` dans `scipy.optimize.newton` (73,2 s).

## Diagnostic (local, 2026-12-18, 4 configurations distinctes, dossiers de test non versionnés)

1. `bcritsc` 45 / `tcritsc` 30 : la trace complète situe le NaN dans
   `models/tfcoil/superconducting.py`, `calculate_superconductor_temperature_margin` (recherche de la
   température de marge nulle). Une sonde sur les arguments donne j_sc = 3,89e9 A/m² à B = 19,39 T :
   la marge de courant est négative de 2 K à 29 K (−3,30e9 à −8,7e10 A/m²) — aucune racine, d'où le NaN.
   Le contournement ARTIFICIEL de la base (Nb3Sn utilisateur avec la fraction de cuivre 0,82 et le
   paquet de 0,35 m du gabarit SPARC) ne tient pas le courant d'ARC.
2. Courant critique de la loi `i_tf_sc_mat` 4 à 19,39 T, 4,75 K (fonction de PROCESS appelée directement) :
   6,2e8 (50 T / 40 K) à 6,8e8 A/m² (50 T / 300 K) — plafonné par B_c20 ≤ 50 T.
3. Itinéraire cuivre (`i_tf_sup` 0) : exige `i_tf_stress_model` 0 ou 2, puis plante
   (`ZeroDivisionError` dans la contrainte 33, `constraints.py` l. 981) : il faudrait retirer les
   contraintes supraconductrices de `icc`, ce que `params` ne permet pas. Abandonné.
4. Correction retenue (dans `references/arc_IN.DAT`, marquée ARTIFICIEL / NON PUBLIE) : `bcritsc` 50,
   `tcritsc` 90, `f_a_tf_turn_cable_copper` 0,3, `dr_tf_wp_with_insulation` 0,55, `dr_tf_inboard` 0,75,
   `dr_bore` 0,4. j_sc 3,57e8 A/m² à 17,63 T, marge +4,56e8 A/m² à 4,75 K ; PROCESS termine (`ifail` 1, 7,6 s).

## Premier point calculé (test local de la base corrigée, à confirmer par la campagne 047)

Pfus 188,73 MW (publié 525, −64 %), Q 7,58 (13,6), Ip 6,04 MA (7,8), ⟨Te⟩ 8,01 keV (14), τE 1,48 s (0,64),
βN 2,09 (2,59), Pinj 24,88 MW (38,6), Zeff 1,20, V 138,06 m³ (141), κ95 1,643, δ95 0,267.
Ces chiffres ne sont pas dans `resultats.csv` de 046 : ils seront repris de `047_arc_eval_v2/resultats.csv`
(configuration `pub`), qui doit les redonner au bit près.

## Suite

Campagne `047_arc_eval_v2` (54 configurations) : mêmes questions, base corrigée, plus le calage de Ip
par q95 (5,0-7,6), un départ chaud de ⟨Te⟩ (autre racine de l'équilibre de puissance ?) et κ lu comme κ95.
