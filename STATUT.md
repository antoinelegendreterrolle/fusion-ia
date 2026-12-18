# Statut du projet

Mis à jour : 2026-12-18 04:10

## Où on en est
- **Couche 0D (PROCESS)** : 46 campagnes revenues de GitHub Actions (047 et 048 en calcul). SPARC et ITER sont reproduits avec le réglage de rayonnement 1,0 (ITER : Pfus +3,9 %, Q −0,7 % ; SPARC : Pfus −7,7 %, Q −10,8 %, tolérance 15 %). **ARC (A-04)** : la campagne 046 a entièrement échoué (paramètre d'aimant fictif hors des plages de PROCESS, puis courant trop élevé dans le conducteur) ; base corrigée. Premier point calculé (test local) : **Pfus 189 MW contre 525 publiés (−64 %), ⟨Te⟩ 8 keV contre 14, Ip 6,0 MA contre 7,8** ; la campagne 047 cherche d'où vient cet écart. Tant qu'ARC n'est pas reproduit, les conclusions 0D restent **provisoires**.
- **Couche 1,5D (TORAX 2.0.0)** : cas publié ITER L-mode reproduit à ≤ 1,5 % (A-10). SPARC avec QLKNN et les entrées publiées (A-11c, provisoire) : Q 11,1 contre 9,0 pour TRANSP + TGLF (+23 %).
- **Machine de 400 MWe cohérente entre 0D et 1,5D** (A-11g, A-11h, provisoire) : au point 0D (H = 1,2 supposé, R0 8,35 m), TORAX avec dents de scie ne donne que 463 MW de fusion contre 1625. En baissant le confinement supposé par PROCESS, l'écart s'annule à **H ≈ 0,769 (confirmé par un calcul direct à 0,77 : −0,3 %) : R0 ≈ 10,3 m (+24 %), coût ≈ +44 %** (campagne 043). L'ancienne estimation (+28 %, +62 %) passait par un optimum local de PROCESS plus cher ; la campagne 044 montre que la branche la moins chère (Pinj 75 MW) l'est de 10-11 % sur toute la plage H 0,75-1,2.
- **Verrous de la machine de 400 MWe (0D, provisoire, campagne 044)** : contre la référence la moins chère, densité ×2 : R0 −16,0 %, coût −12,2 % ; confinement H 1,5 : R0 −8,4 %, coût −11,3 % ; q95 2,5 : coût −6,2 % (q95 2,0 n'apporte que −3,1 % car l'optimiseur, qui minimise R0, passe sur la branche chère). Champ crête TF en plateau à 12,2 T ; confinement dégradé faisable jusqu'à H = 0,42 (R0 18,9 m, coût ×3,60). Plafond de puissance fixé par le divertor : 1138 / 1296 / 1387 MWe (limite 10 / 12 / 14).
- **Optimiser le coût plutôt que la taille** (A-05e, A-05i8, campagne 045, provisoire) : la figure « coût d'investissement » de PROCESS converge et ramène toujours la machine sur la branche la moins chère (−11,5 % depuis la branche chère) ; à 400 MWe, l'optimum de coût n'est qu'à 0,13 % de l'optimum de taille. La figure « coût de l'électricité » ne fixe pas la puissance : elle construit une centrale de 626 MWe (R0 +14 %, coût du kWh −27 %, investissement +26 %), un effet d'échelle. La campagne 048 refait les leviers densité, q95 et H avec le coût d'investissement.
- **Marge L–H de SPARC** (A-12, A-12c, A-12b, provisoire) : au point nominal (Q ≈ 9), la puissance qui traverse la séparatrice ne vaut que **0,75 × le seuil** dans la convention de l'équipe SPARC (Hughes 2025, Martin DT à densité volumique). L'entrée en H-mode doit donc se faire plus bas en densité : en L-mode à ⟨n⟩ 2,0e20, 25 MW d'ICRF donnent 1,06-1,09 × ce seuil (franchi jusqu'à ≈ 2,16e20), mais 0,95-0,98 × le minimum du seuil théorique EPFL ; l'alpha n'y pèse rien (≤ 1 MW), 15 MW ne suffisent pas.
- **Tritium** (fiche V-03, validée) : 56 kg de tritium brûlés par an et par GW de fusion, pour un stock mondial d'environ 20 kg ; TBR requis ≈ 1,01-1,82 ; PROCESS ne calcule pas de TBR dans nos bases.

## Suite prévue
- Analyser 047 (ARC) : caler Ip sur 7,8 MA, comprendre l'écart de température (8 contre 14 keV) ; si l'écart reste > 15 % avec des entrées sourcées, PR à vérifier par Antoine.
- Analyser 048 (leviers densité, q95, H en coût d'investissement) : les sauts de branche de 044 disparaissent-ils ?
- A-12d : transition L–H dynamique de SPARC ; T-02 (cycle du tritium).
- A-11e (piédestal) et A-11d (vraie géométrie SPARC).
- Veille de janvier 2027 (V-07) à la 1re exécution du mois.
