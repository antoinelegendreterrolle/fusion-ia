# Analyse — campagne 015 : plafond de fusion relevé à 4000 MW, puissance électrique de 900 à 1500 MWe (A-05d2, R0 libre)

> **Provisoire** (règle 3 de CLAUDE.md) : chaîne PROCESS reproduite sur SPARC (±10 %, A-02), pas sur ITER (A-03 non validée, voir `012_iter_eval/analyse.md`). Toutes les valeurs viennent de `resultats.csv` / `resultats.jsonl` de cette campagne (colonnes `R0_m`, `B0_T`, `Pfus_MW`, `Pinj_MW`, `Q`, `coe_mUSD_kWh_1990`, `capex_MUSD1990`, `ifail`, `actives`, `bornes_atteintes` ; `hfact`, `c_tf_turn`, β lus dans `solution` du jsonl ; marges dans `contraintes`). Critère : minimiser R0 (`i_figure_merit = 1`), R0 max 12 m, plafond `p_fusion_total_max_mw` = 4000 MW (3000 MW dans la base, choix du cas). Question : en relevant ce plafond, la chaîne montante reste-t-elle faisable au-delà de 900 MWe, quelle contrainte casse ensuite ?

## Résultat brut : 15 faisables sur 21
- Faisables : toute la chaîne de `p400` à `g1200` (14 points) et `g1000_q25`. Non faisables : `g1250` (`ifail` 5, 8,5 s) et `g1300` à `g1500` (`ifail` 5, 8,2-8,3 s).
- **Contrôle** : `p400` à `p900` redonnent 013 (R0 7,926 ; 8,159 ; 8,410 ; 8,664 ; 8,926 (013 : 8,923, +0,03 %) ; 9,427 m). Le plafond relevé ne change donc rien sous 900 MWe.
- **Confirmation de l'hypothèse de 013** : `g925` est faisable (ifail 1, Pnet 925,0 MW) avec Pfus 3057,5 MW, c'est-à-dire **au-dessus de l'ancien plafond de 3000 MW**. L'échec de 013 à 925 MWe venait du plafond du fichier d'entrée (choix du cas), pas de la physique.

## Tableau de la chaîne montante (tous faisables, Pnet = consigne)
| config | Pnet (MWe) | R0 (m) | B0 (T) | Ip (MA) | Pfus (MW) | Pinj (MW) | Q | hfact | ⟨β⟩ (%) | capex (M$ 1990) | coût (m$/kWh) |
|---|---|---|---|---|---|---|---|---|---|---|---|
| p900 | 900 | 9,427 | 5,732 | 25,44 | 2979,7 | 84,1 | 34,9 | 1,096 | 3,69 | 14400 | 330,3 |
| g925 | 925 | 9,553 | 5,780 | 25,99 | 3057,5 | 86,1 | 35,0 | 1,073 | 3,59 | 14816 | 330,8 |
| g950 | 950 | 9,683 | 5,855 | 26,69 | 3188,5 | 100,6 | 31,3 | 1,049 | 3,52 | 15376 | 334,3 |
| g1000 | 1000 | 9,948 | 5,937 | 27,80 | 3342,8 | 104,2 | 31,6 | 1,008 | 3,35 | 16234 | 335,7 |
| g1050 | 1050 | 10,215 | 6,015 | 28,92 | 3495,9 | 107,4 | 32,1 | 0,970 | 3,19 | 17129 | 337,6 |
| g1100 | 1100 | 10,529 | 6,004 | 29,76 | 3495,3 | 75,0 | 45,6 | 0,935 | 2,99 | 17752 | 334,4 |
| g1150 | 1150 | 11,106 | 5,980 | 31,26 | 3637,1 | 75,0 | 47,4 | 0,897 | 2,83 | 19460 | 342,9 |
| g1200 | 1200 | 11,743 | 5,955 | 32,92 | 3791,1 | 75,0 | 49,3 | 0,859 | 2,67 | 21383 | 348,6 |

- De 900 à 1200 MWe : R0 +24,6 % (9,427 → 11,743 m), capex +48,5 % (14400 → 21383 M$), coût de l'électricité **+5,5 %** (330,3 → 348,6). Le coût est minimal vers 900-925 MWe (330,3 et 330,8) et remonte ensuite : **l'économie d'échelle s'arrête vers 900 MWe dans ce modèle**.
- Pinj tombe à 75,0 MW exactement à partir de 1100 MWe. Cette valeur est celle de `p_hcd_primary_extra_heat_mw = 75.0` du fichier d'entrée (ligne 430 de `large_tokamak_IN.DAT`) : le chauffage ne peut descendre plus bas que ce chauffage de base. Q monte à 45-49. Régime de faible chauffage (déjà vu en 011 et 013).
- `hfact` est une variable : elle **baisse** de 1,096 (900 MWe) à 0,859 (1200 MWe) alors que la borne max est à 1,2. Une machine plus grande demande moins de confinement ; à 1200 MWe elle est sous la valeur de référence (1,1) et la limite n'est pas le confinement.

