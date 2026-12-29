# Analyse — 087_piquage_coherence_h082_085 (A-11q, provisoire)

**Question** (`campagne.json`) : optima PROCESS de la branche Pinj 75 MW à H 0,82 et 0,85 pour αn 0,5 à 1,5, pour
interpoler (au lieu d'extrapoler depuis H 0,77-0,80, campagne 062) le H de cohérence 0D/1,5D de A-11q.
Chiffres : `tables_analyse.py` → `tables_analyse.txt` (depuis `resultats.csv`) et, pour TORAX,
`../../torax/a11q_diffusion_defaut/tableau.txt` (4 calculs `cas_q.py` sur `an05_c082`, `an05_c085`, `an15_c082`,
`an15_c085`, sorties `q_*.json`). Provisoire (règle 3 : chaîne 1,5D non validée sur une machine publiée avec dents de scie).

## 1. Contrôles
- 55/55 faisables ; les chaînes `an*_c082` / `an*_c085` restent sur la branche Pinj 75 MW (Pinj max 75,04 MW).
- Les 35 configurations communes avec 043 ne sont **pas identiques au bit près** (comme pour 062) : écart relatif max
  3,31e-9 sur R0 (`m_c084`), 1,96e-8 sur le coût et 5,65e-8 sur Pfus (`h_c075`). `m_c082` : R0 9,965903355 contre
  9,965903358 m ; `m_c085` : 9,779021676 contre 9,779021686 m. Bruit de l'optimiseur, sans effet ici (écarts discutés ≥ 1e-3).

## 2. Réponse de PROCESS au piquage à H 0,82 et 0,85
- Même comportement qu'à H 0,77-0,80 (062) : Pfus tenue par la puissance nette (1691,2 → 1689,2 MW à H 0,82 de αn 0,5
  à 1,5 ; 1682,6 → 1681,1 MW à H 0,85), R0 9,9830 → 9,9461 m (H 0,82) et 9,7939 → 9,7634 m (H 0,85).
- Rapport αn 1,5 / αn 0,5 : R0 0,99631 (H 0,82), 0,99688 (H 0,85) ; coût 0,99196 / 0,99352 (contre 0,99567 / 0,99033 à
  H 0,77). Côté PROCESS, le piquage déplace la machine de moins de 0,4 % en taille et 0,8 % en coût : la sensibilité au
  piquage de la machine cohérente vient de TORAX.

## 3. H de cohérence interpolé (TORAX, `tableau.txt`)
| αn | écart TORAX/PROCESS à H 0,80 / 0,82 / 0,85 | H de cohérence (interpolé) | extrapolé (2026-12-28) | R0 (m) | coût (mUSD/kWh 1990) |
|---|---|---|---|---|---|
| 0,5 | +0,80 / −7,05 / −37,49 % | 0,8020 | 0,8029 | 10,105 | 740,1 |
| 1,0 | +3,62 / −0,61 / −6,34 % | 0,8171 | 0,8161 | 9,985 | 723,2 |
| 1,5 | +7,36 / +3,45 / −2,12 % | 0,8384 | 0,8366 | 9,834 | 703,0 |

- Les extrapolations de A-11q tiennent à 0,002 près (−0,0009 à αn 0,5, +0,0018 à αn 1,5). Étendue 0,802-0,838 autour de
  0,817 : −0,015 / +0,021, dans le critère ±0,03 de A-11l. Machine cohérente : R0 +21,1 / +19,6 / +17,8 %, coût +38,2 /
  +35,0 / +31,3 % par rapport à `ref` (H 1,2 : 8,3477 m, 535,52).
- **Fait nouveau à αn 0,5 : décrochage entre H 0,82 et 0,85.** `an05_c085` donne 1051,8 MW (−37,5 %), H98 TORAX 0,658,
  ⟨Te⟩ 8,97 keV, alors que `an05_c082` reste à H98 0,702 (⟨Te⟩ 10,59 keV) ; à αn 1,0 et 1,5 l'écart décroît
  régulièrement (−6,34 % et −2,12 % à H 0,85, H98 0,733 / 0,757). Fenêtre stationnaire (Pfus 1040-1062 MW, amplitude de W
  1,0 %). C'est l'« état bas » déjà vu à αn 0,5 (A-11i : 826,0 MW ; A-11l : 993,7 MW, H98 0,599 avec le lissage depuis
  ρ_a 0,80), atteint ici avec le lissage par défaut (ρ_a 0,75) quand la machine rétrécit. Il ne déplace pas le H de
  cohérence (zéro entre 0,80 et 0,82, avant le décrochage), mais la marge entre le point cohérent et le décrochage n'est
  que de 0,02 à 0,05 en H pour un plasma peu piqué. Pas de PR : phénomène connu (A-11k, A-11l), dépendant d'un choix de
  passerelle (ρ_a), et sans effet sur le chiffre de tête ; suivi par une nouvelle unité (A-11r).

## Conclusion (provisoire)
Le H de cohérence de la machine de 400 MWe vaut **0,802 / 0,817 / 0,838 pour αn 0,5 / 1,0 / 1,5**, maintenant
interpolé partout ; coût cohérent 740 / 723 / 703 mUSD/kWh 1990. Le piquage de densité supposé reste un effet de second
ordre (±0,02 en H, ±2 % en R0) devant la correction de A-11p (+0,05). À αn 0,5, TORAX décroche dans l'état bas dès H ≈ 0,85.
