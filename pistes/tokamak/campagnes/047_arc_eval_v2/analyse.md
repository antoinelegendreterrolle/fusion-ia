# Analyse — campagne 047 (A-04, reproduction d'ARC en 0D, base corrigée)

*Note de relecture S-03 (2026-12-25 01:20)* : texte historique. Le critère de reproduction est tranché par l'agent (S-03, `DESK.md`, VALIDE) : Pfus et Q ±15 % aux piquages publiés, W ±15 % ; SPARC VALIDE avec réserve. Les PR citées ici sont fusionnées ; plus rien n'est demandé à Antoine sur ce point (règle 10).

**Résultat (provisoire) : 53/54 faisables. Aux entrées publiées (q95 7,2, H98 1,8), PROCESS donne
Pfus 188,7 MW (−64 %). Avec Ip calé sur 7,8 MA (q95 5,6), Pfus 418,0 MW (−20,4 %) et Q 11,27 (−17,1 %) :
hors de la tolérance de ±15 %. L'écart restant est porté par ⟨T⟩ (12,37 keV contre 14) ; il disparaît
(Pfus −6,6 %) si H98 vaut 2,0. Le τE publié (0,64 s) n'est cohérent ni avec H98 1,8 ni avec ⟨T⟩ 14 keV sous IPB98(y,2).**

Cible : Sorbom et al. 2015, arXiv:1409.3540, tableau 1 (Pfus 525 MW, Pext 25 + 13,6 MW, d'où Q = 13,6 ;
Ip 7,8 MA ; ⟨T⟩ 14 keV ; τE 0,64 s ; H98 1,8 ; βN 2,59). Toutes les valeurs PROCESS ci-dessous viennent de
`resultats.csv` ; les écarts et les calculs analytiques sont refaits par `verif_047.py` (commité, sortie
reproduite ci-dessous).

## 1. Contrôles

- `pub` : Pfus 188,7 MW, Q 7,584, Ip 6,043 MA, ⟨Te⟩ 8,012 keV, τE 1,479 s, Pinj 24,88 MW : identique au
  test local du 2026-12-18 (DESK, reprise 2).
- `pub_fcu05` (fraction de cuivre du câble TF 0,5) : identique à `pub` sur toutes les colonnes. Le
  conducteur ARTIFICIEL n'influence pas la physique du plasma (attendu en mode évaluation).
- `pub_te20` (départ ⟨Te⟩ 20 keV) : identique à `pub` (Pfus 188,7) ; `ip_te20` identique à `q95_5_6`
  (Pfus 418,0). Une seule racine trouvée. `pub_te27` (départ 27 keV) : seul échec,
  `ZeroDivisionError` dans `fast_alpha_beta` (57,2 s, `resultats.jsonl`) : erreur numérique au départ,
  pas une autre solution (règle 4 : sans objet, le départ 20 keV converge sur la même racine).

## 2. Courant plasma : l'écart de `pub` venait de la base (κ, δ de séparatrice contre κ95, δ95)

PROCESS applique la loi q95 → Ip (ITER) à κ95 = κ/1,12 = 1,643 et δ95 = δ/1,5 = 0,267 (colonnes `kappa95`,
`triang95`). `verif_047.py` redonne Ip de `pub` (6,0435 contre 6,0433 MA) et de `q95_5_6` (7,7703 contre
7,7700 MA). `geometrie_arc.py` (046) avait appliqué la même loi à κ 1,84 et δ 0,4 (7,83 MA) : c'est pourquoi
δ = 0,4 avait été retenu, à tort. q95 7,2 et Ip 7,8 MA publiés ne sont compatibles dans PROCESS que si q95
vaut ≈ 5,6 (κ = 1,84 de séparatrice), ou si κ publié est κ95 et q95 ≈ 6,4-6,6 (`k95_184_q` : q95 6,4,
Ip 8,093 MA, V 152,1 m³ contre 141 publié, +7,9 %). La définition du q95 publié est à éclaircir.

Balayage q95 (δ 0,4, H98 1,8) : Pfus de 150,2 (q95 7,6) à 530,7 MW (q95 5,0, Ip 8,702 MA) ; Q de 6,48 à
11,59 (`q95_*`).

