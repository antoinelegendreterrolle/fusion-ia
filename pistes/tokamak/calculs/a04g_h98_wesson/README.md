# A-04g (2026-12-21) — décomposition du H98 d'ARC sur la base Wesson

Calcul à la main, sans simulation : `decomposition.py` (sortie : `decomposition.txt`,
`python3 -I decomposition.py > decomposition.txt`). Données : `../../campagnes/055_arc_wesson_base/resultats.jsonl`
(base `references/arc_wes_IN.DAT`, `i_alphaj` 1, PROCESS v3.4.2) et, pour le contrôle,
`../../campagnes/049_arc_calage_h98/resultats.jsonl`. Formules reprises sans changement de
`../a04_relecture/terme_confinement.py` (IPB98(y,2)) et de `../a04c_arc_pfus_beta/bilan.py` (pression thermique).
Point publié : Sorbom et al. 2015, tableau 1 ([arXiv:1409.3540](https://arxiv.org/abs/1409.3540)).

> **Provisoire** (règle 3 ; mêmes réserves qu'A-04 : aimant ARTIFICIEL, composition non publiée ;
> coefficients d'IPB98(y,2) de mémoire **[à vérifier]**, contrôlés par l'accord avec PROCESS ci-dessous).

## Question
La relecture d'A-04 décomposait le H98 de PROCESS à ⟨Te⟩ 14 keV (2,024 sur la base alphaj 1,0) en
1,8 × 1,009 (définition) × 1,053 (rayonnement de cœur soustrait) × 1,055 (moins de chauffage : Pinj 28,3 MW).
Avec la base Wesson, Pinj monte à 40,6 MW au point 525 MW : que deviennent les facteurs, et le résidu
reste-t-il ≈ 1 ? Que vaut le βN thermique au point 525 MW (055 l'estimait à 2,66-2,76) ?

## Résultats (`decomposition.txt`)
1. **IPB98(y,2) à la main redonne le τ98 de PROCESS à −0,112 % sur les 21 points de 055** (même écart
   constant qu'en 049).
2. **Contrôle sur 049 à ⟨Te⟩ 14 keV** : H98 2,0238, facteurs 1,0130 × 1,0532 × 1,0550, produit 2,0261,
   résidu 0,9989. La relecture d'A-04 donnait 1,009 pour la définition parce qu'elle prenait Ip 7,8 MA
   (publié) au lieu de 7,77 MA (PROCESS) : (7,8/7,77)^0,93 = 1,0036, et 1,0130/1,0036 = 1,009.
3. **Base Wesson à ⟨Te⟩ 14 keV** (interpolation `a_h1_90`/`a_h1_95`) : H98 **1,9403** (au lieu de 2,0238),
   P_loss 116,67 MW (Pinj 43,09 MW au lieu de 28,25). Facteurs : 1,0130 (définition) × 1,0532 (rayonnement)
   × **1,0114** (chauffage, au lieu de 1,0550) ; produit 1,9424 ; **résidu 0,9989**.
4. **Base Wesson à Pfus 525 MW** (interpolation `a_h2_00`/`a_h2_05`) : H98 2,0134, ⟨Te⟩ 14,56 keV,
   W 140,29 MJ, P_loss 117,51 MW. Facteurs : 1,0536 × 1,0581 (rayonnement, 23,82 MW) × 1,0045 (chauffage) ;
   produit 2,0157 ; **résidu 0,9989**. Le premier facteur se sépare en 1,0130 (définition) × 1,0400
   (W 140,29 / 134,89 MJ : il faut ⟨Te⟩ 14,56 keV et non 14 pour 525 MW à V 138,06 m³ et He 5 %, effet
   volume et composition déjà chiffré par A-04c).
5. **βN thermique** (méthode A-04c ; le modèle redonne W de PROCESS à 0,00 % sur les 7 points `a_*`) :
   part non thermique 14,8 à 17,3 % ; **à Pfus 525 MW : βN thermique 2,691 (+3,9 % sur 2,59)**, contre
   βN PROCESS 3,212 (+24,0 %). Dans la fourchette estimée par 055 (2,66-2,76).

## Conclusion (provisoire)
- **Oui, le résidu reste ≈ 1 (0,9989)** dans les deux conventions, et il est entièrement porté par l'écart
  constant de −0,11 % entre IPB98(y,2) à la main et PROCESS.
- Avec la base Wesson, le terme « moins de chauffage » disparaît presque (×1,055 → ×1,011 à 14 keV,
  ×1,0045 à 525 MW) : il venait du bootstrap trop grand de la base alphaj 1,0. Le H98 calé d'ARC (2,01 à
  525 MW) s'explique alors par **le rayonnement de cœur que PROCESS soustrait de P_loss (×1,053-1,058)**, la
  convention de puissance (×1,013) et, à 525 MW, la température plus haute qu'il faut à volume et
  composition de la base (×1,040). Aucun terme de confinement « physique » n'est nécessaire.
- βN : l'écart de +24 % du βN de PROCESS se réduit à +3,9 % en βN thermique ; il est dû aux α rapides.
- Pas de résultat surprenant (prolonge la relecture d'A-04, A-04c et 055) : pas de PR.

## Réserves
- Décomposition statique (à W et P de PROCESS fixés, H ∝ P^−0,31 à W fixé) : les facteurs ne se
  transposent pas tels quels en Pfus.
- Interpolations linéaires entre deux points de H98 voisins (pas 0,05).
