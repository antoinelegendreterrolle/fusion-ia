# Analyse — campagne 031 : SPARC avec rr = 1,0 (A-05g)

> Statut : reproduction **validée dans la tolérance du DESK (≤ 15 %)** avec `f_p_plasma_core_rad_reduction` (rr) = 1,0, la valeur imposée par la définition de P_loss de la publication.
> Source publiée : Creely et al., J. Plasma Phys. 86, 865860502 (2020), [doi:10.1017/S0022377820001257](https://doi.org/10.1017/S0022377820001257), tableau 2 : Pfus 140 MW, Q 11, Ip 8,7 MA, τE 0,77 s, ⟨Te⟩ 7,3 keV. Tous les chiffres PROCESS ci-dessous viennent de `resultats.csv` (8/8 configurations calculées, mode évaluation).

## Contrôle
`q3_44_rr06` : Pfus 147,77 MW, Q 11,882, Ip 8,705 MA, τE 0,764 s : identique au point de calage de 006 (A-02b). La chaîne n'a pas bougé.

## Résultats au point de calage (q95 3,44, Ip 8,705 MA = Ip publié à 0,06 % près)
| rr | Pfus (MW) | écart vs 140 | Q | écart vs 11 | τE (s) | Ploss (MW) | Prad retiré (MW) / Prad total |
|---|---|---|---|---|---|---|---|
| 0,6 (`q3_44_rr06`) | 147,77 | +5,6 % | 11,882 | +8,0 % | 0,764 | 32,91 | 7,86 / 14,23 (55 %) |
| 0,8 (`q3_44_rr08`) | 138,92 | −0,8 % | 10,874 | −1,1 % | 0,815 | 29,94 | 9,47 / 14,10 (67 %) |
| **1,0** (`q3_44_rr10`) | **129,16** | **−7,7 %** | **9,815** | **−10,8 %** | 0,879 | 26,86 | 11,07 / 13,96 (79 %) |

- Avec rr = 1,0, Pfus et Q restent dans ±15 % : **la reproduction A-02 tient**, mais le signe de l'écart s'inverse (+5,6 % / +8,0 % → −7,7 % / −10,8 %). De rr 0,6 à 1,0 : Pfus −12,6 %, Q −17,4 % (ITER : −10,4 % sur Pfus, campagne 027).
- Ploss de PROCESS à rr 1,0 (26,86 MW) est à 2 % de W/τE reconstitué à partir de la publication (27,44 MW, `verif_bilan_sparc.py`) ; le rayonnement retiré (11,07 MW) est dans le bas de la fourchette reconstituée (13,4 MW, 12,0-14,8 pour V ±5 %).
- rr 0,8 donnerait le meilleur accord (−0,8 % / −1,1 %) mais **n'est pas retenu** : ce serait un ajustement, alors que la publication fixe rr = 1 par définition (« this term does not include radiated power »).

## Écarts restants (non résolus, provisoires)
- **τE +14,2 %** (0,879 s contre 0,77 s publié) à H = 1 et à Ploss presque égal : la loi IPB98(y,2) de PROCESS, évaluée sur les entrées de `sparc_IN.DAT`, donne un temps de confinement plus long que celui de la publication. Le contrôle `τE(rr0,6) × (Ploss0,6/Ploss1,0)^0,69` = 0,8790 s reproduit exactement `q3_44_rr10` : l'écart vient des entrées de la loi (κ, masse, densité, géométrie), pas du bilan. Pour ITER, τE était à −7 % (3,437 s contre 3,7 s, campagne 027) : pas un biais systématique de signe connu → A-05g2.
- **⟨Te⟩ 6,25 keV** contre 7,3 keV publié (−14 %), alors que W PROCESS (23,61 MJ) dépasse la reconstitution 1,5·(ne+ni)·T·V (21,13 MJ, `verif_bilan_sparc.py`) de 12 % : les définitions de Te (moyenne volumique ou pondérée en densité) et de W dans PROCESS sont à comparer (A-05g2).

## Sensibilité au calage d'Ip (rr = 1,0)
| q95 | Ip (MA) | Pfus (MW) | écart | Q | écart |
|---|---|---|---|---|---|
| 3,3 | 9,075 | 155,19 | +10,8 % | 11,834 | +7,6 % |
| 3,4 | 8,808 | 136,28 | −2,7 % | 10,369 | −5,7 % |
| 3,44 | 8,705 | 129,16 | −7,7 % | 9,815 | −10,8 % |
| 3,5 | 8,556 | 118,99 | −15,0 % | 9,021 | −18,0 % |

Pfus ∝ Ip^4,5 entre q95 3,3 et 3,5 (calcul sur `resultats.csv`) ; la tolérance de 15 % sur Q est franchie pour Ip 1,7 % sous l'Ip publié (q95 3,5). L'accord dépend donc d'Ip au pour cent près, comme à rr 0,6 (fiche `fiches/sparc_0D.md`).

## Conclusion
SPARC (Creely 2020) et ITER (IAEA 2002, campagne 027) sont reproduits dans ±15 % avec rr = 1,0, la valeur cohérente avec la définition publiée de P_loss dans les deux cas. Passer les bases (`large_tokamak_IN.DAT`, `sparc_IN.DAT`) à rr 1,0 est donc justifié (unité dédiée, à proposer : elle change les références). Rien de contraire à une publication au-delà de la tolérance : pas de PR. Le grand tokamak reste **provisoire** tant que ARC (A-04) n'est pas reproduit.
