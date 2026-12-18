# Statut du projet

Mis à jour : 2026-12-18 02:45

## Où on en est
- **Couche 0D (PROCESS)** : 44 campagnes calculées et analysées sur GitHub Actions (045 et 046 en calcul). SPARC et ITER sont reproduits avec le réglage de rayonnement 1,0 (ITER : Pfus +3,9 %, Q −0,7 % ; SPARC : Pfus −7,7 %, Q −10,8 %, tolérance 15 %). **ARC (A-04)** : base écrite depuis la publication (Sorbom 2015 : cible Pfus 525 MW, Q 13,6 avec H98 = 1,8), campagne 046 en calcul ; le modèle d'aimant de PROCESS plante à 9,2 T avec tous ses supraconducteurs réels, d'où un conducteur fictif sans effet sur le plasma. Tant qu'ARC n'est pas reproduit, les conclusions 0D restent **provisoires**.
- **Couche 1,5D (TORAX 2.0.0)** : cas publié ITER L-mode reproduit à ≤ 1,5 % (A-10). SPARC avec QLKNN et les entrées publiées (A-11c, provisoire) : Q 11,1 contre 9,0 pour TRANSP + TGLF (+23 %).
- **Machine de 400 MWe cohérente entre 0D et 1,5D** (A-11g, A-11h, provisoire) : au point 0D (H = 1,2 supposé, R0 8,35 m), TORAX avec dents de scie ne donne que 463 MW de fusion contre 1625. En baissant le confinement supposé par PROCESS, l'écart s'annule à **H ≈ 0,769 (confirmé par un calcul direct à 0,77 : −0,3 %) : R0 ≈ 10,3 m (+24 %), coût ≈ +44 %** (campagne 043). L'ancienne estimation (+28 %, +62 %) passait par un optimum local de PROCESS plus cher ; la campagne 044 montre que la branche la moins chère (Pinj 75 MW) l'est de 10-11 % sur toute la plage H 0,75-1,2.
- **Verrous de la machine de 400 MWe (0D, provisoire, campagne 044)** : contre la référence la moins chère, densité ×2 : R0 −16,0 %, coût −12,2 % ; confinement H 1,5 : R0 −8,4 %, coût −11,3 % ; q95 2,5 : coût −6,2 % (q95 2,0 n'apporte que −3,1 % car l'optimiseur, qui minimise R0, passe sur la branche chère). Champ crête TF en plateau à 12,2 T ; confinement dégradé faisable jusqu'à H = 0,42 (R0 18,9 m, coût ×3,60). Plafond de puissance fixé par le divertor : 1138 / 1296 / 1387 MWe (limite 10 / 12 / 14).
- **Optimiser le coût plutôt que la taille** (A-05e, en cours) : toutes les cartographies minimisent R0. Basculer PROCESS sur « coût de l'électricité » ne converge pas directement (test local : 200 itérations sans solution faisable, plantage au démarrage à froid) ; la campagne 045 teste trois façons de le faire converger.
- **Marge L–H de SPARC** (A-12, A-12c relue, provisoire) : au point nominal (Q ≈ 9, 11 MW), TORAX donne 24,0 MW traversant la séparatrice. Dans la convention de l'équipe SPARC (Hughes 2025 : P_loss − P_rad face à Martin DT à la densité volumique, vérifiée sur leur tableau 1 à −4 %), c'est **0,75 × le seuil** (0,90 avec le bilan publié de Creely 2020 ; 1,20 avec les 25 MW d'ICRF) : l'entrée en H-mode doit se faire à plus basse densité (≈ 2e20, ce que dit l'article), pas au point nominal. Seuil théorique EPFL : 0,86-0,94.
- **Accès à la H-mode de SPARC depuis la L-mode** (A-12b, provisoire) : TORAX sans piédestal, 25 MW d'ICRF à ⟨n⟩ 2,0e20 → 1,06-1,09 × le seuil Martin DT (franchi jusqu'à ≈ 2,16e20), mais 0,95-0,98 × le minimum du seuil théorique EPFL. L'alpha ne pèse rien en L-mode (≤ 1 MW) ; 15 MW ne suffisent pas (0,70).
- **Tritium** (fiche V-03, validée) : 56 kg de tritium brûlés par an et par GW de fusion, pour un stock mondial d'environ 20 kg ; TBR requis ≈ 1,01-1,82 ; PROCESS ne calcule pas de TBR dans nos bases.

## Suite prévue
- A-12d : transition L–H dynamique de SPARC (modèle de formation de TORAX, rampe de densité vers le nominal).
- Analyser 046 (ARC) : caler Ip sur 7,8 MA, comparer Pfus et Q à ±15 % ; si validé, le « provisoire » 0D est levé. T-02 (cycle du tritium).
- Analyser 045 (A-05e / A-05i8) ; si l'optimisation du coût converge, refaire avec elle les leviers densité et q95.
- A-11e (piédestal) et A-11d (vraie géométrie SPARC).
- Veille de janvier 2027 (V-07) à la 1re exécution du mois.
