# A-11h — Point de cohérence 0D/1,5D de la machine de 400 MWe (provisoire)

**Question (DESK, A-11h).** A-11g trouve que la fusion TORAX (dents de scie, rayonnement piloté) égale
celle de PROCESS entre `hfact` 0,70 et 0,75, mais en interpolant à travers un changement de branche
PROCESS. La campagne 042 affine l'échelle ; où est le point de cohérence, quels R0 et coût ?

**Scripts.**
- `cas_h.py` : copie de `../a11g_cartographie_h/cas_h.py` ; campagne par défaut 042 (`--campagne 043_hfact_branche_basse` pour 043), f_imp = fraction
  rayonnée PROCESS − 0,203 (au lieu de − 0,283) pour que la fraction rayonnée TORAX égale celle de PROCESS.
  4 calculs locaux de 100 s simulées (≈ 17 s chacun) → `*_scie_cf*_t100.json`.
- `tableau.py` → `tableau.md` (points de 042 et 043).

**Résultats** (`tableau.md`, `../../campagnes/042_hfact_coherence_torax/analyse.md`).
- Fractions rayonnées TORAX / PROCESS à 0,3-0,8 % près en relatif (0,543-0,548 contre 0,546-0,550 sur la branche basse).
- Écart de fusion TORAX / PROCESS sur la branche Pinj 75 MW : +19,1 % (0,70), +10,0 % (0,73), +4,6 % (0,75) ;
  sur la solution Pinj 200 MW `h_c075` : −8,8 %.
- La branche Pinj 75 MW est le meilleur optimum à 0,75 (coût −9,1 %) : le point de cohérence est sur elle,
  extrapolé à H ≈ 0,767 → R0 ≈ 10,33 m (+23,7 %), coût ≈ 771 m$/kWh 1990 (+43,9 %).
- **Campagne 043** (2026-12-17) : 3 calculs de plus sur la branche basse (`m_c077` −0,3 %, `m_c078` −2,6 %,
  `m_c080` −6,9 %) → écart nul interpolé à **H ≈ 0,769**, R0 ≈ 10,33 m (+23,7 %), coût ≈ 770,6 (+43,9 %) :
  extrapolation confirmée (`../../campagnes/043_hfact_branche_basse/analyse.md`).

**Limites.** Mêmes que A-11g (géométrie ITER hybride remise à l'échelle, QLKNN, densité prescrite,
cas d'exemple PROCESS, chaîne 0D non validée sur ARC) : **provisoire**.

**À vérifier par Antoine (A-11i, A-11j, 2026-12-24, provisoire).** Le H de cohérence ≈ 0,769 est obtenu avec la
densité PROCESS (αn 1,0) prescrite à TORAX. Il est sensible au piquage : à αn 1,5, fusion TORAX +7,8 % (H +0,03 si
PROCESS ne change pas, ≈ +0,016 avec le proxy PROCESS ; campagne 062 en calcul). Sous αn ≈ 0,75-0,9, la fusion
TORAX tombe de moitié (826-848 contre 1701 MW) : seuil de transport QLKNN dans ρ 0,8-0,94 (χ_i 31,7 contre
2,4 m²/s à ρ 0,92), déclenché par la marche de densité raide de la forme PROCESS à piédestal pour αn < 1, sans
bistabilité (`../a11i_piquage/README.md`, `../a11j_decrochage/README.md`). Question : accepter que la passerelle
ne transmette que des piquages αn ≥ 1 (ou un profil lissé, A-11k), et garder H ≈ 0,77 comme point de cohérence
de référence à αn 1,0 ?
