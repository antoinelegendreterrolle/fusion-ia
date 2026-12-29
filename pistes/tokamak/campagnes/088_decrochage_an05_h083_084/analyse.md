# Analyse — 088_decrochage_an05_h083_084 (A-11r, provisoire)

**Question** (`campagne.json`) : à αn 0,5, TORAX (passerelle A-11q, lissage de la densité depuis ρ_a 0,75) suit PROCESS
à H 0,82 (−7,05 %) mais décroche dans l'« état bas » à H 0,85 (−37,49 %, campagne 087) : où se situe le seuil en H ?
Optima PROCESS à H 0,825 / 0,83 / 0,835 / 0,84 / 0,845, passés ensuite dans TORAX.
Chiffres : `resultats.csv` (PROCESS) et, pour TORAX, `../../torax/a11r_seuil_decrochage/tableau.txt` (section « Balayage
en H », produite par `tableau.py` depuis les 5 sorties `r_an05_c08*_an0.50_ra0.7500.json` de `cas_r.py` et les 4 sorties
`q_*.json` de A-11q). Provisoire (règle 3 : chaîne 1,5D non validée sur une machine publiée avec dents de scie).

## 1. Contrôles
- 41/41 faisables (`verrous.md`).
- Les 36 configurations communes avec 087 (chaîne jusqu'à `an05_c082`) sont **identiques au bit près** sur R0 (écart
  relatif maximal 0,0 ; `an05_c082` : 9,982974029607496 m dans les deux fichiers).
- Les 6 points `an05_*` ont le même jeu de 11 contraintes actives et 4 bornes atteintes (dont `hfact (max)`), Pinj
  75,036-75,037 MW : on reste sur la branche Pinj 75 MW de 087.

## 2. PROCESS : variation lisse en H (`resultats.csv`)
| point | H | R0 (m) | Pfus (MW) | ⟨Te⟩ (keV) | ne (m⁻³) | coût (mUSD/kWh 1990) |
|---|---|---|---|---|---|---|
| `an05_c082` | 0,820 | 9,9830 | 1691,15 | 10,751 | 6,846e19 | 723,39 |
| `an05_c0825` | 0,825 | 9,9505 | 1689,67 | 10,789 | 6,856e19 | 719,03 |
| `an05_c083` | 0,830 | 9,9184 | 1688,21 | 10,827 | 6,866e19 | 714,72 |
| `an05_c0835` | 0,835 | 9,8866 | 1686,77 | 10,865 | 6,875e19 | 710,50 |
| `an05_c084` | 0,840 | 9,8553 | 1685,36 | 10,903 | 6,885e19 | 706,32 |
| `an05_c0845` | 0,845 | 9,8245 | 1683,98 | 10,941 | 6,895e19 | 702,26 |

R0 baisse de 0,031-0,032 m par pas de 0,005 en H, sans saut : rien côté PROCESS n'annonce le décrochage.

## 3. TORAX à ρ_a 0,75 : seuil en H (`tableau.txt`, « Balayage en H »)
| H | écart TORAX/PROCESS | H98 | ⟨Te⟩ (keV) | état | Ati (x ≈ 0,886) | période dents de scie (s) |
|---|---|---|---|---|---|---|
| 0,820 (A-11q) | −7,05 % | 0,702 | 10,59 | haut | 5,02 | 6,01 |
| 0,825 | −9,58 % | 0,700 | 10,48 | haut | 5,50 | 5,83 |
| 0,830 | −33,14 % | 0,652 | 9,09 | **bas** | 1,08 | 5,27 |
| 0,835 | −34,27 % | 0,654 | 9,06 | bas | 1,32 | 5,27 |
| 0,840 | −35,37 % | 0,655 | 9,03 | bas | 0,98 | 5,19 |
| 0,845 | −36,43 % | 0,657 | 9,00 | bas | 0,96 | 5,19 |
| 0,850 (A-11q) | −37,49 % | 0,658 | 8,97 | bas | 0,89 | 5,16 |

- **Seuil en H entre 0,825 (−9,58 %) et 0,830 (−33,14 %)** : un saut de 23,6 points d'écart pour 0,005 en H ; de part et
  d'autre, l'écart ne varie que de 1,1-2,5 points par pas. Aucun cas intermédiaire.
- Ane au dernier point cœur de QLKNN vaut **9,36 dans les 5 cas** (forme de densité prescrite, qui ne dépend que de αn et
  de ρ_a) : le seuil en Ane, 9,36-9,44 à H 0,82 et 9,19-9,24 à H 0,85 (A-11r, README § 2), passe par 9,36 entre H 0,825 et
  0,83. C'est cohérent avec la lecture du README : le seuil baisse quand la machine est dimensionnée à H plus élevé.
- Tous stationnaires sur 75-100 s (amplitude de W 0,86-2,36 %, `tableau.txt`). État bas : même signature qu'en A-11r
  (Ati 0,96-1,32 contre 5,02-5,50 à l'état haut).
- **Marge** : le point cohérent de αn 0,5 (H 0,8020, A-11q) est à **0,023-0,028 en H** du décrochage ; en taille,
  R0 10,105 m (cohérence) contre 9,950-9,918 m au seuil (`resultats.csv`, `an05_c0825` / `an05_c083`).

## 4. Conclusion (provisoire)
Le décrochage à αn 0,5, ρ_a 0,75 est un seuil net, situé à H 0,825-0,830, soit 0,023-0,028 au-dessus du H de cohérence.
Il ne change donc pas le H de cohérence de αn 0,5 calculé avec ρ_a 0,75 (0,8020 : l'interpolation 0,80-0,82 se fait
dans l'état haut), mais l'état haut y est déjà dégradé par la proximité du seuil (−7,05 % contre −1,33 % à ρ_a 0,70,
A-11r). Comme établi en A-11r, le seuil est commandé par le gradient de densité que la passerelle prescrit (artefact de
passerelle). Le réglage de ρ_a et le test d'hystérésis sont l'objet de A-11s.
