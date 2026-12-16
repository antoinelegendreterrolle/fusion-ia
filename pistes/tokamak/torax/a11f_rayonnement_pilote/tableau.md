# A-11f — grand tokamak `ref` (campagne 035) avec rayonnement piloté (TORAX 2.0.0)

PROCESS (`../a11_passerelle/grand_tokamak_ref.json`, `035/resultats.jsonl`) : Pfus 1624,9 MW, chauffage Palpha + Pinj + Pohm = 402,7 MW, Prad 231,5 MW (fraction 0,575), dont rayonnement de cœur soustrait de Ploss 129,1 MW (fraction 0,321), H = 1,20 (hypothèse).

Rayonnement des impuretés : `P_in_scaled_flat_profile` (P_rad,imp = f × chauffage, profil plat), xénon gardé dans la composition. Bremsstrahlung (Zeff complet) et cyclotron calculés à part. Moyennes sur la seconde moitié (50-100 s).

| Cas | Dents de scie | f | Pfus moy (MW) | min – max | H98 | ⟨Te⟩ (keV) | Te0 final (keV) | q_min | ΔW/W 10 % finaux | Chauffage (MW) | Prad imp. | Pbrems | Pcyclo | Prad total (MW) | Fraction rayonnée |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `sans_cf0.297` | non | 0,297 | 1085,7 | 1077,6 – 1086,5 | 0,905 | 11,08 | 30,72 | 0,384 | 6.64e-07 | 293,1 | 87,1 | 53,4 | 15,9 | 156,4 | 0,533 |
| `scie_cf0.043` | oui | 0,043 | 480,4 | 480,0 – 481,0 | 0,754 | 8,07 | 14,94 | 0,955 | 1.63e-04 | 172,8 | 7,4 | 44,0 | 5,1 | 56,5 | 0,327 |
| `scie_cf0.200` | oui | 0,200 | 469,2 | 468,9 – 469,6 | 0,746 | 7,91 | 14,62 | 0,953 | 3.81e-05 | 170,6 | 34,1 | 43,4 | 4,9 | 82,4 | 0,483 |
| `scie_cf0.297` | oui | 0,297 | 462,6 | 462,3 – 463,0 | 0,741 | 7,82 | 14,59 | 0,953 | 3.66e-05 | 169,3 | 50,3 | 43,1 | 4,8 | 98,1 | 0,580 |
| `scie_cf0.455` | oui | 0,455 | 451,7 | 451,5 – 452,1 | 0,733 | 7,68 | 14,06 | 0,953 | 3.40e-05 | 167,2 | 76,1 | 42,6 | 4,6 | 123,2 | 0,737 |

Rappel A-11b (rayonnement de Mavrin, fraction de xénon fixe) : voir `../a11b_grand_tokamak_scie/tableau.md` (Xe ×1 et ×0,9 : effondrement ; ×0,75 et ×0,5 : oscillation ; sans Xe : 521,6 MW).
