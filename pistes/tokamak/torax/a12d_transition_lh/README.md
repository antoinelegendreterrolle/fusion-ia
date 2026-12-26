# A-12d — Transition L–H dynamique de SPARC dans TORAX 2.0.0 (provisoire)

Unité A-12d (DESK), 2026-12-26. Script `cas_transition.py` (en-tête détaillé), sorties `<nom>.txt` (tableau toutes les
0,5 s) et `<nom>.json` (entrées, mêmes échantillons). 5 calculs (plafond du DESK), ≈ 25 s chacun.

## Question
A-12b : à ⟨n⟩_vol 2,0e20, 25 MW d'ICRF mettent la L-mode au-dessus du seuil de Martin (DT) ; A-12c : au point nominal
(⟨n⟩_vol 3,19e20, 11 MW d'ICRF), P_net / P_LH ≈ 0,75, sous le seuil d'entrée. Une H-mode installée à 2e20 tient-elle
pendant la montée de densité jusqu'au nominal, et après le retour de l'ICRF à la puissance nominale ?

## Montage (choix de cette unité, réversibles)
- Cas L-mode de A-12b (`../a12b_acces_lmode/cas_lmode.py`, entrées de Rodriguez-Fernandez 2020, dents de scie, QLKNN
  jusqu'à ρ 0,9 puis χ 1 m²/s). Départ des profils Te, Ti finaux d'une L-mode stationnaire de 6 s (pré-calcul identique à
  `l_n2_p25_q0.9_chi1` : Pfus 3,257 MW, ⟨Te⟩ 2,780 keV).
- Piédestal de A-11c (`set_T_top_n_top`, ρ_top 0,94, T_top 4,29 keV, n_top 2,87e20 × densité relative), transition
  linéaire sur 0,5 s.
- Formation `martin_scaling` de TORAX : départ en L-mode ; hystérésis **0,8** (valeur par défaut de TORAX,
  `torax/_src/pedestal_model/config.py` l. 127-129, et valeur du DESK ; **aucune source physique relue**). Le DESK
  proposait P_LH_prefactor 0,8 « pour le DT » ; or la loi de TORAX (`torax/_src/physics/scaling_laws.py`) contient déjà
  le facteur 2/A_eff (0,8 en D-T) et prend la densité **ligne**, alors que le critère de Hughes 2025 (A-12c) prend la
  densité **volumique** : P_LH_prefactor = (⟨n⟩_vol / n̄)^0,717 = (1 / 1,0811)^0,717 = **0,9456** (rapport n̄/⟨n⟩ de
  `../a12b_acces_lmode/l_n2_p25_q0.9_chi1.json` : 2,1598 / 1,9977). La formation compare P_heat = chauffage + α + ohmique
  − rayonnement (sans dW/dt), soit le P_net de Hughes 2025 (`post_processing.py`, l. 908-916).
- Densité prescrite : ⟨n⟩_vol 2,0e20 jusqu'à 3 s, rampe linéaire jusqu'à 3,188e20 à 8 s, plateau jusqu'à 14 s.
- ICRF 25 MW, puis, selon le cas, rampe de 1 s à partir de 9 s vers 11 MW (puissance nominale) ou 15 MW.

## Résultats (colonne « P_heat/P_LH » = rapport au seuil de la formation, préfacteur compris)
| Cas | ICRF final | Hystérésis | ⟨n⟩ 2e20, H-mode (t 3 s) | Nominal, 25 MW (t 8,5 s) | Fin (t 14 s) |
|---|---|---|---|---|---|
| `c25` | 25 MW | 0,8 | 1,401 ; Pfus 67,9 MW | 1,302 ; Pfus 151,3 MW ; H98 1,009 | 1,292 ; Pfus 150,6 MW ; H-mode |
| `c25_11` | 11 MW | 0,8 | idem | idem | **retour en L-mode à t ≈ 11 s** (0,806 à 10,5 s, puis 0,713 et mode « vers L » à 11,0 s) ; Pfus 0,63 MW, ⟨Te⟩ 1,40 keV |
| `c25_11_h07` | 11 MW | 0,7 | idem | idem | 0,782 ; Pfus 137,0 MW ; H98 1,075 ; H-mode |
| `c25_15` | 15 MW | 0,8 | idem | idem | 0,945 ; Pfus 143,9 MW ; H-mode |
| `c25_brut` | 25 MW | 0,8 | départ des profils H-mode de A-11c (essai de montage) : transition dès le 1er pas | — | identique à `c25` à 0,3 % près sur Pfus |

Lecture :
- **Accès** : la L-mode à 2e20 et 25 MW franchit le seuil (transition au 1er pas ; le rapport y vaut 1,342, gonflé par un
  ohmique initial de 11,2 MW non relaxé ; avec le bilan stationnaire de A-12b, 25 + 5,54 + 0,65 − 6,13 = 25,07 MW, il
  vaudrait 25,07 / (0,9456 × 24,184) = 1,096 : franchi aussi). En H-mode à 2e20 : Pfus 67,9 MW.
- **Montée de densité à 25 MW** : la H-mode tient sans difficulté ; le rapport baisse de 1,401 à 1,292, parce que l'α
  monte avec la densité (P_α 13,6 → 30,1 MW) presque aussi vite que le seuil (24,2 → 33,8 MW).
- **Retour à la puissance nominale (11 MW)** : la H-mode s'installe vers P_net / P_LH ≈ **0,78** (0,782 à 14 s dans
  `c25_11_h07`, encore en légère baisse), soit **2,5 % sous l'hystérésis 0,8** de TORAX : perdue avec 0,8 (effondrement
  vers une L-mode radiative, P_heat 6,0 MW), tenue avec 0,7 (Pfus 137 MW). Ce 0,78 est cohérent avec le 0,746 de A-12c
  (autre transport de bord : QLKNN jusqu'à 0,94 dans A-11c). À 15 MW, marge confortable (0,945).

## Conclusion (provisoire)
La H-mode de SPARC ouverte à basse densité **tient pendant la montée de densité tant que l'ICRF reste à 25 MW** ; au
point nominal (11 MW), elle n'est tenue **que par l'hystérésis** et se situe à P_net / P_LH ≈ 0,78 : la réponse dépend
d'un facteur d'hystérésis non sourcé (0,8 par défaut dans TORAX), à 2,5 % près. C'est ce que A-12c annonçait (« sa tenue
sous le seuil d'entrée repose sur l'hystérésis ») ; ce n'est pas un désaccord avec Hughes 2025, qui ne modélise pas le
retour H → L. Pas de PR. Pour lever la dépendance : sourcer le rapport P_HL / P_LH mesuré (unité A-12e). Garder 15 MW
d'ICRF au plateau suffit dans ce modèle (0,945).

## Limites
- Transport de bord (QLKNN jusqu'à 0,9, χ 1 m²/s au-delà) et T_top fixe 4,29 keV pendant toute la montée de densité
  (le piédestal EPED dépend de la densité) ; densité prescrite (pas de source de particules).
- Seuil = Martin 2008 sans la loi paroi métallique (−16 % à 12,2 T d'après Hughes 2025, A-12c) : avec elle, le rapport au
  nominal deviendrait ≈ 0,78 / 0,84 = 0,93, au-dessus de 0,8, et la question disparaîtrait **[estimation, non calculé]**.
  **Corrigé par A-12e** (`../a12e_hysteresis/README.md`) : cette estimation est fausse. La loi paroi métallique (TC-26,
  Delabie et al. 2026) a un exposant de densité 1,08 : au nominal elle donne un seuil 3,9 % **plus haut** que Martin 2008
  (−14 % seulement à 2e20). La question tient surtout à la convention de puissance : sur P_loss (rayonnement non retiré,
  convention de la loi), le nominal est à 1,12 sans hystérésis ; sur P_net, 0,73.
- Courant non relaxé (temps de diffusion réduit, comme dans la passerelle) ; pas de cendres d'hélium.
