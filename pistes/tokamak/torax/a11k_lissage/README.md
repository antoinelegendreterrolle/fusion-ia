# A-11k — Lisser la marche de densité au haut du piédestal ; mode QLKNN du décrochage (provisoire)

**Question (DESK, A-11k).** A-11j attribue le décrochage de la fusion TORAX à αn < 1 (826-848 contre 1700,9 MW
sur `m_c077` de 043) à la marche de densité de la forme PROCESS à piédestal, de pente infinie en ρ_ped⁻. En
lissant cette marche à ⟨n⟩ égal, la fusion revient-elle au voisinage de l'effet de forme seul (×0,952 à αn 0,5,
A-11i) ? Quel mode de QLKNN (ITG, TEM, ETG) porte le transport de l'état bas ?

**Scripts.**
- `lissage.py` : sur [ρ_a, ρ_ped = 0,94], la forme PROCESS est remplacée par une cubique d'Hermite (valeur et pente
  de la forme PROCESS en ρ_a ; n_ped et pente de la forme αn = 1, −2(n0 − n_ped)/ρ_ped, en ρ_ped) ; n0 recalculé
  par dichotomie pour garder la même moyenne volumique (2ρdρ, comme `a11_passerelle/passerelle.profil_process`).
  Le choix de ρ_a a été fait avant les calculs TORAX, sur le R/L_n prescrit entre les nœuds ρ 0,90 et 0,95
  (seuil de A-11j entre 6,07 et 6,66) : ρ_a 0,85 → 6,74 (αn 0,5) ; ρ_a 0,75 → 5,86 (αn 0,5), 5,79 (αn 0,75).
- `cas_k.py` : copie de `../a11j_decrochage/cas_j.py` + `--rho_a` + capture des entrées et sorties brutes de QLKNN
  (modèle `qlknn_7_11` de fusion_surrogates, livré avec TORAX 2.0.0) au dernier appel, par `jax.debug.callback`
  posé sur `QLKNNModelWrapper.predict` depuis le script (code de TORAX non modifié). Flux en unités gyro-Bohm du
  réseau, avant règle de rotation et filtre de modes (les trois modes sont actifs ; `clip_inputs` désactivé par
  défaut, entrées dans les plages d'entraînement du modèle, ex. Ane ∈ [−5, 110]).
- `tableau.py` → `tableau.md`.

3 calculs TORAX de 100 s simulées (limite de l'unité) : αn 0,5 et 0,75 lissés depuis ρ_a 0,75 ; αn 0,5 lissé
depuis ρ_a 0,85 (proposition du DESK).

**Résultats** (`tableau.md`).
1. **Lissé depuis ρ_a 0,75, la fusion revient** : 1634,6 MW à αn 0,5 (×0,961 de αn 1,0) et 1669,4 MW à αn 0,75
   (×0,981), contre 826,0 et 848,3 MW sans lissage (A-11i, A-11j). À αn 0,5, l'écart à l'effet de forme seul
   (×0,952, A-11i) est de +0,9 % : le transport ne retire presque plus rien. H98 0,682 / 0,681 (0,680 à αn 1,0),
   ⟨Te⟩ 10,88 / 10,91 keV (10,92), χ_i 1,83-1,91 m²/s à ρ 0,80 et 2,48 à ρ 0,92 (état haut de A-11j : 1,7-1,9 et
   2,4-2,5). Stationnaires (ΔW/W sur les 10 % finaux 3,2e-5 et 1,2e-4).
2. **Lissé depuis ρ_a 0,85, l'état bas reste** : 831,0 MW (×0,489), χ_i 7,59 et 31,73 m²/s à ρ 0,80 et 0,92,
   comme sans lissage. R/L_n prescrit 6,74 entre ρ 0,90 et 0,95 : au-dessus du seuil 6,07-6,66 de A-11j. Ce n'est
   donc pas la pente infinie elle-même qui compte, mais l'amplitude du gradient de densité près de ρ 0,90-0,94 ;
   le seuil est franchi ou non selon la largeur du raccord.
3. **Mode responsable : TEM, au dernier point de QLKNN (face ρ 0,92).** État bas (ρ_a 0,85) : à ρ 0,92, Ane 10,38,
   qi_tem 23,9, qe_tem 26,5, pfe_tem 19,5, ITG et ETG nuls ; Ati 0,40-1,68 entre ρ 0,80 et 0,92 (ions aplatis par
   le transport) et aucun flux de ρ 0,72 à 0,88. États hauts (ρ_a 0,75) : à ρ 0,92, Ane 8,95-9,05, TEM déjà fort
   (qi_tem 18,0-19,5, qe_tem 13,7-14,9) mais avec un ITG présent (qi_itg 5,55-7,7) et Ati 8,2-8,5 ; de ρ 0,72 à
   0,80, ITG domine (qi_itg 4,2-6,9) avec un peu d'ETG (qe_etg 2,7-3,1 à ρ 0,72-0,76). Lecture : le TEM piloté
   par le gradient de densité au bord de la fenêtre QLKNN emporte assez de chaleur pour aplatir Ti entre ρ 0,80 et
   0,92 ; le cœur raide transmet la perte de T au centre (A-11j).

**Conclusion (provisoire).** Avec un raccord assez large (ρ_a 0,75), la forme PROCESS à cœur plat redonne à
TORAX une fusion à ≈ 1 % de l'effet de forme seul : le décrochage de A-11i/A-11j est un artefact de la transmission
de la forme PROCESS (gradient de densité au haut du piédestal) au dernier point de QLKNN, porté par le TEM, et pas
une propriété des piquages plats. Un raccord étroit (ρ_a 0,85) ne suffit pas. Pour le H de cohérence à αn < 1
(analyse de la campagne 062), utiliser le profil lissé depuis ρ_a 0,75.

**Limites.** Un seul point PROCESS (`m_c077`) ; mêmes approximations que A-11h-j (géométrie ITER hybride remise
à l'échelle, 25 mailles, densité prescrite sur 21 nœuds, QLKNN jusqu'à ρ_top 0,94, lissage 0,1) ; le seuil exact
en ρ_a (entre 0,75 et 0,85) et la sensibilité à `rho_max` de QLKNN ne sont pas mesurés ; sorties par mode lues sur
le dernier appel du modèle (état final), en unités du réseau. **Provisoire.**
