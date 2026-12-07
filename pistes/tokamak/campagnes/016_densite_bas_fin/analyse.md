# Analyse — campagne 016 : limite de densité vers le bas, pas fins (A-05c2, R0 libre)

> **Provisoire** (règle 3 de CLAUDE.md) : chaîne PROCESS reproduite sur SPARC (±10 %, A-02), pas sur ITER (A-03 non validée). Toutes les valeurs viennent de `resultats.csv` / `resultats.jsonl` de cette campagne (colonnes `R0_m`, `B0_T`, `Pfus_MW`, `Pinj_MW`, `Q`, `ne_m3`, `coe_mUSD_kWh_1990`, `capex_MUSD1990`, `ifail`, `actives`, `bornes_atteintes` ; marges dans `contraintes`). Critère : minimiser R0, Pnet = 400 MWe, facteur `f_nd_plasma_electron_limit_max` (limite de densité, contrainte 5, base 1,0). Question : où commence réellement l'infaisabilité quand on abaisse la limite de densité sous ×0,9, et quelle contrainte casse en premier ?

## Résultat brut : 6 faisables sur 16
- Faisables : `ref`, `dnb0_95`, `dnb0_90`, `dnb088`, `dnb086`, `dnb084`. Non faisables (10) : `dnb082` (`ifail` 5), `dnb080` à `dnb070` (6 configurations de la chaîne, `ifail` 5), `dnb080_ne` et `dnb070_ne` (`ifail` 5), `dnb060_ne` (`code_1`, 4,1 s).
- **Contrôle** : `ref` (R0 7,926 m, coût 565,11) et `dnb0_90` (R0 8,341 m, coût 615,59) redonnent 014 exactement.

## Tableau de la chaîne descendante
| config | facteur | R0 (m) | ΔR0 vs ref | B0 (T) | Ip (MA) | Pfus (MW) | Pinj (MW) | Q | nₑ (10¹⁹ m⁻³) | ⟨β⟩ (%) | coût (m$/kWh) | Δcoût | durée (s) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ref | 1,00 | 7,926 | — | 5,173 | 19,30 | 2143,0 | 200,0 | — | 8,296 | 4,70 | 565,1 | — | 37 |
| dnb0_95 | 0,95 | 8,111 | +2,3 % | — | — | 2150,7 | 200,0 | — | 7,998 | — | 587,0 | +3,9 % | 11 |
| dnb0_90 | 0,90 | 8,341 | +5,2 % | 5,442 | 21,37 | 2160,6 | 200,0 | 10,8 | 7,672 | 4,29 | 615,6 | +8,9 % | 15 |
| dnb088 | 0,88 | 8,441 | +6,5 % | 5,505 | 21,87 | 2165,0 | 200,0 | 10,8 | 7,546 | 4,20 | 628,7 | +11,3 % | 399 |
| dnb086 | 0,86 | 8,544 | +7,8 % | 5,573 | 22,41 | 2169,2 | 199,9 | 10,8 | 7,423 | 4,10 | 642,8 | +13,7 % | 74 |
| **dnb084** | 0,84 | **8,564** | **+8,1 %** | 5,140 | 20,72 | 1637,1 | **75,1** | **21,5** | 6,716 | 3,74 | **571,1** | **+1,1 %** | 117 |

(Q, B0, Ip, β de `ref` et `dnb0_95` : voir `014_densite_q95/analyse.md` et `resultats.csv`.)

