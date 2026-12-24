# A-05g5 — Machine de 400 MWe : fusion par unité de pression, PROCESS contre TORAX

Calcul à la main, aucune simulation : `fusion_pression.py` (sortie `fusion_pression.txt`). **Provisoire** (règle 3).
Sources et hypothèses en tête du script. Indicateur, comme en A-05g4 : Φ = Pfus / (⟨p⟩² V), MW m⁻³ MPa⁻²,
⟨p⟩ = ⟨ne Te + ni Ti⟩. Φ est intensif (le volume n'y entre pas). Points : les 7 points PROCESS de la passerelle
A-11h (campagnes 042 et 043, base `large_tokamak_rr10_IN.DAT`) et les profils TORAX 2.0.0 correspondants
(`../../torax/a11h_coherence/*_scie_*_t100.json`).

## Contrôles (`fusion_pression.txt`)
- **PROCESS** : profils à piédestal reconstruits avec `passerelle.profil_process`, composition tirée de Zeff
  (Z_Xe 46,7-48,3, n_DT/ne 0,844-0,876 ; insensible à Z_W 40-60 au 1e-4) : Pfus −0,03 / −0,04 % de PROCESS sur les
  7 points, W +0,02 %.
- **TORAX** : avec l'élément de volume 2ρ dρ, Pfus −7,9 % et W −5,7 % : la géométrie CHEASE d'ITER hybride n'est pas
  cylindrique. Poids effectif ajusté sur les seules moyennes volumiques que TORAX donne (ne_vol, Te_vol, Ti_vol ;
  21 valeurs) : w ∝ ρ (1 − 0,1646 ρ² − 0,1564 ρ⁴) (×1,155 au centre, ×0,785 au bord par rapport à 2ρ dρ). Contrôles
  indépendants de l'ajustement : **Pfus TORAX +0,91 à +0,98 %** (critère du DESK ±2 % : tenu), W +0,06 à +0,10 %.
- Φ par les seuls scalaires des outils (Pfus, W, V ; aucune hypothèse de profil) : même conclusion à < 1 point près.

## Résultats (synthèse de `fusion_pression.txt`)
| Point | H | Pinj (MW) | Φ PROCESS | Φ TORAX | TORAX/PROCESS (modèle) | (scalaires) |
|---|---|---|---|---|---|---|
| `h_c070` | 0,70 | 75 | 8,3291 | 7,9397 | −4,68 % | −5,46 % |
| `m_c073` | 0,73 | 75 | 8,3225 | 7,9399 | −4,60 % | −5,40 % |
| `h_c075` | 0,75 | 199 | 7,9353 | 7,9100 | −0,32 % | −1,15 % |
| `m_c075` | 0,75 | 75 | 8,3111 | 7,9405 | −4,46 % | −5,27 % |
| `m_c077` | 0,77 | 75 | 8,2942 | 7,9389 | −4,28 % | −5,09 % |
| `m_c078` | 0,78 | 75 | 8,2838 | 7,9394 | −4,16 % | −4,98 % |
| `m_c080` | 0,80 | 75 | 8,2592 | 7,9352 | −3,92 % | −4,74 % |

1. **L'écart de SPARC (26-33 %) n'existe pas ici** : TORAX produit **4-5,5 % de fusion de moins** par unité de pression
   au carré que PROCESS sur la branche Pinj 75 MW (−0,3 à −1,2 % sur `h_c075`). Raison : PROCESS utilise déjà des
   profils à piédestal (alphan 1,0, ρ_ped 0,94) et la densité de TORAX est prescrite depuis PROCESS ; il ne reste que la
   forme de la température au cœur et Ti/Te.
2. **Décomposition** (branche basse, `m_c077`) : coordonnée/géométrie (mêmes profils, poids TORAX) −2,07 % ; forme de Te
   TORAX à ⟨Te⟩ égal +1,90 % ; niveau de Te +0,03 % ; **Ti < Te (⟨Ti⟩/⟨Te⟩ 0,978) −4,12 %**. Sur les 6 points de la
   branche basse : géométrie −1,8 à −2,2 %, forme +1,2 à +3,9 %, Ti < Te −3,9 à −4,5 %. Sur `h_c075` (Pinj 200 MW,
   Ti > Te) : Ti −0,6 %.
3. **Part du H ≈ 0,77** : Pfus TORAX/PROCESS = Φ × ⟨p⟩² × V ; à `m_c077` : 0,9491 × 1,0940 × 0,9599 = 0,9967.
   Si Φ TORAX égalait Φ PROCESS, le point de cohérence passerait de **H ≈ 0,769 à H ≈ 0,791** (+0,022) ; si seul le
   volume TORAX (−4,0 %, forme d'ITER hybride remise à l'échelle) égalait celui de PROCESS : H ≈ 0,786 ; les deux
   ensemble : au-delà de 0,80 (hors de la plage calculée). Sur l'écart de 0,23 entre H 0,77 et 1, le rendement
   fusion/pression en explique donc ≈ 0,02 et le volume ≈ 0,02 ; le reste (≈ 0,19) vient du transport (W atteint).

## Conclusion (provisoire)
- Pour la machine de 400 MWe, le 0D (piédestal) et le 1,5D (TORAX, densité prescrite) ont le même rendement fusion/pression
  à 5 % près : l'écart de 26-33 % de SPARC venait de profils paraboliques contre piédestal, pas d'un biais général du 0D.
- Le H ≈ 0,77 de cohérence est presque entièrement un écart d'énergie stockée (transport QLKNN), pas de rendement :
  corriger Φ ne le relève qu'à ≈ 0,79. Le premier facteur de Φ est Ti < Te dans TORAX (PROCESS : tratio 1).
- Pas surprenant (aucune publication contredite, écart faible) : pas de PR.

## Limites
- Poids de volume TORAX ajusté (2 paramètres) et non lu dans l'équilibre CHEASE ; contrôle Pfus +0,9 % (même signe sur
  les 7 points : probablement la dilution, Z(Te) de Mavrin dans TORAX contre Z constant ici).
- Profils TORAX à l'instant final (une dent de scie : moyennes sur 50-100 s pour Pfus et W, écart ≤ 0,1 %).
- Bosch-Hale et E_fus de mémoire **[à vérifier]** (contrôlés contre PROCESS à 0,03 %).
- Le piquage de densité prescrit n'est pas exploré (A-11i).
