# Test local de la campagne 060 (2026-12-22, 5 configurations en deux passes, `runs/` non versionné)

But : vérifier la forme de la campagne (piédestal lu, convergence). PROCESS v3.4.2 (`scripts/setup.sh process`),
`campagne.py`. Rien de conclusif avant le calcul complet.

| Config (test) | f_c_plasma_non_inductive | Faisable | Pfus (MW) | Q | ⟨Te⟩ vol. (keV) | τE (s) | Pinj (MW) | fBS |
|---|---|---|---|---|---|---|---|---|
| `ctrl_an33_q3_44` | 0,2 (base) | oui | 112,99 | 8,083 | 6,475 | 0,8833 | — | — |
| `r90_t37_q3_44` | 0,2 | oui | 86,67 | 6,437 | 6,330 | 1,0076 | — | — |
| `r94_t22_q3_44` | 0,2 | non (code_1 : `ZeroDivisionError` dans `current_drive.py`, `c_hcd_driven / p_hcd_injected`) | — | — | — | — | — | — |
| `ctrl_an33_q3_44` | 0,4 | oui | 150,04 | 6,781 | 7,432 | 0,6498 | 21,19 | 0,193 |
| `r94_t22_q3_44` | 0,4 | oui | 135,15 | 6,628 | 7,455 | 0,6908 | 19,41 | 0,229 |

- Contrôle : `ctrl_an33_q3_44` redonne `057/an33_q3_44` (Pfus 112.99235490751973 MW, `campagnes/057_sparc_piquage_publie/resultats.csv`).
- Échec de `r94_t22` à 0,2 : avec le piédestal, le bootstrap (0,229) dépasse la fraction non inductive imposée (0,2) ;
  la puissance de CD tombe à 0 et PROCESS divise par zéro (même mécanisme que le contournement documenté dans
  l'en-tête de `references/sparc_IN.DAT`). Ce n'est pas une infaisabilité physique.
- 0,4 converge mais ajoute ≈ 10 MW de CD (Pinj 21,2 contre 12,45 MW) : trop pour comparer à SPARC. La campagne
  essaie 0,25 et 0,30 et mesure l'effet sur le contrôle parabolique (`ctrl_an33_q3_44_fni25/30`).