- De ×1,0 à ×0,86, R0 croît d'environ 1,2 % par pas de 0,02 (+1,2 % de ×0,90 à ×0,88, +1,2 % de ×0,88 à ×0,86) et le coût de 2,1-2,2 % : la machine monte en champ (B0 5,173 → 5,573 T) et en courant (19,30 → 22,41 MA) pour garder la puissance de fusion (~2150-2170 MW) avec moins de densité.
- **À ×0,84, bascule vers l'autre branche** : Pinj 75,1 MW (au lieu de 200), Pfus 1637 MW, Q 21,5, B0 5,140 T, Ip 20,72 MA. Le R0 n'augmente que de +0,24 % sur dnb086 (8,544 → 8,564 m), mais le **coût baisse de 11,1 %** (642,8 → 571,1). C'est le régime à faible chauffage déjà rencontré en 009 (démarrages à froid), 011 et 013 (Pinj 75 MW = `p_hcd_primary_extra_heat_mw` du fichier d'entrée) ; il apparaît ici en continuation parce que la branche à 200 MW n'est plus la meilleure. Contrainte nouvelle dans `actives` : « nₑ₀ > nₑ pedestal constraint ».
- Lecture : sur la branche à faible chauffage, **abaisser de 16 % la limite de densité ne coûte que +8,1 % de R0 et +1,1 % de coût** par rapport à `ref`.

## Où casse la faisabilité ?
- **`dnb082`** (×0,82) : `ifail` 5 en 8,7 s ; **le solveur n'a pas bougé** : R0 (8,5643 m), Pfus (1637,1 MW), B0 identiques à `dnb084`. Violations : limite de densité −0,0244, contrainte du boîtier TF −0,0084, densité de courant critique TF −0,0016, durée de pulse −9e-5, marge de température du CS −1e-5. C'est la limite de densité elle-même qui est violée (2,4 %) ; les autres violations sont de moins de 1 %. **Pas une infaisabilité démontrée** (règle 4) : un pas de −0,02 sans déplacement du solveur.
- **`dnb080` à `dnb070`** (6 configurations) : départ échoué rejeté, démarrage à froid, valeurs de l'entrée (R0 8,0 m, Pfus 1051,2 MW, 8,2-8,4 s) : **non informatifs**.
- **`dnb080_ne`** (limite ×0,8, densité de départ 6,5e19, depuis `dnb0_90`) : `ifail` 5 en 8,6 s, R0 8,341 m et B0 identiques à `dnb0_90` (solveur non déplacé) ; violations : puissance nette −0,954, contrainte `nₑ₀ > nₑ pedestal` −0,241, durée de pulse −0,105, Pinj max −0,100. Départ depuis le point à 200 MW de chauffage, non depuis la branche à faible chauffage : **non concluant**.
- **`dnb070_ne`** : départ échoué, valeurs de l'entrée (R0 8,0 m) : non informatif. **`dnb060_ne`** : `code_1` en 4,1 s, sans résultat (la durée de moins de 5 s indique une erreur d'entrée ou un départ rejeté ; non diagnostiqué).
- Conclusion : **faisable jusqu'à ×0,84 ; entre ×0,84 et ×0,82, échec sans déplacement du solveur**. Le point de rupture réel reste à trouver : A-05c3 (campagne 018).

## Réponses aux questions de A-05c2
1. **Où commence l'infaisabilité ?** Pas établie. Dernier point faisable : ×0,84 (R0 8,564 m, nₑ 6,716e19 m⁻³) ; ×0,82 échoue sans déplacement, la limite de densité étant la contrainte la plus violée (−2,4 %).
2. **Un échec à ×0,8 vient-il du point de départ ?** Les essais à densité de départ abaissée (`dnb080_ne`, `dnb070_ne`, `dnb060_ne`) sont non concluants : le seul qui part d'un point faisable ne bouge pas, les deux autres n'ont pas de départ valide. Il faut partir de `dnb084` (branche à faible chauffage), pas de `dnb0_90`.
3. **Conséquence pour les verrous** : la limite de densité est un verrou « à pente raide » vers le bas sur la branche à 200 MW de chauffage (+1,2 % de R0 par −0,02), mais la branche à faible chauffage la rend beaucoup moins coûteuse (coût +1,1 % à ×0,84). **Provisoire** (A-03).

## Suite
- **A-05c3** : depuis `dnb084`, pas de 0,005 à 0,01 et densité de départ abaissée (campagne 018).
- Pas de désaccord avec une publication, pas de PR (règle 9).
