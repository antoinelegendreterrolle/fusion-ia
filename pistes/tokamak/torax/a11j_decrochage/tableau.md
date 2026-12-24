# A-11j — décrochage de TORAX + QLKNN à densité plate sur `m_c077` (provisoire)

Sortie de `tableau.py`. Moyennes sur 50-100 s simulées ; profils à 100 s. « départ » : profils T initiaux (PROCESS, ou état final
d'un autre calcul). R/L_n prescrit = −(R0/a)·Δn/Δρ/n entre les nœuds ρ 0,90 et 0,95 du profil envoyé à TORAX.

| αn | départ | Pfus (MW) | H98 | Ti0 (keV) | Ti ρ 0,80 (keV) | χ_i ρ 0,80 | χ_i ρ 0,92 | χ_e ρ 0,92 | R/L_n ρ 0,90-0,95 | q_min | ΔW/W 10 % finaux | Fichier |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.50 | PROCESS | 826.0 | 0.591 | 14.35 | 5.64 | n.e. | n.e. | n.e. | 8.05 | 0.973 | 8.6e-06 | `../a11i_piquage/m_c077_an0.50_scie_cf0.348_t100.json` |
| 0.50 | αn 1,0 final | 826.0 | 0.591 | 14.40 | 5.64 | 7.59 | 31.73 | 31.72 | 8.05 | 0.973 | 7.9e-06 | `m_c077_an0.50_dep1_scie_cf0.348_t100.json` |
| 0.60 | PROCESS | 835.1 | 0.590 | 14.28 | 5.65 | 7.60 | 31.73 | 31.72 | 7.43 | 0.973 | 8.0e-06 | `m_c077_an0.60_scie_cf0.348_t100.json` |
| 0.75 | PROCESS | 848.3 | 0.589 | 14.31 | 5.65 | 7.61 | 31.73 | 31.72 | 6.66 | 0.973 | 9.1e-06 | `m_c077_an0.75_scie_cf0.348_t100.json` |
| 0.90 | PROCESS | 1621.8 | 0.669 | 18.41 | 7.22 | 1.73 | 2.54 | 3.84 | 6.07 | 0.920 | 1.0e-04 | `m_c077_an0.90_scie_cf0.348_t100.json` |
| 1.00 | PROCESS | 1700.9 | 0.680 | 18.71 | 7.45 | n.e. | n.e. | n.e. | 5.75 | 0.896 | 2.4e-04 | `../a11i_piquage/m_c077_an1.00_scie_cf0.348_t100.json` |
| 1.00 | αn 0,5 final | 1700.9 | 0.680 | 18.50 | 7.45 | 1.93 | 2.41 | 2.22 | 5.75 | 0.896 | 6.4e-06 | `m_c077_an1.00_dep05_scie_cf0.348_t100.json` |
| 1.50 | PROCESS | 1833.8 | 0.693 | 19.15 | 7.69 | n.e. | n.e. | n.e. | 4.80 | 0.915 | 2.1e-04 | `../a11i_piquage/m_c077_an1.50_scie_cf0.348_t100.json` |

n.e. : non enregistré (calculs de A-11i, sans les profils de transport). Pente analytique du profil PROCESS en ρ → ρ_ped⁻ :
αn (n0 − n_ped)·(1 − (ρ/ρ_ped)²)^(αn − 1)·2ρ/ρ_ped², finie pour αn ≥ 1 (nulle si αn > 1), infinie pour αn < 1.
