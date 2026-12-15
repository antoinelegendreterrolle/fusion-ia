# A-11c — SPARC : passerelle TORAX 2.0.0 + QLKNN avec les entrées de Rodriguez-Fernandez et al. 2020

Généré par `tableau.py` à partir de `sparc_rf2020_*.json` et `rf2020_courbes.json`. Publié : tableau 3 et fig. 6(c) de doi:10.1017/S0022377820001075 (TRANSP + TGLF-SAT1 + EPED). TORAX : moyenne sur la seconde moitié du calcul (8 s). Q TORAX = Pfus / (P_ICRF + Pohm).

| Variante | T_top / EPED | Q TORAX | Q publié | écart Q | Pfus TORAX (MW) | Pfus / P_ICRF | H98 TORAX | H98 publié | ⟨Te⟩ / ⟨Ti⟩ TORAX (keV) | ν_Te / ν_Ti | Prad total (MW) | f_bs | q95 | q_min | NRMSD Te / Ti / ne vs fig. 3b (%) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `base` (sans dents de scie) | 1 | 15.19 | 9.05 | +67.9 % | 176.8 | 16.07 | 1.155 | 1.047 | 10.01 / 9.16 | 2.24 / 2.36 | 15.9 | 0.201 | 4.00 | 0.56 | 21.5 / 19.3 / 0.33 |
| `centre01` (sans dents de scie, chi 0,1 au centre) | 1 | 15.43 | 9.05 | +70.6 % | 180.1 | 16.37 | 1.159 | 1.047 | 10.06 / 9.21 | 2.58 / 2.85 | 15.8 | 0.203 | 3.98 | 0.46 | 24.5 / 26.8 / 0.33 |
| `scie` (dents de scie (simple)) | 1 | 11.10 | 9.05 | +22.7 % | 131.7 | 11.97 | 1.087 | 1.047 | 8.81 / 8.29 | 1.86 / 1.79 | 14.2 | 0.182 | 4.08 | 0.82 | 18.6 / 17.4 / 0.33 |
| `ttop23` (sans dents de scie) | 0.667 | 7.70 | 5.09 | +51.3 % | 95.1 | 8.64 | 0.933 | 0.875 | 6.93 / 6.66 | 2.36 / 2.44 | 13.6 | 0.134 | 3.89 | 0.49 | 20.7 / 15.5 / 0.33 |
| `scie_ttop23` (dents de scie) | 0.667 | 4.31 | 5.09 | -15.4 % | 55.0 | 5.00 | 0.854 | 0.875 | 5.82 / 5.79 | 1.82 / 1.78 | 12.9 | 0.117 | 4.02 | 0.77 | 45.7 / 40.4 / 0.33 |
| `scie_ttop12` (dents de scie) | 0.5 | 1.87 | 3.06 | -38.8 % | 25.7 | 2.34 | 0.698 | 0.754 | 4.39 / 4.45 | 1.80 / 1.79 | 13.4 | 0.086 | 3.98 | 0.75 | 61.7 / 55.6 / 0.33 |

Valeurs publiées au point nominal (tableau 3, § 3.2-3.3) : Q 9,0 ; H98 1,0 ; ⟨Te⟩ 8,2 keV, ⟨Ti⟩ 7,8 keV ; ν_Te 2,7, ν_Ti 2,5, ν_ne 1,3 ; Prad 13,2 MW ; f_bs ≈ 0,12 ; q95 ≈ 3,4. Pfus déduite du § 3.3 (16,6 MW = 77 % de P_alpha) : ≈ 108,5 MW. Les profils de la fig. 3(b) sont pris au sommet du dernier cycle de dents de scie (juste avant l'effondrement), d'où un centre plus piqué que la moyenne temporelle.
