# A-11i — Point de cohérence 0D/1,5D : sensibilité au piquage de densité prescrit (provisoire)

**Question (DESK, A-11i).** Le point de cohérence de la machine de 400 MWe (A-11h : fusion TORAX = fusion
PROCESS à H ≈ 0,769, `m_c077` de la campagne 043) est obtenu avec la densité de PROCESS prescrite à TORAX,
au piquage αn 1,0 de la base `large_tokamak_rr10_IN.DAT`. Ce H bouge-t-il de plus de 0,02 si αn vaut 0,5 ou 1,5 ?

**Scripts.**
- `cas_piquage.py` : copie de `../a11h_coherence/cas_h.py` (dents de scie, rayonnement piloté f_imp 0,348),
  avec l'option `--alphan` (profil PROCESS à piédestal, même ⟨n_e⟩, n_ped, n_sep ; T de départ et point PROCESS
  inchangés). 3 calculs de 100 s simulées (17-23 s chacun) → `m_c077_an{0.50,1.00,1.50}_scie_cf0.348_t100.json`.
- `tableau.py` → `tableau.md` (tableau, décomposition, H de cohérence « TORAX seul »).
- Côté PROCESS : campagne `../../campagnes/062_piquage_coherence/` (60 configurations, chaînes αn 0,5-1,5 par pas
  de 0,1 depuis m_c075, m_c077, m_c080) : **en attente de calcul**.

**Résultats** (`tableau.md`).
- Contrôle αn 1,0 = A-11h à 2,7e-14 près (Pfus 1700,91 MW).
- **αn 1,5** (n0/⟨n⟩ 1,174 → 1,241) : Pfus TORAX ×1,078 (1833,8 MW), dont effet direct de la forme ×1,040 et
  réponse du transport ×1,037 ; H98 0,693. PROCESS gardé à αn 1,0 : H de cohérence 0,801 (+0,032). Avec le proxy
  PROCESS à machine et ⟨T⟩ fixés (×1,038), écart TORAX/PROCESS +3,9 % → H ≈ 0,785 (+0,016) [estimation : la
  campagne 062 donne la vraie réponse de PROCESS].
- **αn 0,5** (n0/⟨n⟩ 1,106) : **Pfus TORAX ×0,486 (826,0 MW)**, effet direct ×0,952 seulement, **réponse du
  transport ×0,510** : ⟨Te⟩ 10,92 → 8,12 keV, Te0 20,09 → 15,36 keV, H98 0,680 → 0,591, W 1374 → 1003 MJ ;
  état stationnaire (ΔW/W 8,6e-6). Même avec le proxy PROCESS (×0,954), écart −49 % : le H de cohérence sort de la
  plage où la linéarisation de A-11h vaut (extrapolation « TORAX seul » 0,459, non fiable).
- Réponse **très asymétrique** : +3,7 % de transport pour +0,5 de αn, −49 % pour −0,5. Hypothèses non testées
  (budget de 3 calculs atteint) : seuil de QLKNN en gradient de densité (R/L_n), boucle chauffage α → T (comme
  l'effondrement de A-11b), ou deuxième état stationnaire (bistabilité) atteint depuis le même départ. → A-11j.

**Réponse à la question (provisoire).** Oui : le H de cohérence bouge de plus de 0,02 dès que TORAX reçoit un
autre piquage que PROCESS (+0,032 à αn 1,5) ; au même changement des deux côtés, ≈ +0,016 à αn 1,5 (sous le seuil,
estimation à confirmer par 062), et un décrochage non linéaire à αn 0,5. Le H ≈ 0,77 de A-11h n'est donc
robuste qu'au voisinage de αn 1,0 ; vers des profils plats, la chaîne PROCESS → TORAX + QLKNN perd la moitié de
la fusion.

**Limites.** Mêmes que A-11h (géométrie ITER hybride remise à l'échelle, QLKNN, densité prescrite et non
transportée, rayonnement en fraction fixe du chauffage, cas d'exemple PROCESS, chaîne 0D non validée sur ARC) ;
décomposition « effet direct » au poids cylindrique 2ρdρ et avec Ti final de αn 1,0. **Provisoire.**

**Suite (A-11j, 2026-12-24).** Pas de bistabilité ; seuil entre αn 0,75 et 0,9, localisé dans la fenêtre de bord de
QLKNN (ρ 0,8-0,94) et déclenché par la marche de densité raide de la forme PROCESS pour αn < 1
(`../a11j_decrochage/README.md`). Les points αn < 1 de ce tableau ne sont donc pas utilisables tels quels pour le
H de cohérence (lissage à faire : A-11k).
