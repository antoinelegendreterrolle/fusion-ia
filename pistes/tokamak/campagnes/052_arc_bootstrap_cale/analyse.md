# Analyse — campagne 052 (A-04e, ARC : calage de Pfus 525 MW avec un bootstrap calé)

> **Provisoire** (règle 3 de CLAUDE.md ; aimant ARTIFICIEL et composition non publiée, voir A-04).
> Toutes les valeurs viennent de `resultats.csv` (et de `../049_arc_calage_h98/resultats.csv` pour la
> série `049/a`) ; écarts, interpolations linéaires en H98 et fenêtres sont recalculés par `verif_052.py`
> (sortie `verif_052.txt`). Cible : Sorbom et al. 2015, arXiv:1409.3540, tableau 1 (Pfus 525 MW,
> Pext 38,6 MW → Q 13,6, fBS 0,63, βN 2,59, ⟨T⟩ 14 keV, H98 1,8).

**Résultat : avec un bootstrap calé sur le fBS publié, Pfus 525 MW et Q 13,6 se retrouvent ensemble à
±5 %. Le désaccord de Q de 049 (+53 % à 525 MW) venait bien du bootstrap (A-04d). Pfus 525 MW demande
toujours H98 2,01-2,03 (publié 1,8) et βN 3,21 (+24 %) : l'écart de puissance de fusion par unité de β
d'A-04c reste entier.**

## 1. Contrôle
`ctl_h1_80` = `049/a_h1_80` sur les 33 colonnes communes (écart numérique maximal 0). 19/19 faisables.
Les contraintes signalées « violées » sont les mêmes familles que pour le contrôle (bobine TF ARTIFICIELLE,
PsepBt/qAR, τα/τE ; `wall load` en plus à `aj_h2_15`) : pas de nouveau problème de base.

## 2. Au point Pfus = 525 MW (interpolation linéaire en H98, `verif_052.txt` § 3)

| Série | bootstrap | H98 | Q | Pinj (MW) | fBS | βN | ⟨Te⟩ (keV) |
|---|---|---|---|---|---|---|---|
| `049/a` (alphaj 1,0) | Wilson | 2,103 | 20,85 (+53,3 %) | 25,21 (−34,7 %) | — (déduit 0,758 en 049) | 3,212 | 14,56 |
| `aj` (alphaj 2,79) | Wilson | 2,034 | 14,26 (+4,9 %) | 36,84 (−4,6 %) | 0,6473 (+2,7 %) | 3,212 | 14,56 |
| `wes` (alphaj de Wesson 3,606, calculé) | Wilson | 2,014 | 12,94 (−4,9 %) | 40,63 (+5,3 %) | 0,6109 (−3,0 %) | 3,212 | 14,56 |
| `he3aj` (alphaj 2,79, He 3 %) | Wilson | 1,890 | 12,98 (−4,6 %) | 40,51 (+4,9 %) | 0,6121 (−2,8 %) | 3,055 | 13,63 |
| `sau` | Sauter | non atteint (max 455,34 MW à H98 2,1) | — | 5,31 | 0,95 (plafond) | — | — |

- Points calculés qui encadrent : `aj_h2_00` Pfus 513,11 MW, Q 13,496 (−0,8 %), Pinj 38,02 MW, fBS 0,6360 ;
  `aj_h2_05` Pfus 530,58 MW (+1,1 %), Q 14,621 (+7,5 %) ; `wes_h2_00` Pfus 520,28 MW (−0,9 %), Q 12,664
  (−6,9 %), Pinj 41,08 MW ; `he3aj_h1_90` Pfus 529,47 MW (+0,9 %), Q 13,196 (−3,0 %).
- βN et ⟨Te⟩ au point 525 MW sont les mêmes avec les trois profils de courant (3,212 ; 14,56 keV) : à forme
  et densité fixées, Pfus fixe la pression. Le bootstrap ne change que le H98 nécessaire (2,103 → 2,014-2,034,
  parce qu'une injection plus forte chauffe davantage) et surtout Pinj, donc Q.

## 3. Fenêtre où Pfus et Q sont à ±15 % (`verif_052.txt` § 4)
- `aj` : H98 1,904-2,091 (049, alphaj 1,0 : 1,876-1,964) ; la fenêtre contient maintenant Pfus 525 MW.
- `wes` : 1,939-2,100 (borne haute = fin de la plage calculée).
- `he3aj` : 1,823-1,900 (fin de la plage calculée).
- `sau` : vide.
- Le H98 publié 1,8 n'est dans aucune fenêtre à He 5 % : `aj_h1_80` Pfus −16,5 %, Q −28,5 % ;
  `wes_h1_80` −15,2 % / −31,6 %.

## 4. Effet du bootstrap à H98 égal (1,80, § 5)
Moins de bootstrap → plus de Pinj → plus de chauffage → plus de Pfus, mais Q plus bas :
`ctl_h1_80` fBS 0,6450, Pinj 37,08 MW, Pfus 418,04 MW, Q 11,273 ; `aj_h1_80` 0,5680, 45,10 MW,
438,51 MW (+4,9 %), 9,724 ; `wes_h1_80` 0,5415, 47,86 MW, 445,03 MW (+6,5 %), 9,298.

## 5. Le modèle de Sauter n'est pas utilisable ici
Avec les profils paraboliques de la base et le q parabolique q0 1 → q95 5,6 que PROCESS lui donne, le
modèle de Sauter bute sur le plafond `f_c_plasma_bootstrap_max` 0,95 dès H98 1,8 (`sau_h1_80` à
`sau_h2_10` : fBS 0,95, Pinj 5,31 MW, Q 54 à 86). Ce n'est pas une estimation du bootstrap d'ARC mais la
butée du plafond ; la cause (forme des gradients au bord des profils paraboliques ?) n'est pas cherchée ici.
Noté au CIMETIÈRE.

## 6. Conclusion (provisoire)
- Le profil de courant de la base (alphaj 1,0 par défaut, non publié) était la cause de l'écart de Q de 049.
  Avec alphaj 2,79 (calé sur fBS publié, A-04d) **ou** l'alphaj de Wesson que PROCESS calcule lui-même
  (3,606, sans calage), Pfus 525 MW et Q 13,6 sont reproduits ensemble à ±5 % (Q +4,9 % et −4,9 %).
  L'alphaj de Wesson est un choix de modèle, pas un ajustement à la cible : c'est la variante à préférer
  pour la suite (A-04 et passerelle TORAX).
- Reste l'écart d'A-04c : PROCESS demande βN 3,21 (+24 %, dont 14-17 % d'α rapides) et H98 ≈ 2,0 (+12 %)
  pour 525 MW. Ce n'est pas un résultat surprenant (déjà chiffré par A-04b/A-04c) : pas de PR.
- Proposition : basculer la base ARC sur `i_alphaj` 1 (Wesson) exigerait de modifier
  `references/arc_IN.DAT` et de refaire 047/049 : unité dédiée A-04f (P3).
