# A-11i — piquage de densité prescrit à TORAX sur `m_c077` (043, H 0,77) (provisoire)

Sortie de `tableau.py`. Moyennes sur 50-100 s simulées. f_imp 0,348 (= A-11h). Seul change le piquage αn du profil de
densité prescrit (forme PROCESS à piédestal, même ⟨n_e⟩, n_ped et n_sep). PROCESS : `043_hfact_branche_basse/resultats.csv`,
m_c077, Pfus 1706.5 MW, R0 10.3154 m, ⟨ne⟩ 6.6321e+19 m⁻³, ⟨Te⟩ 10.406 keV.

Contrôle αn 1,0 contre A-11h (`../a11h_coherence/m_c077_scie_cf0.348_t100.json`) : Pfus 1700.910972 contre 1700.910972 MW (écart relatif 2.7e-14).

| αn | n0 prescrit (1e19) | n0/⟨n⟩ | Pfus TORAX (MW) | / αn 1,0 | écart à PROCESS | H98 | ⟨Te⟩ (keV) | ⟨Ti⟩ (keV) | Te0 (keV) | W (MJ) | fraction rayonnée | Pbrems (MW) | q_min | ΔW/W 10 % finaux | Fichier |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.5 | 7.332 | 1.106 | 826.0 | 0.4857 | -51.6 % | 0.591 | 8.121 | 7.961 | 15.36 | 1003 | 0.600 | 49.9 | 0.973 | 8.6e-06 | `m_c077_an0.50_scie_cf0.348_t100.json` |
| 1.0 | 7.783 | 1.174 | 1700.9 | 1.0000 | -0.3 % | 0.680 | 10.919 | 10.684 | 20.09 | 1374 | 0.551 | 61.3 | 0.896 | 2.4e-04 | `m_c077_an1.00_scie_cf0.348_t100.json` |
| 1.5 | 8.233 | 1.241 | 1833.8 | 1.0781 | +7.5 % | 0.693 | 11.438 | 10.885 | 21.02 | 1436 | 0.552 | 64.3 | 0.915 | 2.1e-04 | `m_c077_an1.50_scie_cf0.348_t100.json` |

## Décomposition et H de cohérence

Écart log TORAX/PROCESS de A-11h linéarisé sur 4 points de la branche Pinj 75 MW (H 0.75-0.80) : pente -2.330 par unité de H, écart nul à H 0.7690 (A-11h : ≈ 0,769).

| αn | Pfus TORAX / αn 1,0 | effet direct (T de αn 1,0) | réponse du transport (rapport / direct) | proxy PROCESS (⟨T⟩ fixé) | H de cohérence, TORAX seul (écart) |
|---|---|---|---|---|---|
| 0.5 | 0.4857 | 0.9516 | 0.5104 | 0.9535 | 0.459 (-0.310) |
| 1.0 | 1.0000 | 1.0000 | 1.0000 | 1.0000 | 0.769 (+0.000) |
| 1.5 | 1.0781 | 1.0400 | 1.0367 | 1.0380 | 0.801 (+0.032) |

H « TORAX seul » : PROCESS gardé à αn 1,0 ; extrapolation linéaire, non fiable loin de 0,75-0,80. Le proxy PROCESS ne réoptimise pas la machine : la campagne 062 donne la réponse de PROCESS.
