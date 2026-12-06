# Analyse — campagne 012 : ITER en 0D, mode évaluation (A-03)

> **Provisoire** (règle 3 de CLAUDE.md). Valeurs de `resultats.csv` / `resultats.jsonl` de cette campagne ; références publiées : Pfus = 500 MW, Q = 10, Ip = 15 MA (Loarte 2025, iter.org ; Hawryluk 2008 : cités dans l'en-tête de `references/iter_IN.DAT`). Critère de A-03 (celui de A-02) : écart ≤ 15 % sur Pfus et sur Q, ou écart plus grand expliqué terme par terme.

## Résultat brut : 20 faisables sur 20, durée 11-12 s (90 s pour la série q95 et `ref`)
Mode évaluation : géométrie fixée (R0 6,2 m, A 3,1, B0 5,3 T), aucune optimisation ; `ifail` = 1. Les marges de contraintes d'aimants du grand tokamak (point chaud TF −0,40, Tresca du CS −0,37 dans `ref`) sont violées parce que les aimants et épaisseurs viennent du grand tokamak, pas d'ITER : sans objet pour la comparaison du plasma. PsepBt/qAR est aussi violée dans `ref` (−0,25) ; non interprétée.

## 1. Point de référence et sensibilités (écart à Pfus = 500 MW et Q = 10)
| config | Ip (MA) | Pinj (MW) | Pfus (MW) | écart | Q | écart | τE (s) | Te (keV) |
|---|---|---|---|---|---|---|---|---|
| `ref` (q95 2,85) | 15,059 | 51,3 | 649,8 | **+30,0 %** | 12,48 | **+24,8 %** | 2,425 | 9,62 |
| q95 = 2,8 | 15,328 | 51,6 | 687,6 | +37,5 % | 13,13 | +31,3 % | 2,390 | 9,92 |
| q95 = 2,9 | 14,799 | 51,0 | 613,5 | +22,7 % | 11,85 | +18,5 % | 2,461 | 9,34 |
| **q95 = 3,0** | **14,306** | 50,5 | **545,4** | **+9,1 %** | **10,64** | **+6,4 %** | 2,537 | 8,80 |
| chauffage 33,2 + CD (Pinj 42,2) | 15,059 | 42,2 | 607,4 | +21,5 % | 14,14 | +41,4 % | 2,622 | 9,29 |
| chauffage 66,2 + CD (Pinj 72,7) | 15,059 | 72,7 | 731,7 | +46,3 % | 9,97 | −0,3 % | 2,101 | 10,26 |
| alphan 0,3 (réf. 0,1) | 15,059 | 48,1 | 804,3 | +60,9 % | 16,49 | +64,9 % | 2,268 | 9,56 |
| alphan 0,5 | 15,059 | 44,6 | 984,9 | +97,0 % | 21,79 | +117,9 % | 2,104 | 9,65 |
| alphat 1,5 (réf. 1,0) | 15,059 | 51,5 | 758,6 | +51,7 % | 14,52 | +45,2 % | 2,243 | 9,87 |
| alphat 2,0 | 15,059 | 52,1 | 817,1 | +63,4 % | 15,49 | +54,9 % | 2,167 | 9,96 |
| ⟨ne⟩ 0,9×10²⁰ (réf. 1,0) | 15,059 | 52,1 | 559,9 | +12,0 % | 10,61 | +6,1 % | 2,478 | 9,94 |
| ⟨ne⟩ 1,1×10²⁰ | 15,059 | 50,3 | 743,0 | +48,6 % | 14,55 | +45,5 % | 2,376 | 9,34 |
| hélium `f_nd_alpha_thermal_electron` 0,10 (réf. 0,06) | 15,059 | 52,8 | 489,9 | −2,0 % | 9,13 | −8,7 % | 2,791 | 9,23 |
| impureté 6 : 0,010 (réf. 0,0055) | 15,059 | 52,1 | 579,7 | +15,9 % | 10,95 | +9,5 % | 2,594 | 9,49 |
| impureté 6 : 0,020 | 15,059 | 53,7 | 440,0 | −12,0 % | 8,01 | −19,9 % | 3,043 | 9,18 |
| tungstène 5×10⁻⁵ (réf. 1,5×10⁻⁵) | 15,059 | 52,3 | 597,8 | +19,6 % | 11,24 | +12,4 % | 2,663 | 9,23 |
| hfact 0,95 | 15,059 | 53,3 | 551,1 | +10,2 % | 10,18 | +1,8 % | 2,479 | 8,84 |
| hfact 0,90 | 15,059 | 55,2 | 457,8 | −8,4 % | 8,15 | −18,5 % | 2,539 | 8,09 |
| hfact 0,85 | 15,059 | 57,1 | 372,4 | −25,5 % | 6,40 | −36,0 % | 2,597 | 7,37 |
| hfact 0,80 | 15,059 | 58,8 | 296,7 | −40,7 % | 4,94 | −50,6 % | 2,645 | 6,70 |

(Pinj = puissance injectée totale lue dans `Pinj_MW` ; elle dépasse la valeur d'entrée de `p_hcd_primary_extra_heat_mw` par la puissance de CD calculée. L'« impureté 6 » est l'indice 6 du tableau `f_nd_impurity_electrons` de l'IN.DAT ; sa nature n'a pas été identifiée dans les sources de la session : à vérifier avant toute lecture physique.)

## 2. Lecture terme par terme
- **Le point de calage au courant publié est hors tolérance** : à Ip = 15,06 MA (q95 = 2,85, choisi pour retrouver 15 MA), Pfus +30,0 % et Q +24,8 %.
- **Le terme dominant de l'écart est le couple (q95, Ip)** : de q95 = 2,85 à 3,0, Ip baisse de 5,0 % (15,059 → 14,306 MA) et Pfus de 16,1 % (649,8 → 545,4 MW) : Pfus varie à peu près comme Ip^3,4 (calcul sur ces deux points seulement). À **q95 = 3,0, la valeur de la borne publiée (Loarte 2025 : q95 ≥ 3)**, l'écart est **+9,1 % sur Pfus et +6,4 % sur Q**, dans la tolérance de 15 %, au prix d'un courant 4,6 % sous 15 MA. Ce qui fixe Ip à q95 donné est la géométrie (a, κ, δ) que la session n'a pas pu lire (`iter_IN.DAT` : [à vérifier]) : un a ou un κ95 différent déplacerait ce point.
- **Les paramètres non publiés (ou non lus) ont chacun un effet supérieur à l'écart à expliquer** : profil de densité (+60,9 % de Pfus de 0,1 à 0,3), profil de température (+51,7 % de 1,0 à 1,5), densité moyenne (+12,0 % / +48,6 % à −10 % / +10 % de ⟨ne⟩), hélium thermique, impuretés (−12,0 % à +19,6 %), confinement (hfact : +10,2 % à 0,95, −8,4 % à 0,90). Avec les valeurs de `sparc_IN.DAT` conservées par défaut, aucun de ces réglages n'est contraint par une publication lue : le **+30 % n'est pas un désaccord établi** avec la publication, c'est un écart dont l'ordre de grandeur est inférieur à l'incertitude des entrées inconnues.
- Puissance de chauffage : à 42,2 MW injectés (Hawryluk 2008 : 40 MW), Q = 14,1 (+41 %) ; à 72,7 MW (73 MW installés), Q = 9,97 (−0,3 %) mais Pfus = 732 MW (+46 %). Les deux publications ne se placent pas au même point que `ref` (Pinj 51,3 MW) ; τE : 2,4-2,6 s ici contre 3,8 s publié à 40 MW (Hawryluk 2008) : non comparable tel quel (définition de τE, puissance de chauffage, profils).
- **Pour que Pfus et Q retombent à 500 MW et 10 à Ip = 15 MA** (q95 = 2,85), il faudrait ici hfact ≈ 0,92 pour Pfus et ≈ 0,945 pour Q (interpolations linéaires entre 0,95 : Pfus 551 MW, Q 10,18 et 0,90 : 458 MW, Q 8,15 ; non simulées) ou un hélium à 0,10 (489,9 MW, Q 9,13) : ordres de grandeur d'une décote de confinement de ≈ 8 % ou d'une teneur en hélium de 10 % que rien ne contraint ici.

## Verdict sur A-03
- **Non validé** : le point de calage au courant publié est hors critère (+30 % / +25 %). Le point à q95 = 3,0 est dans le critère (+9,1 % / +6,4 %) mais son courant est 4,6 % sous 15 MA et il repose sur a, κ, δ non lus et des profils par défaut. L'écart de +30 % est expliqué terme par terme à l'ordre de grandeur près (sensibilités du tableau), mais pas résolu : aucun jeu de paramètres publiés ne le ferme.
- **Conséquence** : le grand tokamak reste **provisoire** (règle 3). SPARC est reproduit (A-02, ±10 %) ; ITER donne +9 % à +30 % selon le calage d'Ip.
- Pas de PR : aucun désaccord avec une publication n'est établi, les entrées inconnues suffisent à expliquer l'écart (règle 9, interprétation prudente ; à confirmer par Antoine si besoin).
- Suite : **A-03b** (lire a, κ95, δ95, profils et Zeff d'ITER dans une source accessible, puis refaire la campagne avec les valeurs publiées ; domaines à demander dans `docs/domaines_a_autoriser.md`) ; vérifier à ce moment-là la nature de l'« impureté 6 ».

## Limites
- Une seule configuration par terme, pas de combinaison (les effets ne s'additionnent pas : Pfus ∝ ~Ip^3,4, profils non linéaires).
- Un seul réglage de PROCESS (loi de confinement `i_confinement_time` = 34, mêmes entrées que SPARC) ; la loi IPB98(y,2) est la référence de la fiche `sparc_0D.md`, pas vérifiée à nouveau ici.
- Les chiffres de Pfus et Q sont ceux de la sortie d'évaluation, sans optimisation ; les marges de contraintes d'aimants (grand tokamak) ne disent rien d'ITER.
