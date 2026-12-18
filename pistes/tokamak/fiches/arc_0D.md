# ARC en 0D avec PROCESS v3.4.2 (mode évaluation) — unité A-04

> Statut : **non reproduit dans la tolérance du DESK (±15 %)** ; à vérifier par Antoine (PR). Provisoire.
> Sources : Sorbom et al., Fusion Eng. Des. 100 (2015) 378, arXiv:1409.3540 (tableau 1 et `03PlasmaPhysicsBasis.tex`
> de la source TeX) ; résultats de `campagnes/047_arc_eval_v2/resultats.csv` ; calculs analytiques de
> `campagnes/047_arc_eval_v2/verif_047.py` ; analyse complète `campagnes/047_arc_eval_v2/analyse.md`.

## Valeurs publiées (tableau 1)
Pfus 525 MW ; Pext 25 (LH) + 13,6 MW (ICRF), d'où Q = 13,6 ; R0 3,3 m ; a 1,13 m ; κ 1,84 ; B0 9,2 T ; Ip 7,8 MA ;
⟨T⟩ 14 keV ; ⟨n⟩ 1,3e20 m⁻³ ; q95 7,2 ; τE 0,64 s ; H89 2,8 ; H98 1,8 ; βN 2,59.

## Comparaison (Ip calé sur 7,8 MA par q95 = 5,6)
| Config (047) | H98 | Ip (MA) | Pfus (MW) | écart | Q | écart | ⟨Te⟩ (keV) |
|---|---|---|---|---|---|---|---|
| `q95_5_6` (point de calage) | 1,8 | 7,770 | 418,0 | **−20,4 %** | 11,27 | **−17,1 %** | 12,37 |
| `ip_h98_2_0` | 2,0 | 7,770 | 490,4 | −6,6 % | 16,81 | +23,6 % | 13,83 |
| `ip_h89_2_8` | H89 2,8 | 7,770 | 400,0 | −23,8 % | 10,26 | −24,6 % | 12,02 |
| `pub` (q95 7,2 publié) | 1,8 | 6,043 | 188,7 | −64,1 % | 7,58 | −44,2 % | 8,01 |

## Ce qu'Antoine est invité à vérifier
1. **Le τE publié (0,64 s) est-il incohérent avec le reste du tableau 1 ?** IPB98(y,2) aux paramètres publiés donne
   τ98 = 0,585 s à P_heat = 125 MW (valeur du texte) : τE 0,64 s correspond à H98 ≈ 1,09, pas 1,8. À l'inverse,
   W ≈ 3⟨n⟩⟨T⟩V ≈ 123 MJ et P_heat 125 MW donnent W/P_heat ≈ 0,98 s, soit H98 ≈ 1,68 : H98 1,8 et ⟨T⟩ 14 keV sont
   cohérents entre eux, τE 0,64 s ne l'est pas. Calcul à la main (`verif_047.py`), à confirmer (définition du τE
   publié ? autre puissance ? coquille ?).
2. **Le point publié n'est pas un calcul IPB98** : d'après le texte, les profils de T viennent de gradients d'I-mode
   de C-Mod remis à l'échelle (W_th ∝ P_heat^0,7), avec « the 0-D estimate q95 ~ 6 », et les facteurs H sont
   recalculés ensuite. PROCESS (IPB98, H98 1,8) trouve ⟨T⟩ 12,4 keV ; il faut H98 ≈ 2,0 pour 14 keV. Est-il
   légitime de juger la chaîne sur ARC avec H98 1,8 imposé, ou faut-il caler H (comme on cale Ip) ?
3. **q95** : q95 7,2 publié et Ip 7,8 MA ne sont compatibles dans la loi 0D de PROCESS (appliquée à κ95, δ95) qu'à
   q95 ≈ 5,6 ; nous calons Ip et laissons q95 libre.

## Limites
- Conducteur TF ARTIFICIEL (Nb3Sn utilisateur, aucun REBCO utilisable sans changer la formulation) : sans effet
  sur le plasma (`pub_fcu05` identique à `pub`).
- δ, He, O, rayonnement non publiés : aucune de ces entrées ne ferme seule l'écart (He 3 % : −11,5 %).
- La campagne 049 (en calcul) cale H98 à Ip 7,8 MA pour trois lectures de la géométrie.
