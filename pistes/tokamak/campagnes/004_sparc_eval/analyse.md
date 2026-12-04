# Analyse — campagne 004 : SPARC en mode évaluation (A-02)

> **Provisoire** pour toute conclusion sur le grand tokamak (règle 3 de CLAUDE.md : ITER, A-03, reste à reproduire). Analyse détaillée, limites et sources : `pistes/tokamak/fiches/sparc_0D.md`. Valeurs de référence : Creely et al., J. Plasma Phys. 86, 865860502 (2020), tableaux 1 et 2.

## Historique
- 1re exécution (2026-12-03) : 10/10 en `code_1` (3-6 s), conservée dans `historique_echec_1/` : `sparc_IN.DAT` plantait PROCESS pour 6 raisons (CIMETIÈRE du 2026-12-04).
- Relance (2026-12-04) avec `sparc_IN.DAT` corrigé et une configuration en plus (`q95_3_44`) : 11 configurations, 9 `ok`, 2 en `code_1` (`alphan_0_8`, `q95_3_8`, 6,4-6,6 s, cause non capturée : `campagne.py` ne gardait pas la console ; il le fait maintenant).

## Réponse à la question
PROCESS v3.4.2, nourri des paramètres publiés de SPARC (R0 1,85 m, a 0,57 m, B0 12,2 T, κ 1,97, δ 0,54, H98y2 = 1, ⟨ne⟩ = 3,1·10²⁰ m⁻³, chauffage 11,1 MW), retrouve (`resultats.csv`) :

| Config | Pfus (MW) | écart vs 140 | Q | écart vs 11 |
|---|---|---|---|---|
| q95_3_44 | 147,77 | +5,6 % | 11,88 | +8,0 % |
| q95_3_4 | 154,68 | +10,5 % | 12,43 | +13,0 % |
| q95_3_6 | 122,48 | −12,5 % | 9,86 | −10,4 % |

→ écart ≤ 15 % sur Pfus et Q au point de calage (q95 = 3,44, Ip ≈ 8,7 MA déduit, non lu dans le csv) : critère de A-02 satisfait.

## Autres constats (tous issus de `resultats.csv`)
1. Pfus décroît fortement avec q95 (donc avec Ip) : 236,03 MW à q95 = 3,0 ; 192,66 à 3,2 ; 154,68 à 3,4 ; 147,77 à 3,44 ; 122,48 à 3,6 ; soit Pfus ∝ q95^−3,6 entre 3,0 et 3,6.
2. Pfus/Q vaut 12,4 à 12,7 MW pour toutes les configurations (12,44 à q95 = 3,44) : puissance injectée + ohmique ; publié : 11,1 + 1,7 = 12,8 MW.
3. Profils : αn = 0,33 → Pfus 131,62 MW, Q 9,78 ; αT = 1,2 → 130,89 MW, Q 10,32 ; αT = 1,8 → 175,21 MW, Q 14,25 (référence à q95 = 3,4 : 154,68 MW, Q 12,43).
4. H = 0,7 → Pfus 42,63 MW, Q 2,37.
5. Les colonnes Pnet, `faisable` et `q_div` n'ont pas de sens ici : mode évaluation, divertor désactivé (Pnet −57 MW à q95 = 3,44).

## Suite
Campagne 006 (2 configurations) pour versionner Ip, Te, τE, Pohm et Pinj (A-02b).
