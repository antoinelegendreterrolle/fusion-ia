# Statut du projet

Mis à jour : 2026-12-16 04:55

## Où on en est
- **Couche 0D (PROCESS)** : 42 campagnes calculées sur GitHub Actions et analysées ; la 043 (prolongement de la branche Pinj 75 MW, `hfact` 0,76-0,85) est en calcul. SPARC et ITER sont reproduits avec le réglage de rayonnement 1,0 (ITER : Pfus +3,9 %, Q −0,7 % ; SPARC : Pfus −7,7 %, Q −10,8 %, tolérance 15 %). ARC n'est pas encore reproduit : les conclusions 0D restent **provisoires**.
- **Couche 1,5D (TORAX 2.0.0)** : cas publié ITER L-mode reproduit à ≤ 1,5 % (A-10). SPARC avec QLKNN et les entrées publiées (A-11c, provisoire) : Q 11,1 contre 9,0 pour TRANSP + TGLF (+23 %).
- **Machine de 400 MWe cohérente entre 0D et 1,5D** (A-11g, A-11h, provisoire) : au point 0D (H = 1,2 supposé, R0 8,35 m), TORAX avec dents de scie ne donne que 463 MW de fusion contre 1625. En baissant le confinement supposé par PROCESS, l'écart s'annule vers **H ≈ 0,77 (extrapolé) : R0 ≈ 10,3 m (+24 %), coût ≈ +44 %**. L'ancienne estimation (+28 %, +62 %) passait par un optimum local de PROCESS (campagne 042 : à H 0,75, la solution à 75 MW de chauffage est 9 % moins chère que celle à 200 MW).
- **Point d'attention** : la cartographie 0D en `hfact` (A-05i, campagne 037) a peut-être suivi un optimum local au-dessus de H 0,75 ; la campagne 043 le dira.
- **Verrous de la machine de 400 MWe (0D, provisoire)** : champ crête TF en plateau à 12,2 T ; densité ×2 : R0 −15,6 % ; confinement H 1,5 : R0 −8,8 % ; confinement dégradé faisable jusqu'à H = 0,42 (R0 18,9 m, coût ×3,60). Plafond de puissance fixé par le divertor : 1138 / 1296 / 1387 MWe (limite 10 / 12 / 14).
- **Tritium** (fiche V-03, validée) : 56 kg de tritium brûlés par an et par GW de fusion, pour un stock mondial d'environ 20 kg ; TBR requis ≈ 1,01-1,82 ; PROCESS ne calcule pas de TBR dans nos bases.

## Suite prévue
- A-11h : analyser la campagne 043, confirmer le point de cohérence avec 1-2 calculs TORAX, et vérifier si la cartographie A-05i au-dessus de H 0,75 doit être refaite.
- A-12 : marge L–H de SPARC avec TORAX.
- A-11e (piédestal) et A-11d (vraie géométrie SPARC).
- Relecture de V-07 ; T-02 (cycle du tritium) ; A-04 (ARC) pour lever le « provisoire » 0D.