## Contraintes qui changent de régime (colonnes `actives`, `bornes_atteintes`)
- 900-925 MWe : la marge de température du supraconducteur du CS est saturée ; à partir de 950 MWe, la **densité de courant BOP du CS** la remplace (« CS coil BOP current density limit » active de g950 à g1200). 
- À 1100 MWe : apparaît « Pₛₑₚ > Pₗₕ consistency » (Pinj au chauffage de base).
- Bornes de variables : `c_tf_turn` (max) saturé de p900 à g1050, absent à g1100, puis **`c_tf_turn` (min) = 65 kA** (valeur 65000,0001 A dans `solution`) à g1150 et g1200 ; à g1200 s'ajoute `f_a_tf_turn_cable_copper` (max) (0,9366 pour une borne de 0,94 dans le fichier d'entrée). Le conducteur TF touche donc de nouvelles bornes à 1150-1200 MWe.
- Constantes de 900 à 1200 : champ TF (densité de courant critique, quench dump, quench hotspot, contrainte du boîtier), τα/τE, Tresca du CS, PₛₑₚBₜ/(q₉₅AR₀), limite de densité, durée de pulse (selon les points).

## Fin de faisabilité : non établie (règle 4)
- **`g1250`** : `ifail` 5 en 8,5 s ; **le solveur n'a pas bougé** : R0 (11,7429 m), Pfus (3791,1 MW), B0 identiques à `g1200`. Violations : « Net electric power lower limit » −0,040 (Pnet réalisé 1200,002 MW pour 1250 demandés), boîtier TF −1,1e-4, densité de courant critique TF −2e-5. Une seule violation notable (4 % de puissance), pas de diagnostic d'infaisabilité : un pas de +50 MWe est grand par rapport aux pas de 25 MWe qui ont réussi.
- **`g1300` à `g1500`** : départ échoué rejeté, démarrage à froid, valeurs de l'entrée de base (R0 8,0 m, Pfus 1051,2 MW, `ifail` 5, 8,2-8,3 s) : **non informatifs** (même piège qu'en 011 et 013, voir CIMETIÈRE).
- On peut seulement dire : **la chaîne est faisable jusqu'à 1200 MWe (3791 MW de fusion)** ; entre 1200 et 1250 MWe il y a un échec sans déplacement. Suite : A-05d3 (campagne 017).

## `g1000_q25` : q95 min à 2,5 à 1000 MWe
- Faisable (`ifail` 1) : R0 8,983 m contre 9,948 m à q95 ≥ 3 (`g1000`) : **−9,7 %** ; coût 295,6 contre 335,7 m$/kWh : **−11,9 %** ; capex 14227 contre 16234 M$ (−12,4 %). B0 5,297 T (contre 5,937), Ip 26,88 MA, Pfus 3702,9 MW, ⟨β⟩ 5,64 %, hfact 1,119, q95 = 2,50 (borne).
- Ce point est sur l'autre branche : Pinj = 200,0 MW (limite haute, « Plasma injected power upper limit » active) contre 104,2 MW à `g1000`. Le gain de R0 mêle donc l'effet de q95 et un changement de branche de chauffage (hystérésis déjà notée en 011 et 013). À 400 MWe (014), q95 ≥ 2,5 donnait −4,2 % de R0 et −8,2 % de coût : l'effet est plus fort ici (−9,7 % / −11,9 %), mais non isolé de la branche.
- Avertissement (comme en 014) : q95 < 3 sort du domaine habituel ; kink et disruptions ne sont pas modélisés.

## Réponses aux questions de A-05d2
1. **Faisable de 900 à 1500 MWe ?** Faisable jusqu'à **1200 MWe** (`g1200`). `g1250` échoue sans déplacement ; `g1300` à `g1500` non informatifs.
2. **À quelle puissance, quelle contrainte ?** Non établi. La seule violation notable à 1250 MWe est la puissance nette (−4 %) ; les bornes de conducteur TF (`c_tf_turn` min, cuivre max) sont atteintes dès 1150-1200 MWe : candidates pour A-05d3.
3. **q95 min à 2,5 à 1000 MWe** : −9,7 % de R0, −11,9 % de coût, avec changement de branche de chauffage.
4. **Lecture pour les verrous** (`docs/VERROUS.md`) : dans ce modèle, ni la physique de confinement ni un plafond de puissance ne limitent la taille jusqu'à 1200 MWe ; ce sont les limites d'ingénierie des aimants TF et du solénoïde (quench, boîtier, courant critique, densité de courant du CS) qui saturent partout, et le coût cesse de baisser vers 900 MWe. **Provisoire** (A-03).

## Suite
- **A-05d3** : pas de 10 MWe depuis g1200, bornes du conducteur TF relâchées, borne R0 max relevée (campagne 017).
- Pas de désaccord avec une publication, pas de PR (règle 9).
