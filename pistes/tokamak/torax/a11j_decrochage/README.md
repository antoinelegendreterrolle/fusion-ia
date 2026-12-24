# A-11j — Décrochage de TORAX + QLKNN à densité plate (provisoire)

**Question (DESK, A-11j).** A-11i trouve sur `m_c077` (043, H 0,77) que la fusion TORAX tombe de 1700,9 à
826,0 MW (×0,486) quand le piquage de densité prescrit passe de αn 1,0 à 0,5, dont ×0,510 par le transport,
alors que αn 1,5 donne ×1,078. Seuil, boucle de chauffage α, ou deuxième état stationnaire ?

**Scripts.** `cas_j.py` (copie de `../a11i_piquage/cas_piquage.py` + `--depart` pour partir des profils T finaux
d'un autre calcul + sauvegarde des χ, D, V turbulents et des densités finales) ; `tableau.py` → `tableau.md`.
5 calculs de 100 s simulées (23-40 s chacun) : αn 0,75, 0,6, 0,9 ; αn 0,5 parti de l'état final de αn 1,0 ;
αn 1,0 parti de l'état final de αn 0,5.

**Résultats** (`tableau.md`).
1. **Pas de bistabilité.** αn 0,5 parti de l'état chaud de αn 1,0 redonne 826,0 MW (= départ PROCESS) ; αn 1,0
   parti de l'état froid de αn 0,5 remonte à 1700,9 MW (trace : 878 → 1112 → 1701 MW). Un seul état par αn.
2. **Seuil net entre αn 0,75 et 0,9** : 848,3 MW (0,75), 835,1 (0,6), 826,0 (0,5) contre 1621,8 (0,9),
   1700,9 (1,0), 1833,8 (1,5). L'état bas est presque indépendant de αn (±1,1 %).
3. **Localisation : la fenêtre de bord de QLKNN (ρ 0,8-0,94, juste sous le haut du piédestal).** État bas :
   χ_i 7,6 m²/s à ρ 0,80 et 31,7 à ρ 0,92, contre 1,7-1,9 et 2,4-2,5 dans l'état haut (×4, ×13) ; χ_e 31,7
   contre 2,2-3,8 à ρ 0,92. Les gradients du cœur (R/L_Ti 5,2-6,7 à ρ 0,44-0,68) sont les mêmes dans les deux
   états (profils raides) : Ti à ρ 0,80 −24 % (5,64 contre 7,45 keV) se transmet au centre (Ti0 −23 %,
   14,35 contre 18,71 keV), d'où ⟨T⟩ −26 % et la fusion ÷2.
4. **Déclencheur : le gradient de densité prescrit juste sous ρ_ped.** R/L_n entre les nœuds ρ 0,90 et 0,95 du
   profil envoyé à TORAX : 5,75 (αn 1,0), 6,07 (0,9 : état haut), 6,66 (0,75 : état bas), 8,05 (0,5). La forme
   PROCESS à piédestal n_ped + (n0 − n_ped)(1 − (ρ/ρ_ped)²)^αn a une pente **infinie** en ρ → ρ_ped⁻ pour
   αn < 1 (finie à 1, nulle au-delà) : plus le cœur est plat, plus la marche de densité au haut du piédestal est
   raide, et la fenêtre de bord de QLKNN bascule vers un transport élevé au-delà de R/L_n ≈ 6,1-6,7.
5. **Boucle de chauffage α** : non testée séparément (TORAX 2.0.0 n'a pas de source α figée dans la passerelle) ;
   l'absence d'hystérésis et la localisation au bord montrent qu'elle amplifie au plus la chute, sans la créer.

**Conclusion (provisoire).** Le décrochage de A-11i est un **seuil de transport de bord** déclenché par la forme
du profil de densité PROCESS transposée telle quelle à TORAX (marche raide à ρ_ped pour αn < 1), pas un
deuxième état stationnaire ni un effet du cœur. Pour la cohérence 0D/1,5D, des piquages αn < 1 ne sont pas
utilisables avec cette forme sans lisser la marche de densité au haut du piédestal ; le mode QLKNN en cause
(ITG, TEM ou ETG) n'est pas identifié (flux par mode non sortis).

**Limites.** Mêmes que A-11h et A-11i (géométrie ITER hybride remise à l'échelle, grille de 25 mailles, profil
de densité prescrit sur 21 nœuds, QLKNN jusqu'à ρ_top 0,94, lissage 0,1, cas d'exemple PROCESS) ; un seul point
PROCESS (`m_c077`). **Provisoire.**
