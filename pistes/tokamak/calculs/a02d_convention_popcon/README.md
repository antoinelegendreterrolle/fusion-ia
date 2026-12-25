# A-02d — SPARC : la convention du POPCON publié change-t-elle le Q ≈ 11 ? (provisoire)

*Note de relecture S-03 (2026-12-25 01:20)* : texte historique. Le critère de reproduction est tranché par l'agent (S-03, `DESK.md`, VALIDE) : Pfus et Q ±15 % aux piquages publiés, W ±15 % ; SPARC VALIDE avec réserve. Les PR citées ici sont fusionnées ; plus rien n'est demandé à Antoine sur ce point (règle 10).

Statut : questions 1 et 2 traitées (2026-12-23), question 3 renvoyée au critère de A-02c. Résultat surprenant :
PR `[À VÉRIFIER PAR ANTOINE]` (section « Convention du POPCON » de `fiches/sparc_0D.md`). Tout est **provisoire**.

## Question 2 : source de la convention
**Body, Hasse & Creely, « The SPARC Primary Reference Discharge defined by cfsPOPCON », mémo du 23 octobre 2023,
[arXiv:2311.05016](https://arxiv.org/abs/2311.05016)** (également dans la documentation de cfsPOPCON, domaine
bloqué : `docs/domaines_a_autoriser.md`). Ce qu'il dit (lu le 2026-12-23) :
- p. 1 : le point de référence (PRD) de Creely 2020 « was defined in the SPARC Physics Basis using a precursor to the
  cfsPOPCON scoping tool » ; p. 5 : une version de cfsPOPCON tirée de l'historique git (non publique) « reproduces the
  result in Figure 1 » (la fig. 4 de Creely 2020).
- p. 5-6 : l'algorithme est « back-to-front » : il choisit (⟨ne⟩, ⟨Te⟩) puis calcule la puissance qui maintient ce
  point, avec τE = C P^−0,69 = W_p/P et **« W_p ∼ ⟨n_e⟩⟨T_e⟩ »** (moyennes volumiques ; la constante C est « fixed for a
  given ⟨n_e⟩ »).
- p. 4 (tableau des entrées de Creely 2020) : profils **paraboliques** ; Prad = 2,25 × bremsstrahlung ; P dans τE =
  P_SOL = P_in − P_rad,core ; ν_Te 2,5 ; décalages ν_ne −0,1 et ν_ni −0,2 (confirme la lecture de A-02c) ;
  n_DT/ne 0,85 ; Zeff 1,5 ; c_W 1,5e-5, c_He 6e-2.
- p. 7 : « parabolic profiles have a larger volume-weighted peaking […] they overestimate the fusion power » ; la
  version publiée de cfsPOPCON prend des profils TRANSP remis à l'échelle et P_in (sans retirer le rayonnement) dans
  τE ; les deux changements se compensent à peu près (Q 14,35 et Pfus 136 MW dans la version v4.0.0, tableau p. 3).
- Le mémo ne dit pas explicitement quelle densité (volumique ou ligne) entre dans IPB98 ; le code cfspopcon 9.0.2 prend
  la volumique (relecture du 2026-12-22, `../a02c_sparc_portee/convention_cfspopcon.py`), et la phrase « C fixed for a
  given ⟨n_e⟩ » va dans ce sens **[à vérifier sur le code du précurseur, non public]**.

**Conclusion** : la convention « W en moyennes volumiques » de la PR #4 est désormais appuyée par un texte des auteurs
(« W_p ∼ ⟨n_e⟩⟨T_e⟩ » pour le code qui a produit le tableau 2), plus seulement par le code postérieur.

## Question 1 : effet de chaque convention sur Q (script `conventions_q.py`, sortie `conventions_q.txt`)
Modèle 0D à la main, profils paraboliques, entrées du tableau du mémo ; fusion calée sur 140 MW au point publié
(facteur 0,934, seuls les rapports comptent). Au point publié : W profils / W moyennes = **1,199**, n̄/⟨ne⟩ = 1,155 donc
τ98(ligne)/τ98(volumique) = **1,061**.

**Contrôle contre PROCESS** (convention cohérente, H98 1, mode 2) : Q 7,63 / 8,33 / 9,11 pour αn 0,33 / 0,43 / 0,53,
contre 8,083 / 8,900 / 9,815 dans `campagnes/057_sparc_piquage_publie/resultats.csv` (−5,6 / −6,4 / −7,2 %) ; ⟨T⟩
6,15 / 6,09 / 6,06 keV contre 6,475 / 6,350 / 6,252. Le modèle cohérent suit donc PROCESS à ≈ 6 % près sur Q.

