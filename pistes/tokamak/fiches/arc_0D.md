# ARC en 0D avec PROCESS v3.4.2 (mode évaluation) — unité A-04

> Statut : **non reproduit dans la tolérance du DESK (±15 %) à H98 1,8 imposé** ; écart expliqué terme par terme
> (`calculs/a04_relecture/README.md`) ; à vérifier par Antoine (PR). Provisoire.
> Mise à jour 2026-12-19 : réponses proposées aux trois questions ci-dessous (source TeX de l'article relue,
> `calculs/a04e_tau_e_publie/`) ; campagne 049 analysée.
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

## Ce qu'Antoine est invité à vérifier (avec les réponses proposées)
1. **Le τE publié (0,64 s) est-il incohérent avec le reste du tableau 1 ?** Oui, et l'explication la plus
   probable est un facteur 3/2 omis (`calculs/a04e_tau_e_publie/README.md`) : avec βN 2,59, ⟨p⟩V = 92,3 MJ et
   W = 3/2 ⟨p⟩V = 138,4 MJ ; à Pα + P_LH + P_IC = 143,6 MW, **⟨p⟩V/P = 0,643 s** (le 0,64 s publié) et
   **W/P = 0,964 s**, valeur cohérente avec H89 2,8 (0,959 s) et H98 1,8 (H98 1,83 à W 137,8 MJ,
   `calculs/a04_relecture/README.md`). L'article ne donne aucune formule de τE (seulement « n T τE ∼ p_th τE »,
   éq. 28). **Proposition** : ne pas utiliser le τE publié comme cible ; comparer W, βN et H. À confirmer :
   seule une réponse des auteurs le prouverait.
   (L'estimation de 047, « H98 ≈ 1,68 » avec W = 3⟨n⟩⟨T⟩V = 123 MJ, sous-estimait W : profils piqués.)
2. **Faut-il imposer H98 1,8 ?** L'article dit que les profils (gradients d'I-mode de C-Mod remis à l'échelle)
   sont « evaluated after the fact with respect to required global scaling laws such as the H89 and H98(y,2)
   scalings » (`03PlasmaPhysicsBasis.tex`) : le H98 du tableau est un résultat, pas une entrée.
   **Proposition** : caler H98 est légitime (comme Ip), en le déclarant. 049 : Pfus 525 MW demande H98 1,95-2,10
   selon la géométrie ; Pfus et Q tiennent ensemble à ±15 % pour H98 ≈ 1,88-1,96
   (`campagnes/049_arc_calage_h98/analyse.md`). L'écart de 12 % sur H98 est décomposé dans
   `calculs/a04_relecture/README.md` (rayonnement de cœur soustrait ×1,053, chauffage plus faible ×1,055).
3. **q95** : l'article indique que les profils ont été construits pour « q95 ∼ 6 », et que l'équilibre ACCOME
   a ensuite porté q95 à 7,2 (avec Pf 500 → 525 MW, Pext 25 → 38 MW). Le 7,2 est une valeur d'équilibre, pas
   une valeur 0D. **Proposition** : caler Ip (7,8 MA) et laisser q95 libre (PROCESS : 5,6) est justifié.

## Limites
- Conducteur TF ARTIFICIEL (Nb3Sn utilisateur, aucun REBCO utilisable sans changer la formulation) : sans effet
  sur le plasma (`pub_fcu05` identique à `pub`).
- δ, He, O, rayonnement non publiés : aucune de ces entrées ne ferme seule l'écart (He 3 % : −11,5 %).
- Campagne 049 analysée (A-04b) ; le bootstrap de PROCESS, plus fort que publié, reste ouvert (A-04d).
- Autre incohérence mineure de l'article : G98 publié 0,08 correspond à H98 ≈ 1,60, pas 1,8 (G89 0,14 est cohérent).
