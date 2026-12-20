# Verrous — 053_cs_q95_depuis_tout130

_A-05a7 (Nb3Sn, base rr 1,0, depuis 051/tout_130 : les quatre limites de bobine TF a +30 %, R0 8,1621 m, B_pk 11,335 T, plafond 20 T). En 051, deux contraintes du solenoide central sont saturees partout : c72 Tresca (stress_cs_steel_max 750 MPa) et c60 marge en temperature du CS (1,5 K) ; q95 est sur sa borne 3,0. Question : en relachant le CS (Tresca x1,1-1,5 ; marge 1,35-0,75 K), puis q95 min 3,0 -> 2,5, le champ crete TF monte-t-il vers 14 T, et combien de R0 cela rend-il ? Si non, la ligne << champ TF >> est close pour le Nb3Sn sur cette base. Chaines de continuation ; q95 seul et q95 avec CS relache ; depart parallele csq2_5_dir. Controle : ctl = 051/tout_130. Reponse provisoire._

Configurations : 24 · faisables : 24 · saturée : marge normalisée < 0.001 · proche : < 0.02

| Contrainte | Saturée (nb configs) | Proche (nb configs) | Part saturée |
|---|---|---|---|
| TF coil superconductor temperature margin lower limit | 24 | 0 | 100% |
| Net electric power lower limit | 24 | 0 | 100% |
| CS superconductor temperature margin lower limit | 24 | 0 | 100% |
| TF quench dump voltage upper limit | 24 | 0 | 100% |
| TF quench hotspot current density upper limit | 24 | 0 | 100% |
| CS Tresca yield criterion upper limit | 24 | 0 | 100% |
| Alpha to energy confinement ratio (τ α/τₑ) lower limit | 24 | 0 | 100% |
| Electron density upper limit (nₑ<) | 24 | 0 | 100% |
| TF coil conduit stress upper limit | 24 | 0 | 100% |
| Burn time lower limit | 24 | 0 | 100% |
| (PₛₑₚBₜ / q₉₅AR₀) upper limit | 24 | 0 | 100% |
| Plasma injected power (Pₐᵤₓ) upper limit | 6 | 0 | 25% |

## Variables bloquées contre leur borne (hypothèses limitantes)

| Variable (borne) | Nb configs |
|---|---|
| hfact (max) | 24 |
| q95 (min) | 24 |
| dx_tf_turn_steel (min) | 3 |
