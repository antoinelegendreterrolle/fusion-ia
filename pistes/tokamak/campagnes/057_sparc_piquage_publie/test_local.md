# Test local de la campagne 057 (2026-12-22, 3 configurations, `runs/` non versionné)

But : vérifier que la campagne est bien formée et que `alphan` est bien lu (rien de conclusif avant le calcul
complet). PROCESS v3.4.2 (`scripts/setup.sh process`), `campagne.py --workers 3`, 51 s au total. 3/3 faisables.

| Config | Pfus (MW) | Q | Ip (MA) | ⟨Te⟩ vol. (keV) | τE (s) | W (MJ) | Ploss (MW) | Pinj (MW) |
|---|---|---|---|---|---|---|---|---|
| `an33_q3_44` | 112,99 | 8,083 | 8,705 | 6,475 | 0,8833 | 22,75 | 25,76 | 12,45 |
| `an43_q3_44` | 120,82 | 8,900 | 8,705 | 6,350 | 0,8824 | 23,18 | 26,27 | 12,08 |
| `an53_q3_44` | 129,16 | 9,815 | 8,705 | 6,252 | 0,8790 | 23,61 | 26,86 | 11,71 |

- Contrôle : `an53_q3_44` redonne `031/q3_44_rr10` à l'identique (Pfus 129.16322270710458 MW, τE 0.8790223456626403 s,
  `campagnes/031_sparc_rr10/resultats.csv`) : la campagne est bien formée.
- `alphan` est bien lu (Pfus, Te et W changent avec lui ; Ip ne bouge pas).
- Indice seulement, à confirmer sur le calcul complet : à q95 3,44, Pfus sortirait de ±15 % (−19,3 % sur 140 MW)
  avec le piquage ionique publié.
