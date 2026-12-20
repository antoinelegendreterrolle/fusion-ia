# Verrous — 054_marges_temperature_sc

_A-05a8 (Nb3Sn, base rr 1,0). En 051 et 053, les marges en temperature des supraconducteurs TF (c36) et CS (c60) sont saturees partout a 1,5 K ; la chaine c60_* de 053 etait sans effet car tmargmin = 1.5 de la base ecrase les deux marges saisies (PROCESS v3.4.2 core/init.py). Ici tmargmin = 0 et les marges sont saisies separement, 1,5 -> 0,75 K. Question : la marge du CS seule, celle du TF seule, puis les deux, commandent-elles R0 et le champ crete B_pk ? B_pk monte-t-il au-dessus de 12 T ? Departs : 053/ctl (= 051/tout_130), 053/cs_150 (Tresca CS x1,5), 053/csq2_5 (Tresca x1,5 et q95 2,5). Controles ctl, t150, q25 a 1,5 K (doivent redonner 053) ; departs paralleles mb_075_dir, qb_075_dir. Si B_pk reste sous 12 T, la ligne << champ TF >> est close pour le Nb3Sn sur cette base. Reponse provisoire._

Configurations : 25 · faisables : 25 · saturée : marge normalisée < 0.001 · proche : < 0.02

| Contrainte | Saturée (nb configs) | Proche (nb configs) | Part saturée |
|---|---|---|---|
| TF quench dump voltage upper limit | 25 | 0 | 100% |
| Burn time lower limit | 25 | 0 | 100% |
| TF quench hotspot current density upper limit | 25 | 0 | 100% |
| TF coil conduit stress upper limit | 25 | 0 | 100% |
| (PₛₑₚBₜ / q₉₅AR₀) upper limit | 25 | 0 | 100% |
| Electron density upper limit (nₑ<) | 25 | 0 | 100% |
| CS Tresca yield criterion upper limit | 25 | 0 | 100% |
| Net electric power lower limit | 25 | 0 | 100% |
| TF coil superconductor temperature margin lower limit | 25 | 0 | 100% |
| Alpha to energy confinement ratio (τ α/τₑ) lower limit | 25 | 0 | 100% |
| CS superconductor temperature margin lower limit | 15 | 0 | 60% |
| CS coil BOP current density limit | 10 | 2 | 40% |
| Plasma injected power (Pₐᵤₓ) upper limit | 6 | 0 | 24% |

## Variables bloquées contre leur borne (hypothèses limitantes)

| Variable (borne) | Nb configs |
|---|---|
| hfact (max) | 25 |
| q95 (min) | 25 |
