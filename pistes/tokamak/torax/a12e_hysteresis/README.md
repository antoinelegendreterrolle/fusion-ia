# A-12e — Hystérésis H → L et loi de seuil « paroi métallique » au point nominal de SPARC (provisoire)

Unité A-12e (DESK), 2026-12-26. Scripts : `seuils.py` → `seuils.txt` (rapports au seuil, sans calcul TORAX),
`cas_e.py` (copie de `../a12d_transition_lh/cas_transition.py` avec `--prefacteur`), `tableau.py` → `e_*.txt`
(3 calculs TORAX 2.0.0, plafond du DESK ; entrées et échantillons dans `e_*.json`).

## Question
A-12d : au plateau nominal (⟨n⟩_vol 3,19e20, ICRF 11 MW), la H-mode de SPARC se stabilise à P_net / P_LH ≈ 0,78
(seuil de Martin 2008 dans la convention de Hughes 2025) et ne tient que si le seuil de retour H → L est au plus
≈ 0,78 × le seuil d'entrée. Quel facteur mesuré utiliser, et que donne la loi de seuil des machines à paroi métallique ?

## 1. Facteur d'hystérésis : aucune valeur chiffrée trouvée en accès ouvert
- **Source primaire lue** : U. Plank et al., « Overview of L- to H-mode transition experiments at ASDEX Upgrade »,
  Plasma Phys. Control. Fusion 65 (2023) 014001, [doi:10.1088/1361-6587/aca35b](https://doi.org/10.1088/1361-6587/aca35b)
  (accès ouvert, PDF lu sur iopscience), p. 10, à propos de la figure 6(a) (plasmas H–D, paroi en tungstène) :
  > « PHL aligns very well with PLH , but the lack of hysteresis, which is usually observed [12], can be ascribed to
  > the fact that the density dependence is not captured in figure 6(a). Due to the design of the discharges, the L–H
  > transitions occur systematically at lower plasma densities than the respective H–L back transitions. If the
  > density increase were taken into account, a hysteresis between PLH and PHL would be visible. »

  Et p. 10 : « Also Er,min does not show any hysteresis and has the same value of about −11 kV m−1 at the L–H as well
  as at the H–L back transition. » L'hystérésis est donc « habituelle » sur ASDEX Upgrade mais **non chiffrée** ici ;
  la référence [12] est Ryter et al. 2013, Nucl. Fusion 53 113003 (payante sur iopscience ; version auteur sur
  pure.mpg.de, domaine bloqué).
- **Non lues (domaines bloqués ou serveur en erreur)**, notées dans `docs/domaines_a_autoriser.md` : JET-ILW,
  EPS 2013 P2.168 (lac913.epfl.ch) et rapport EUROfusion WPJET1CP16_14729 (scipub.euro-fusion.org, HTTP 503) ; d'après
  les extraits du moteur de recherche, « no or weak hysteresis in the power threshold … PL-H ~ PH-L for a given
  density » **[à vérifier]** ; C-Mod, rapport PSFC/JA-05-35 (dspace.mit.edu) : « H-L back-transition occurring at P/n up
  to three times lower than the L-H threshold » **[à vérifier]**. Ces deux lectures, non relues, se contredisent (×1 à ×1/3).
- **Choix de l'unité (réversible)** : faute de valeur sourcée, le calcul est fait **sans hystérésis** (facteur 1,0),
  le cas le plus défavorable ; la valeur 0,8 de TORAX reste sans source physique.

## 2. Loi de seuil « paroi métallique » : Delabie et al. 2026
Source : E. Delabie, E.R. Solano, J.W. Hughes et al., « Empirical scaling of the L–H threshold power for metal wall
tokamaks using a multi-device database », Nucl. Fusion 66 (2026) 036016,
[doi:10.1088/1741-4326/ae39f2](https://doi.org/10.1088/1741-4326/ae39f2) (accès ouvert, CC BY 4.0 ; PDF lu sur iopscience).
Base ITPA TC-26 : ASDEX Upgrade (W), JET (Be/W), C-Mod (Mo), tous isotopes.
- Éq. (5), recommandée, « TC-26(Bt) » : P_L−H / S = 0,0441 Bt^0,580 n̄e^1,08 (2/Meff)^0,975 D, D = 1 (divertor de type
  HT) ou 1,93 (VT) ; n̄e = densité **ligne** (p. 7 : « ne is the line averaged electron density »).
- Puissance : P_loss = P_Ω + P_abs − dW/dt (éq. 2) ; p. 3 : « The bulk radiation has not been subtracted from the loss
  power for the recommended scalings presented here. »
- Éq. (6), p. 8, sur P_sep (rayonnement retiré) : P_sep / S = 0,030 Bt^0,73 n̄e^1,07 (2/Meff)^0,97 D, D = 1 ou 2,17, « not
  recommended for extrapolation ».
- **Contrôle** (`seuils.txt`) : table 5 (SPARC D-T, 12,2 T, n̄e 2,0e20, S 58 m²) : ITPA 2008 21,8 MW recalculé 21,8 ;
  TC-26(Bt) 18,8 recalculé 18,6 (−1,1 %) ; éq. (6) 18,6 recalculé 18,3.

## 3. Rapports au seuil au plateau nominal (`seuils.py`, états finaux de A-12d à t = 14 s)
n̄e 3,443e20 (f_GW 0,40), S déduit de la loi de Martin de TORAX 60,98 m² ; à 11 MW : P_loss 39,28 MW, P_net 24,99 MW,
soit **14,29 MW de rayonnement de cœur (36 % de P_loss)**. À cette densité, TC-26(Bt) / ITPA 2008 = **1,039** : la loi
paroi métallique ne baisse pas le seuil au nominal (elle le baisse de 14 % à 2e20, table 5), à cause de son exposant de
densité 1,08 au lieu de 0,717.

| Convention | 11 MW (`c25_11_h07`) | 15 MW (`c25_15`) | 25 MW (`c25`) |
|---|---|---|---|
| Hughes 2025 : P_net / (0,9456 × Martin) (A-12d) | 0,782 | 0,945 | 1,292 |
| ITPA 2008 sur P_loss | 1,163 | 1,321 | 1,656 |
| **TC-26(Bt) sur P_loss, D = 1 (recommandée)** | **1,120** | 1,272 | 1,594 |
| TC-26(Bt) sur P_loss, D = 1,93 | 0,580 | 0,659 | 0,826 |
| TC-26 éq. (6) sur P_net, D = 1 | 0,728 | 0,879 | 1,202 |

## 4. Calculs TORAX (3)
| Cas | Préfacteur de la loi de Martin de TORAX | Hystérésis | Fin (t 14 s) |
|---|---|---|---|
| `e_tc26_ploss_11` | 0,661 = 1,039 × P_net/P_loss (TC-26(Bt) sur P_loss, équivalent au plateau) | 1,0 | H-mode tenue, rapport 1,119, Pfus 137,0 MW, H98 1,075, Q 11,5 ; **identique au bit près à `c25_11_h07`** (l'état ne passe jamais près du seuil) |
| `e_tc26_psep_11` | 1,0169 = éq. (6) / Martin au nominal | 1,0 | **invalide** : l'accès à 2e20 / 25 MW devient marginal (rapport 0,99-1,01, oscillations L ↔ H de 0,5 à 3 s), L-mode dès 3,5 s |
| `e_tc26_psep_20` | 1,0169 | 1,0 | **invalide**, même cause (L-mode dès 3,5 s), ICRF 20 MW au plateau sans objet |

Les deux calculs « éq. (6) » échouent par construction : un préfacteur constant calé au nominal surestime le seuil à
2e20 de 18 % (éq. 6 : 20,9 MW à n̄e 2,16e20 contre 24,6 MW émulés), car TORAX garde l'exposant 0,717. Il faut un
préfacteur qui suit la densité (unité A-12f). CIMETIÈRE.

## Conclusion (provisoire)
- Avec la loi recommandée pour les parois métalliques (TC-26(Bt), P_loss, divertor HT) **le point nominal de SPARC est
  au-dessus du seuil (1,12) sans aucune hystérésis**, vérifié dans TORAX. La question de A-12d tient à la convention de
  puissance : le rayonnement de cœur de TORAX vaut 36 % de P_loss ; le retirer (convention de Hughes 2025) ramène le
  rapport à 0,73-0,78.
- Dans la convention P_net (éq. 6, déconseillée par les auteurs pour extrapoler), il faudrait sans hystérésis environ
  **19 MW d'ICRF** au plateau (interpolation linéaire entre 0,879 à 15 MW et 1,202 à 25 MW **[estimation statique,
  non calculée]**).
- L'estimation de A-12d (« avec la loi paroi métallique, ≈ 0,93, la question disparaîtrait ») est **fausse** : au
  nominal, cette loi donne un seuil 3,9 % plus haut que Martin 2008, pas 16 % plus bas (corrigé dans `../a12d_transition_lh/README.md`).
- Le facteur d'hystérésis mesuré reste non chiffré (§ 1) : la conclusion ne s'en sert pas dans la convention P_loss.
- Pas de désaccord avec une publication (Delabie 2026 note déjà un accès « more challenging » au-delà de f_GW 0,4 avec
  TC-26 ; Hughes 2025 travaille en P_net) : pas de PR.