## 3. Au point Ip calé (`q95_5_6`) : comparaison chiffrée

| Grandeur | PROCESS `q95_5_6` | Publié | Écart |
|---|---|---|---|
| Pfus (MW) | 418,04 | 525 | −20,4 % |
| Q | 11,273 | 13,6 | −17,1 % |
| Ip (MA) | 7,770 | 7,8 | −0,4 % |
| ⟨Te⟩ (keV) | 12,37 | 14 | −11,6 % |
| Pinj (MW, imposé par le courant non inductif) | 37,08 | 38,6 | −3,9 % |
| βN | 2,668 | 2,59 | +3,0 % |
| τE (s) | 1,195 | 0,64 | +87 % |
| P_loss (MW) | 99,79 | — | |
| W (MJ) | 119,2 | — | |

**Hors tolérance** sur Pfus et Q. Ip, Pinj et βN sont reproduits ; n est imposée (1,3e20) : l'écart sur
Pfus est porté par la température.

## 4. D'où vient l'écart de température : le confinement

- H98 (à Ip calé) : 1,6 → Pfus 340,3 MW (−35,2 %), ⟨Te⟩ 10,88 ; 1,8 → 418,0 (−20,4 %) ; 2,0 → **490,4 MW
  (−6,6 %), ⟨Te⟩ 13,83 keV (−1,2 %)**, mais Q 16,81 (+23,6 %) car Pinj tombe à 29,17 MW (`ip_h98_*`).
- H89 2,8 (publié) : Pfus 400,0 MW (−23,8 %), Q 10,26 (`ip_h89_2_8`) : ne fait pas mieux que H98 1,8.
- **Le τE publié n'est pas cohérent avec le reste du tableau 1** (`verif_047.py`, § 2). IPB98(y,2) aux
  paramètres publiés (Ip 7,8 MA, B0 9,2 T, n 13e19, M 2,5, κ 1,84) : τ98 = 0,585 s à P_heat = 125 MW (valeur
  du texte, `03PlasmaPhysicsBasis.tex` de arXiv:1409.3540 : « P_heat = 500 MW/5 + 25 MW = 125 MW »), 0,532 s à
  Pα + Pext = 143,6 MW. τE 0,64 s correspond donc à H98 = 1,09 à 1,20, pas 1,8 ; H98 1,8 avec τE 0,64 s
  exigerait P_loss ≈ 258 MW (229 MW avec κ_a 1,66). En revanche W ≈ 3⟨n⟩⟨T⟩V = 123 MJ (nᵢ = nₑ, ⟨T⟩ 14 keV,
  V 141 m³) et P_heat 125 MW donnent W/P_heat = 0,98 s, soit H98 ≈ 1,68 : **H98 1,8 et ⟨T⟩ 14 keV sont à peu
  près cohérents entre eux, c'est τE 0,64 s qui ne l'est pas** (0,64 s × 125 MW = 80 MJ seulement). Le τE
  publié n'est pas une cible utilisable ; la reprise 1 l'avait pressenti (W/τE ≈ 211 MW).
- **Origine du point publié** (même fichier source) : les profils de T viennent de gradients d'I-mode de
  C-Mod remis à l'échelle (W_th ∝ P_heat^0,7), construits avec « the 0-D estimate q95 ~ 6 » et P_heat
  125 MW, puis itérés sur P_α ; « the plasma gain and H factors can be recalculated » ensuite. Le point n'est
  pas calculé avec IPB98 : H98 1,8 est un résultat a posteriori. Le texte dit aussi que, dans le balayage 0D
  de l'article, H89 ≈ 2,2 ne donne que ≈ 200 MW de fusion : la sensibilité de Pfus à H y est aussi forte
  que dans PROCESS (H98 1,6 → 2,0 : 340,3 → 490,4 MW).
- Dans PROCESS, retrouver ⟨T⟩ 14 keV avec IPB98 demande H98 ≈ 2,0, 11 % de plus que le H98 publié.
  Le terme précis qui porte ces 11 % n'est pas isolé ici (le rayonnement soustrait n'en explique qu'une
  petite part : `ip_rr_0_6` +1,1 %) ; la campagne 049 calera H98 exactement.
