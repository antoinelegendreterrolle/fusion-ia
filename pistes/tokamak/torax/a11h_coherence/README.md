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

**Sensibilité au piquage de densité (A-11i à A-11l, 2026-12-24, provisoire).** Le H de cohérence ≈ 0,769 est
obtenu avec la densité PROCESS (αn 1,0) prescrite à TORAX. Avec la forme PROCESS brute, la fusion TORAX tombe de moitié
sous αn ≈ 0,75-0,9 (826-848 contre 1701 MW, `../a11j_decrochage/README.md`) : seuil de transport TEM de QLKNN au
dernier point de sa fenêtre (ρ 0,92), déclenché par le gradient de densité près de ρ 0,90-0,94, sans bistabilité
(`../a11k_lissage/README.md`). C'est un **artefact de passerelle** : avec la marche de densité lissée depuis ρ_a 0,75 à
⟨n⟩ égal, la fusion revient (1634,6 MW à αn 0,5, A-11k) et, sur les optima réoptimisés par PROCESS (campagne 062), le
H de cohérence vaut **0,764-0,783 de αn 0,5 à 1,5** (`../a11l_coherence_lissee/README.md`). **Choix de construction
proposé** : H ≈ 0,77 à αn 1,0 reste le point de cohérence de référence ; le lissage depuis ρ_a 0,75 (aujourd'hui dans
`../a11k_lissage/lissage.py`, pas encore dans `../a11_passerelle/`) devient le défaut de la passerelle pour αn < 1
(unité A-11m). Limite : le seuil se situe entre ρ_a 0,75 et 0,80 ; un raccord plus étroit retombe dans l'état bas.

> **Note A-11p (2026-12-28, provisoire, PR à contre-expertiser)** — ces points ont été calculés avec le facteur 200 de diffusion du courant de la passerelle, qui fait se déclencher les dents de scie presque à chaque pas (`m_c077` : 193 crashs sur 387 pas, période 0,259 s) et maintient q0 ≈ 0,90. Avec la diffusion physique (facteur 1 après 50 s), la fusion TORAX monte de +11,1 % (`m_c077` 1700,9 → 1889,5 MW) et +11,3 % (`m_c080`) ; écart TORAX/PROCESS +10,72 % (H 0,77), +3,62 % (0,80), −0,61 % (0,82), −6,34 % (0,85) : **H de cohérence ≈ 0,813-0,817** au lieu de 0,769, R0 ≈ 9,99-10,01 m (+19,6 à +19,9 %), coût ≈ 723-727 (+35,0 à +35,7 %). Détail : `../a11p_audit_facteur200/README.md`, `tableau.txt`.
