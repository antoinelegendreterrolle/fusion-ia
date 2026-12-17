# Statut du projet

Mis à jour : 2026-12-17 01:40

## Où on en est
- **Couche 0D (PROCESS)** : 43 campagnes calculées sur GitHub Actions et analysées, aucune en attente. SPARC et ITER sont reproduits avec le réglage de rayonnement 1,0 (ITER : Pfus +3,9 %, Q −0,7 % ; SPARC : Pfus −7,7 %, Q −10,8 %, tolérance 15 %). ARC n'est pas encore reproduit : les conclusions 0D restent **provisoires**.
- **Couche 1,5D (TORAX 2.0.0)** : cas publié ITER L-mode reproduit à ≤ 1,5 % (A-10). SPARC avec QLKNN et les entrées publiées (A-11c, provisoire) : Q 11,1 contre 9,0 pour TRANSP + TGLF (+23 %).
- **Machine de 400 MWe cohérente entre 0D et 1,5D** (A-11g, A-11h, provisoire) : au point 0D (H = 1,2 supposé, R0 8,35 m), TORAX avec dents de scie ne donne que 463 MW de fusion contre 1625. En baissant le confinement supposé par PROCESS, l'écart s'annule à **H ≈ 0,769 (confirmé par un calcul direct à 0,77 : −0,3 %) : R0 ≈ 10,3 m (+24 %), coût ≈ +44 %** (campagne 043). L'ancienne estimation (+28 %, +62 %) passait par un optimum local de PROCESS.
- **Point d'attention** : la cartographie 0D en `hfact` (A-05i, campagne 037) a suivi l'optimum local le plus cher (chauffage 200 MW) : de H 0,75 à 0,85, la solution à 75 MW est moins chère de 9-10 % (043), et de 11 % à H 1,2. Relecture à faire (A-05i7).
- **Verrous de la machine de 400 MWe (0D, provisoire)** : champ crête TF en plateau à 12,2 T ; densité ×2 : R0 −15,6 % ; confinement H 1,5 : R0 −8,8 % ; confinement dégradé faisable jusqu'à H = 0,42 (R0 18,9 m, coût ×3,60). Plafond de puissance fixé par le divertor : 1138 / 1296 / 1387 MWe (limite 10 / 12 / 14).
- **Marge L–H de SPARC** (A-12, provisoire) : seuil théorique EPFL (arXiv 2605.00624) reproduit à 1,2 % près (25,7 MW). Au point nominal (Q ≈ 9, 11 MW de chauffage), TORAX donne 24,0 MW traversant la séparatrice : 0,86-0,94 × le seuil EPFL, mais 1,12 × le seuil empirique de Martin (DT) ; marge entre −14 % et +13 % selon les définitions. À 25 MW, la H-mode installée a 38 % de marge, mais un piédestal à moitié formé reste sous le seuil.
- **Tritium** (fiche V-03, validée) : 56 kg de tritium brûlés par an et par GW de fusion, pour un stock mondial d'environ 20 kg ; TBR requis ≈ 1,01-1,82 ; PROCESS ne calcule pas de TBR dans nos bases.

## Suite prévue
- Relecture de la veille de décembre (V-07).
- A-12c (lire Hughes 2025 sur la marge L–H de SPARC) puis A-12b (accès en L-mode avec TORAX).
- A-11e (piédestal) et A-11d (vraie géométrie SPARC).
- A-05i7 : refaire la cartographie de `hfact`, q95 et densité sur la branche à 75 MW de chauffage.
- T-02 (cycle du tritium) ; A-04 (ARC) pour lever le « provisoire » 0D.
