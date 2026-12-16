# Statut du projet

Mis à jour : 2026-12-16 03:40

## Où on en est
- **Couche 0D (PROCESS)** : 41 campagnes calculées sur GitHub Actions et analysées ; la 042 (point de cohérence 0D/1,5D) est en calcul. SPARC et ITER sont reproduits avec le réglage de rayonnement 1,0 (ITER : Pfus +3,9 %, Q −0,7 % ; SPARC : Pfus −7,7 %, Q −10,8 %, tolérance 15 %). ARC n'est pas encore reproduit : les conclusions 0D restent **provisoires**.
- **Couche 1,5D (TORAX 2.0.0)** : cas publié ITER L-mode reproduit à ≤ 1,5 % (A-10). **SPARC avec QLKNN et les entrées publiées** (A-11c, provisoire) : Q 11,1 contre 9,0 pour TRANSP + TGLF (+23 %, dans le seuil de 30 %). Le modèle de dents de scie compte pour ~35 % de Q.
- **Machine de 400 MWe en 1,5D** (A-11f, A-11g, provisoire) : au point 0D (H = 1,2 supposé, R0 8,35 m), TORAX avec dents de scie ne donne que 463 MW de fusion contre 1625 (−71 %). Sur la cartographie 0D à confinement plus bas, l'écart s'annule vers H ≈ 0,735 : **la machine cohérente entre les deux couches a R0 ≈ 10,7 m (+28 %) et coûte ≈ 62 % de plus**. La forme du profil PROCESS y est compatible avec les dents de scie (Te0/⟨Te⟩ 1,85-1,88 dans les deux codes) ; l'écart de Te0 venait du H = 1,2 imposé.
- **Passerelle PROCESS → TORAX** (A-11) : hypothèses 0D les plus fragiles : le piédestal (SPARC sans piédestal : 1,8 MW de fusion), le facteur H = 1,2 (qui impose un cœur à 29 keV que les dents de scie interdisent).
- **Verrous de la machine de 400 MWe (0D, provisoire)** : champ crête TF en plateau à 12,2 T ; densité ×2 : R0 −15,6 % ; confinement H 1,5 : R0 −8,8 % ; confinement dégradé faisable jusqu'à H = 0,42 (R0 18,9 m, coût ×3,60). Plafond de puissance fixé par le divertor : 1138 / 1296 / 1387 MWe (limite 10 / 12 / 14).
- **Tritium** (fiche V-03, **relue et validée**) : un réacteur brûle 56 kg de tritium par an et par GW de fusion (vérifié avec CODATA), pour un stock mondial d'environ 20 kg. TBR requis de ≈ 1,01 à 1,82 selon la fraction brûlée ; inventaire de démarrage ~1 kg pour 100 MW, ~11 kg pour 3 GW, 0,3-1,1 kg pour ARC. TBR publiés : ARC 1,1, MANTA 1,15 ; seule mesure directe (BABY) 24 % sous le calcul (corrigé à la relecture : ×1,32, pas ×2,3). PROCESS ne calcule pas de TBR dans nos bases.

## Suite prévue
- A-11h : analyser la campagne 042 (H de 0,70 à 0,75 au pas de 0,01) et fixer le point de cohérence 0D/1,5D (R0 et coût) avec 2-3 calculs TORAX.
- A-12 : marge L–H de SPARC avec TORAX.
- A-11e : sensibilité de QLKNN au piédestal ; A-11d : vraie géométrie SPARC (q95 4,1 contre 3,4).
- A-20 (TBR avec OpenMC, installation à trouver) ; T-02 (modèle de cycle du tritium) ; relecture de V-07 ; V-02b ; reproduire ARC (A-04) pour lever le « provisoire » 0D.
