# A-11l — H de cohérence par αn sur les optima réoptimisés de 062 (provisoire)

Sortie de `tableau.py`. Pfus TORAX : moyenne sur la 2e moitié des 100 s. PROCESS(αn) : optimum de 062 au même αn (chaîne c077, H 0,77). H de cohérence = 0,7690 − Δ/(−2,330), Δ = ln(écart) − ln(écart à αn 1,0) (pente de A-11h).

| cas | point TORAX | R0 PROCESS (m) | ⟨ne⟩ PROCESS (1e19) | f_imp | Pfus TORAX (MW) | Pfus PROCESS(αn) (MW) | écart | H98 TORAX | ⟨Te⟩ TORAX (keV) | ΔW/W 10 % finaux | H de cohérence | décalage |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| αn 1,0 brut (A-11h) | m_c077 | 10.3154 | 6.6321 | 0.348 | 1700.9 | 1706.5 | -0.33% | 0.680 | 10.92 | 2.4e-04 | 0.7690 | +0.0000 |
| αn 1,5 brut, géométrie m_c077 (A-11i) | m_c077 | 10.3154 | 6.6321 | 0.348 | 1833.8 | 1705.3 | +7.53% | 0.693 | 11.44 | 2.1e-04 | 0.8016 | +0.0326 |
| αn 1,5 brut, optimum an15_c077 | an15_c077 | 10.2920 | 6.5597 | 0.348 | 1757.5 | 1705.3 | +3.06% | 0.698 | 11.49 | 1.9e-04 | 0.7834 | +0.0144 |
| αn 0,5 lissé ρa 0,75, géométrie m_c077 (A-11k) | m_c077 | 10.3154 | 6.6321 | 0.348 | 1634.6 | 1707.7 | -4.28% | 0.682 | 10.88 | 3.2e-05 | 0.7516 | -0.0174 |
| αn 0,5 lissé ρa 0,75, optimum an05_c077 | an05_c077 | 10.3368 | 6.7388 | 0.349 | 1681.2 | 1707.7 | -1.55% | 0.672 | 10.66 | 1.0e-05 | 0.7637 | -0.0053 |
| αn 0,5 lissé ρa 0,80, optimum an05_c077 | an05_c077 | 10.3368 | 6.7388 | 0.349 | 993.7 | 1707.7 | -41.81% | 0.599 | 8.41 | 2.1e-06 | 0.5380 | -0.2310 |

## Machine cohérente (optima réoptimisés)

| αn | H de cohérence | R0 (m) | coût (mUSD/kWh 1990) |
|---|---|---|---|
| 0.5 | 0.7637 | 10.386 | 780.2 |
| 1.0 | 0.7690 | 10.323 | 770.3 |
| 1.5 | 0.7834 | 10.197 | 752.1 |

Le cas ρa 0,80 est dans l'état bas (décrochage de bord de A-11j/A-11k) : il ne définit pas de H de cohérence ; il place le seuil en ρ_a entre 0,75 et 0,80 sur ce point.
