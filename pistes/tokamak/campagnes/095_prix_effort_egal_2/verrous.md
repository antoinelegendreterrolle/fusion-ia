# Verrous — 095_prix_effort_egal_2

_A-06b2 (provisoire). Question : avec les limites deplacees a des valeurs PUBLIEES (et non de 10 %), quel est le prix des verrous restes sans ecart publie en A-06b : solenoide central (Tresca 750 MPa de la base -> 667 ITER, 600 EU-DEMO, 375 = fatigue (limite/2), 1000 CHSN01 ; Auclair et al., arXiv:2606.07201, tableaux 2-3 p. 12-13 et p. 10), divertor (PsepBt/qAR 10 -> 9 MW T/m, reference EU DEMO1, Asakura et al., LLNL-CONF-855676, p. 6), densite (1,0 -> 0,9 n_G, restriction H-mode JET-ILW/AUG 0,9-1, ibid. p. 6 ; 1,1 = EU-DEMO1 deja mesure en 089), cendres (tau_alpha/tau_E 5 -> 4, ITER FDR 2000 ch. 4 p. 20) ; et un ensemble prudent (CS 600, divertor 9, boitier TF 660). Base large_tokamak_rr10_IN.DAT, R0 libre 5-12 m, ref identique a 089/091 (controle : R0 8,347724 m, cout 535,520). Departs r_ (chaine depuis ref), d_ (direct depuis ref), f_ (a froid). A l'analyse : Delta R0 et Delta coe en %, contrainte qui prend le relais, comparaison aux prix pour 10 % de 089. q95 min et duree de palier : pas d'ecart publie (choix de conception 3,0 et 2 h), pas de config._

Configurations : 18 · faisables : 16 · saturée : marge normalisée < 0.001 · proche : < 0.02

| Contrainte | Saturée (nb configs) | Proche (nb configs) | Part saturée |
|---|---|---|---|
| TF coil case stress upper limit | 16 | 0 | 100% |
| CS Tresca yield criterion upper limit | 16 | 0 | 100% |
| (PₛₑₚBₜ / q₉₅AR₀) upper limit | 16 | 0 | 100% |
| TF coil superconductor critical current density upper limit | 16 | 0 | 100% |
| Alpha to energy confinement ratio (τ α/τₑ) lower limit | 16 | 0 | 100% |
| Electron density upper limit (nₑ<) | 16 | 0 | 100% |
| Burn time lower limit | 16 | 0 | 100% |
| Net electric power lower limit | 16 | 0 | 100% |
| TF quench hotspot current density upper limit | 16 | 0 | 100% |
| TF quench dump voltage upper limit | 16 | 0 | 100% |
| CS superconductor temperature margin lower limit | 8 | 1 | 50% |
| CS coil BOP current density limit | 8 | 0 | 50% |
| Plasma injected power (Pₐᵤₓ) upper limit | 1 | 0 | 6% |

## Variables bloquées contre leur borne (hypothèses limitantes)

| Variable (borne) | Nb configs |
|---|---|
| hfact (max) | 16 |
| dx_tf_turn_steel (min) | 16 |
| c_tf_turn (max) | 16 |
| q95 (min) | 15 |
| dr_cs (min) | 1 |

## Configurations sans solution faisable

- f_cs375
- r_cs375
