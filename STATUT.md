# Statut du projet

Mis à jour : 2026-12-17 04:45

## Où on en est
- **Couche 0D (PROCESS)** : 43 campagnes calculées sur GitHub Actions et analysées ; la campagne 044 (cartographie `hfact`, q95, densité sur la branche la moins chère de PROCESS) est en calcul. SPARC et ITER sont reproduits avec le réglage de rayonnement 1,0 (ITER : Pfus +3,9 %, Q −0,7 % ; SPARC : Pfus −7,7 %, Q −10,8 %, tolérance 15 %). ARC n'est pas encore reproduit : les conclusions 0D restent **provisoires**.
- **Couche 1,5D (TORAX 2.0.0)** : cas publié ITER L-mode reproduit à ≤ 1,5 % (A-10). SPARC avec QLKNN et les entrées publiées (A-11c, provisoire) : Q 11,1 contre 9,0 pour TRANSP + TGLF (+23 %).
- **Machine de 400 MWe cohérente entre 0D et 1,5D** (A-11g, A-11h, provisoire) : au point 0D (H = 1,2 supposé, R0 8,35 m), TORAX avec dents de scie ne donne que 463 MW de fusion contre 1625. En baissant le confinement supposé par PROCESS, l'écart s'annule à **H ≈ 0,769 (confirmé par un calcul direct à 0,77 : −0,3 %) : R0 ≈ 10,3 m (+24 %), coût ≈ +44 %** (campagne 043). L'ancienne estimation (+28 %, +62 %) passait par un optimum local de PROCESS ; la cartographie 0D en `hfact` (037) a suivi cet optimum plus cher (de 9 à 11 % selon H) : relecture à faire (A-05i7).
- **Verrous de la machine de 400 MWe (0D, provisoire)** : champ crête TF en plateau à 12,2 T ; densité ×2 : R0 −15,6 % ; confinement H 1,5 : R0 −8,8 % ; confinement dégradé faisable jusqu'à H = 0,42 (R0 18,9 m, coût ×3,60). Plafond de puissance fixé par le divertor : 1138 / 1296 / 1387 MWe (limite 10 / 12 / 14).
- **Marge L–H de SPARC** (A-12, A-12c relue, provisoire) : au point nominal (Q ≈ 9, 11 MW), TORAX donne 24,0 MW traversant la séparatrice. Dans la convention de l'équipe SPARC (Hughes 2025 : P_loss − P_rad face à Martin DT à la densité volumique, vérifiée sur leur tableau 1 à −4 %), c'est **0,75 × le seuil** (0,90 avec le bilan publié de Creely 2020 ; 1,20 avec les 25 MW d'ICRF) : l'entrée en H-mode doit se faire à plus basse densité (≈ 2e20, ce que dit l'article), pas au point nominal. Seuil théorique EPFL : 0,86-0,94.
- **Tritium** (fiche V-03, validée) : 56 kg de tritium brûlés par an et par GW de fusion, pour un stock mondial d'environ 20 kg ; TBR requis ≈ 1,01-1,82 ; PROCESS ne calcule pas de TBR dans nos bases.

## Suite prévue
- Analyser la campagne 044 (A-05i7) : les gains de densité, q95 et confinement de A-05i changent-ils sur la branche la moins chère ?
- A-12b : accès en L-mode à ⟨n⟩ ≈ 2e20 avec TORAX, critère de Hughes 2025 (P_net face à Martin DT à densité volumique).
- A-11e (piédestal) et A-11d (vraie géométrie SPARC).
- A-04 (ARC) pour lever le « provisoire » 0D ; T-02 (cycle du tritium).
- Veille de janvier 2027 (V-07) à la 1re exécution du mois.