- Le texte confirme aussi que q95 7,2 n'est pas celui qui a servi à construire les profils (q95 ≈ 6) : la
  définition du q95 du tableau 1 (équilibre ACCOME) diffère probablement de la loi 0D de PROCESS, ce qui
  justifie le calage de Ip plutôt que de q95.

## 5. Sensibilités au point Ip calé (référence `q95_5_6` = 418,0 MW, Q 11,27)

| Variante | Pfus (MW) | Q |
|---|---|---|
| He 3 % (`ip_he_0_03`) / 8 % (`ip_he_0_08`) | 464,6 (+11,1 %) / 354,3 (−15,2 %) | 13,04 / 9,04 |
| sans O (`ip_sans_o`) | 433,2 (+3,6 %) | 11,87 |
| rr 0,6 (`ip_rr_0_6`) | 422,5 (+1,1 %) | 11,54 |
| αn 0,30 / 0,35 (base 0,38) | 392,9 / 408,6 | 10,00 / 10,78 |
| αT 0,86 / 1,1 (base 0,93) | 413,0 / 428,4 | 11,19 / 11,42 |
| réflexion synchrotron 0,4 / 0,8 | 411,6 / 426,4 | 10,90 / 11,78 |
| γ_CD 0,25 / 0,40 | 437,7 / 401,0 | 9,78 / 12,88 |
| +10 MW de chauffage | 437,9 | 9,76 |
| δ 0,3 / 0,5 / 0,6 (q95 5,6 : Ip change) | 385,2 / 457,0 / 500,2 | 10,76 / 11,85 / 12,46 |

Aucune entrée non publiée (He, O, rr, profils, synchrotron) ne ferme seule l'écart de −20,4 % ; la plus
forte (He 3 %) le ramène à −11,5 %. `ip_tri06` passe dans la tolérance (Pfus −4,7 %, Q −8,4 %) mais avec
Ip 8,415 MA (+7,9 %) : ce n'est pas le point publié.

## 6. Conclusion (provisoire)

- La reproduction d'ARC n'est **pas dans la tolérance** aux entrées publiées avec Ip calé : Pfus −20,4 %,
  Q −17,1 %.
- L'écart est expliqué au premier ordre par un seul terme : la température d'équilibre, fixée par la loi de
  confinement. Avec H98 ≈ 2,0 (+11 % sur H), ⟨T⟩ et Pfus sont retrouvés (−1,2 %, −6,6 %), mais Q dépasse
  (+23,6 %) car le courant non inductif demande alors moins d'injection.
- Le τE publié (0,64 s) n'est cohérent ni avec H98 1,8 ni avec ⟨T⟩ 14 keV et P_heat 125 MW (calcul
  analytique, `verif_047.py`) ; H98 1,8 et ⟨T⟩ 14 keV sont cohérents entre eux à ≈ 7 % près. C'est un
  désaccord avec la publication telle que lue (et un écart de −20 % hors tolérance) : **PR
  `[À VÉRIFIER PAR ANTOINE]`** (règle 9), sans conclusion physique tant qu'Antoine ne l'a pas relu.
- A-04 n'est donc pas VALIDE. Suite : campagne 049 (calage de H98 à Ip 7,8 MA pour les deux lectures de
  κ, et δ 0,6 avec Ip recalé), et question à Antoine sur la définition du τE publié (PR).

## 8. Correction (relecture A-04, 2026-12-19 03:15)
Le terme de H98 « non isolé » au § 4 est chiffré dans `../../calculs/a04_relecture/README.md` : IPB98(y,2)
de PROCESS se retrouve à 0,11 % près avec la densité moyenne ligne et κ_a ; le H98 publié 1,8 correspond à
P_loss = Pα + Pext (143 MW) sans rayonnement soustrait (H98 requis 1,82-1,83 au point publié, et non 1,68 :
W = 3⟨n⟩⟨T⟩V sous-estimait W). PROCESS soustrait 22 MW de rayonnement de cœur (×1,053 sur H98) et n'injecte
que 28,3 MW à 14 keV (×1,055) : d'où H98 ≈ 2,02.
