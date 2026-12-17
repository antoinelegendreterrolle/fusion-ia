# A-12 — Marge L–H de SPARC (TORAX 2.0.0 + QLKNN, cas A-11c avec dents de scie ; provisoire)

Généré par `tableau.py`. Seuils : `seuils_epfl.py` (éq. 10-11 de arXiv 2605.00624) et Martin 2008 (éq. 1 du même article).

## Reproduction des seuils EPFL

| Machine | n_min calculé / publié (m⁻³) | P_min calculé / publié (MW) |
|---|---|---|
| ITER | 5.822e+19 / 5.8e+19 (+0.37 %) | 42.95 / 43 (-0.12 %) |
| SPARC | 2.580e+20 / 2.6e+20 (-0.75 %) | 25.68 / 26 (-1.22 %) |

Sensibilité de P_min SPARC (MW) : Zeff=1.2 → 24.29, Zeff=1.5 → 25.68, Zeff=2.0 → 27.60, M=2.0 → 33.94, M=2.5 → 25.68

## Puissance à la séparatrice

| Cas | P_ICRF (MW) | Pfus (MW) | Q | H98 | P_alpha | P_rad | P_loss | P_sep | P_LH EPFL (n ρ0,95) | P_sep / P_LH EPFL | P_sep / P_min EPFL | P_LH Martin D / DT | P_loss / Martin DT | ΔW/W |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `m_scie_p11` | 11 | 131.8 | 11.11 | 1.087 | 26.37 | 14.22 | 38.23 | **24.00** | 28.05 | **0.856** | 0.935 | 42.48 / 33.99 | 1.125 | 4.5e-05 |
| `m_scie_p25` | 25 | 136.4 | 5.28 | 1.001 | 27.29 | 14.44 | 53.11 | **38.67** | 28.05 | **1.378** | 1.506 | 42.48 / 33.99 | 1.563 | 3.5e-04 |
| `m_scie_ttop12_p11` | 11 | 25.6 | 1.87 | 0.697 | 5.12 | 13.37 | 18.86 | **5.49** | 28.05 | **0.196** | 0.214 | 42.48 / 33.99 | 0.555 | 3.2e-04 |
| `m_scie_ttop12_p25` | 25 | 31.8 | 1.16 | 0.616 | 6.36 | 13.35 | 33.85 | **20.50** | 28.05 | **0.731** | 0.798 | 42.48 / 33.99 | 0.996 | 3.2e-05 |
| `m_scie_ttop23_p25` | 25 | 61.2 | 2.30 | 0.761 | 12.25 | 12.97 | 38.88 | **25.91** | 28.05 | **0.924** | 1.009 | 42.48 / 33.99 | 1.144 | 2.1e-04 |

n_e ligne 3.443e+20 m⁻³, n_e(ρ 0,95) 2.807e+20 m⁻³ (profil prescrit de la fig. 3b, identique dans tous les cas), S séparatrice 61.37 m² (/profiles/g0).
