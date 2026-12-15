# A-11b — grand tokamak `ref` (campagne 035) avec et sans dents de scie (TORAX 2.0.0)

PROCESS : Pfus 1624,9 MW, ⟨Te⟩ 13,79 keV, H = 1,2 (hypothèse), Prad 231,5 MW (`../a11_passerelle/grand_tokamak_ref.json`).
Fenêtre : seconde moitié du calcul (moyenne pondérée en temps, min – max). « Xe » : facteur sur n_Xe/n_e de PROCESS (6,30e-4).

| Cas | Modèle | Xe | Fin | Pfus moy (MW) | Pfus min – max | H98 moy | ⟨Te⟩ moy (keV) | q_min moy | ΔW/W 10 % finaux | Période W (s) | Prad imp. final (MW) |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `sans` | sans dents de scie (= A-11) | 1 | 100 s | 1034,0 | 800,4 – 1253,0 | 0,879 | 10,52 | 0,369 | 1.44e-01 | 15,3 | 219,1 |
| `sans_T08` | sans, T initiale ×0,8 | 1 | 100 s | 1034,5 | 800,5 – 1253,0 | 0,879 | 10,53 | 0,369 | 1.54e-01 | 15,3 | 219,7 |
| `sans_sansxe` | sans, sans Xe | 0 | 100 s | 1235,5 | 1235,5 – 1235,5 | 0,965 | 12,44 | 0,349 | 7.56e-10 | — | 13,0 |
| `scie` | dents de scie | 1 | NaN à 18,6 s | 103,3 | 7,1 – 249,3 | 0,437 | 4,19 | 0,911 | 9.66e-01 | — | 660,0 |
| `scie_xe09` | dents de scie | 0,9 | NaN à 26,2 s | 130,4 | 6,7 – 300,6 | 0,471 | 4,49 | 0,870 | 1.30e+00 | — | 673,6 |
| `scie_xe075` | dents de scie | 0,75 | 100 s | 663,2 | 492,8 – 908,4 | 0,786 | 8,62 | 0,852 | 6.28e-02 | 17,7 | 171,1 |
| `scie_xe05` | dents de scie | 0,5 | 100 s | 624,5 | 471,1 – 796,1 | 0,787 | 8,60 | 0,929 | 2.45e-01 | 7,5 | 124,6 |
| `scie_sansxe` | dents de scie | 0 | 100 s | 521,6 | 521,3 – 522,5 | 0,771 | 8,35 | 0,973 | 1.95e-05 | 0,2 | 13,8 |

Bilan de puissance du cas `scie` (Xe nominal) pendant l'effondrement (`grand_tokamak_scie_t100.json`, trace_fine) :

| t (s) | Pfus (MW) | Palpha (MW) | Prad imp. (MW) | Te0 (keV) | ⟨Te⟩ (keV) | q_min |
|---|---|---|---|---|---|---|
| 0,00 | 1686,6 | 337,3 | 184,2 | 29,33 | 14,56 | 0,851 |
| 0,19 | 1003,0 | 200,6 | 204,6 | 23,33 | 11,54 | 0,998 |
| 1,00 | 714,2 | 142,8 | 224,2 | 17,29 | 8,78 | 0,955 |
| 2,21 | 485,7 | 97,1 | 236,4 | 13,88 | 7,49 | 0,933 |
| 4,02 | 428,7 | 85,7 | 240,9 | 12,45 | 7,07 | 0,803 |
| 10,60 | 212,4 | 42,5 | 258,2 | 8,96 | 5,53 | 1,005 |
| 14,10 | 87,2 | 17,4 | 267,3 | 6,45 | 4,36 | 1,027 |
| 18,10 | 8,5 | 1,7 | 600,9 | 1,60 | 2,09 | 1,083 |