**Calage** : en convention POPCON, H98 = 0,9731 redonne P_RF 11,10 MW, τE 0,753 s et Q 10,94 au point publié
(H98 1 : P_aux 8,70 MW, Q 13,47 ; mode 1).

**Mode 2** (P_RF 11,1 et P_ohm 1,7 MW fixés, ⟨T⟩ par le bilan), piquages publiés (ν_ne 1,43, ν_ni 1,33) :
| Convention | H98 1 : ⟨T⟩, Pfus, Q | H98 0,973 (calé) : ⟨T⟩, Pfus, Q |
|---|---|---|
| POPCON (W moyennes, n volumique) | 7,74 keV, 156,6 MW, 12,24 | 7,30 keV, 140,0 MW, 10,94 |
| W moyennes, n ligne | 8,72 keV, 194,5 MW, 15,19 (+24,2 %) | 8,26 keV, 176,7 MW, 13,81 (+26,2 %) |
| W profils, n volumique | 5,17 keV, 64,6 MW, 5,05 (−58,7 %) | 4,87 keV, 55,6 MW, 4,34 (−60,3 %) |
| **cohérente (W profils, n ligne)** | 5,90 keV, 88,8 MW, **6,94 (−43,3 %)** | 5,55 keV, 76,9 MW, **6,00 (−45,1 %)** |
Pour αn 0,33, 0,43 et 0,53 (un seul indice, comme PROCESS), le passage POPCON → cohérente coûte −39,5 à −53,4 % de Q
(détail dans `conventions_q.txt`).

**Lecture** :
- Les deux conventions jouent en sens contraire : W sans corrélation des profils (−20 % de W à ⟨T⟩ égal) rend le
  plasma « plus facile à chauffer » (−55 à −70 % de Q quand on la corrige seule) ; la densité volumique dans IPB98 est
  au contraire pessimiste (+18 à +26 % de Q quand on passe à la densité ligne). Bilan net : Q ≈ 6-7 au lieu de 11.
- C'est cette convention qui explique l'essentiel de l'écart de A-02 aux piquages publiés (057 : Q −26,5 % / −19,1 %),
  et aussi pourquoi l'accord de A-02 ne tient qu'avec αn 0,53 : PROCESS compense par un piquage plus fort et un τE
  plus long (0,88 s contre 0,77).
- **Ce n'est pas une remise en cause de SPARC** : les prédictions physiques à profils (Rodriguez-Fernandez 2020,
  TRANSP/TGLF ; notre TORAX en A-11c, Q 11,10 contre 9,0 publié, `../../torax/a11c_sparc_rf2020/`) ne dépendent pas de
  cette convention 0D. La question porte sur la marge empirique « H98 = 1 » : un calcul 0D cohérent demande
  **H98 1,100** pour retrouver Pfus 140 MW et Q 10,94 aux piquages publiés (⟨T⟩ 7,300 keV, ×1,130 face au H calé
  0,973) ; 1,082 / 1,057 / 1,036 avec un seul indice αn 0,33 / 0,43 / 0,53 (fin de `conventions_q.txt`). Autrement dit,
  le « H98 = 1 » du tableau 2 vaut H98 ≈ 1,04-1,10 dans la convention de l'ITER Physics Basis (W intégré, densité ligne).
- Limites : profils paraboliques (le mémo dit qu'ils surestiment la fusion) ; rayonnement 2,25 × bremsstrahlung (NRL,
  de mémoire) ; exposants IPB98 et énergies de réaction de mémoire **[à vérifier]** ; P_ohm fixé à 1,7 MW.

## Question 3 : critère de reproduction
Renvoyée à la décision proposée en A-02c (question 3, `../a02c_sparc_portee/README.md`) : Pfus et Q ±15 % aux piquages
publiés, plus W ±15 % **dans la convention de la publication**. Ajout proposé : pour SPARC, comparer W de PROCESS à
3/2 (⟨ne⟩ + ⟨ni⟩)⟨T⟩ V et non à W intégré sur les profils, et retenir que Q 11 correspond à H98 ≈ 1,10 en convention cohérente.
Une base `sparc_IN.DAT` aux piquages publiés avec hfact 1,10 (unité A-02e, campagne) dirait si PROCESS confirme.
