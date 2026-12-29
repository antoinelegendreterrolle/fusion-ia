# A-11q — Diffusion du courant physique par défaut dans la passerelle, et H de cohérence par piquage (provisoire)

**Question (DESK, A-11q).** A-11p a montré que le facteur 200 permanent de diffusion du courant de la passerelle
sous-estime la fusion de 11 à 21 % dès que les dents de scie sont actives. (1) En faire le défaut corrigé, contrôlé au
bit près sur `../a11p_audit_facteur200/p_m_c077_bascule50.json`. (2) Refaire avec ce défaut la sensibilité au piquage de
densité (A-11i, A-11l : H de cohérence 0,764-0,783 pour αn 0,5-1,5) et l'échelle de A-11g.

**Changement de code.** `../a11_passerelle/passerelle.py` : `lancer(cfg, diffusion_physique=True)` appelle
`diffusion_physique_si_scie(cfg)` : si `cfg['mhd']` contient `sawtooth` et que le facteur est un scalaire ≠ 1, il devient
200 jusqu'à 50 s (ou mi-parcours si t_final < 100 s), puis 1 — le calendrier de `cas_p.py --t_bascule 50`. Calculs sans
dents de scie inchangés. Les 18 scripts historiques à dents de scie (A-11b … A-12f) appellent désormais
`P.lancer(cfg, diffusion_physique=False)` pour rester reproductibles.

**Scripts.** `cas_q.py` (configuration de `../a11m_lissage_defaut/cas_m.py`, sans capture QLKNN, `P.lancer` par défaut,
fenêtre 75-100 s comme `cas_p.py` ; `--decalage` 0,283 pour les points de A-11g) ; `tableau.py` → `tableau.txt` :
**tous les chiffres ci-dessous en viennent.** 12 calculs TORAX 2.0.0 locaux de 100 s simulées (13-25 s chacun) sur des
points PROCESS existants (043, 062, 037) : diagnostic, pas une exploration.

## Contrôles
- Nouveau défaut : `m_c077` (043, αn 1,0) donne 1889,4746863884961 MW, **identique au bit près** à
  `p_m_c077_bascule50.json` (A-11p).
- Ancien comportement : `../a11m_lissage_defaut/cas_m.py --nom m_c077` (avec `diffusion_physique=False`) redonne
  1700,9109716921537 MW, la valeur de A-11m (fichier commité restauré ensuite).

## Résultats (provisoire)
1. **Écarts TORAX/PROCESS** (fusion moyenne 75-100 s, branche Pinj 75 MW) : αn 0,5 : +9,54 % (H 0,77), +0,80 % (0,80) ;
   αn 1,0 : +10,72 / +3,62 / −0,61 / −6,34 % (0,77 / 0,80 / 0,82 / 0,85) ; αn 1,5 : +13,80 % (0,77), +7,36 % (0,80).
   Dents de scie de période 6,2-7,5 s, q0 moyen 1,000-1,001 partout.
2. **H de cohérence** (zéro de ln(1+écart), linéaire en H) : **0,8029 (αn 0,5), 0,8171 (αn 1,0), 0,8366 (αn 1,5)**,
   contre 0,7637 / 0,7690 / 0,7834 avant (A-11l). Écart à αn 1,0 : −0,014 / +0,020 (avant −0,005 / +0,014) : le critère
   ±0,03 de A-11l tient encore, mais la sensibilité au piquage a presque doublé (étendue 0,034 contre 0,020).
   αn 0,5 et 1,5 sont **extrapolés** au-delà de H 0,80 (062 s'arrête à 0,80) ; testée sur αn 1,0, la même extrapolation
   donne 0,8161 contre 0,8171 interpolé (−0,001).
3. **Machine cohérente** (R0 et coût extrapolés linéairement dans 062 au-delà de H 0,80 pour αn 0,5 / 1,5) : R0 10,097 /
   9,985 / 9,818 m (+21,0 / +19,6 / +17,6 % contre `ref` 8,3477 m), coût 739,0 / 723,2 / 699,0 mUSD/kWh 1990 (+38,0 /
   +35,0 / +30,5 % contre 535,52). Avant A-11q : 780,2 / 770,3 / 752,1 (A-11l).
4. **Échelle de A-11g** (campagne 037, f_imp = fraction PROCESS − 0,283) : `h_c065` +49,95 % (A-11g : +36,68 %),
   `h_c070` +32,47 % (+19,79 %), `h_c075` −0,32 % (−8,28 %). L'écart s'annule à H ≈ 0,749 au lieu de ≈ 0,735
   (interpolation à travers le changement de branche Pinj 75 → 199,2 MW signalé dans A-11g : indicatif).

## Lecture
- La correction de A-11p (+0,05 sur le H de cohérence) se retrouve à tous les piquages : 0,80-0,84 au lieu de 0,76-0,78.
- Le piquage de densité supposé déplace maintenant la machine cohérente de ±2 % en taille et de −4 à +2 % en coût
  autour de αn 1,0. Plus de densité au centre aide un peu plus TORAX qu'avant.
- Campagne `../../campagnes/087_piquage_coherence_h082_085` : optima PROCESS à H 0,82 et 0,85 pour αn 0,5-1,5 ; voir
  ci-dessous.

## Interpolation (2026-12-29, campagne 087, provisoire)
4 calculs `cas_q.py --campagne 087_piquage_coherence_h082_085` (`an05_c082`, `an05_c085`, `an15_c082`, `an15_c085`) ;
`tableau.py` les intègre (R0 et coût interpolés dans 062 + 087). Analyse : `../../campagnes/087_piquage_coherence_h082_085/analyse.md`.
- Écarts TORAX/PROCESS : αn 0,5 −7,05 % (H 0,82), −37,49 % (H 0,85) ; αn 1,5 +3,45 % (0,82), −2,12 % (0,85).
- **H de cohérence interpolé : 0,8020 / 0,8171 / 0,8384** (αn 0,5 / 1,0 / 1,5), contre 0,8029 / 0,8366 extrapolés :
  extrapolations exactes à 0,002 près. R0 10,105 / 9,985 / 9,834 m, coût 740,1 / 723,2 / 703,0 mUSD/kWh 1990.
- `an05_c085` tombe dans l'« état bas » de A-11k/A-11l (H98 0,658, ⟨Te⟩ 8,97 keV) : à αn 0,5 TORAX décroche entre H 0,82
  et 0,85, après le point cohérent. Suivi : A-11r.

## Limites
- Bascule à 50 s : courant hors de q = 1 encore marqué par la phase à facteur 200 (même limite que A-11n, A-11p).
- Fenêtre 75-100 s : 4 crashs environ ; la fenêtre de A-11g était 50-100 s (colonne « avant » non strictement comparable).
- Modèle de dents de scie « simple », géométrie ITER hybride remise à l'échelle, chaîne 1,5D non validée sur une
  machine publiée avec dents de scie : **provisoire** (règle 3).
