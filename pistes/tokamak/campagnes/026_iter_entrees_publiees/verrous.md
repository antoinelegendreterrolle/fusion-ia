# Verrous — 026_iter_entrees_publiees

_A-03 reprise 2 (ITER, mode évaluation, provisoire). Question : avec les entrées du plasma désormais lues dans une source publiée (ITER Technical Basis, IAEA 2002, scénario inductif 2, reproduit dans arXiv 2408.14404 tableau 1 et figure 3a : a 2,0 m, κ95 1,70, δ95 0,33, q95 3,0, <ne> 1,01e20, profils, Ti/Te 0,909, fHe 3,2 %, fBe 2 %, fAr 0,12 %), PROCESS v3.4.2 retrouve-t-il Pfus = 400 MW et Q = 10 avec 40 MW de chauffage, à ±15 % ? Base `references/iter_pub_IN.DAT` (v2). Un test local donne Ip 14,98 MA, Zeff 1,667 (publié 1,66), mais Pfus ≈ 600 MW et Prad 79 MW (publié 47) : hors tolérance. Séries : retour un par un aux valeurs v1 de la campagne 012 (attribution terme par terme ; ctrl_v1 = 012/q95_3_0), incertitude de lecture des profils (alphat, alphan), réduction de rayonnement du cœur (non publiée), calage d'Ip (q95), décote de confinement hfact (mesure, pas hypothèse), chauffage 50 MW (objectif de 500 MW, Loarte 2025)._

Configurations : 26 · faisables : 25 · saturée : marge normalisée < 0.001 · proche : < 0.02

| Contrainte | Saturée (nb configs) | Proche (nb configs) | Part saturée |
|---|---|---|---|
| Pₛₑₚ > Pₗₕ consistency | 0 | 2 | 0% |
| Alpha to energy confinement ratio (τ α/τₑ) lower limit | 0 | 1 | 0% |

## Configurations sans solution faisable

- alphan_0_00
