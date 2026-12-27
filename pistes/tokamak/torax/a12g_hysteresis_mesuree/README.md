# A-12g — Facteur d'hystérésis P_HL/P_LH mesuré, face à celui qu'exige le nominal de SPARC

Unité A-12g (2026-12-27). Aucun calcul TORAX : lecture de sources et arithmétique (`calcul.py` → `calcul.txt`).

## Question
A-12e et A-12f : au nominal de SPARC (11 MW d'ICRF), la puissance nette (rayonnement de cœur retiré) vaut
**0,728** du seuil de l'éq. (6) de Delabie 2026 et **0,782** du seuil de Hughes 2025
(`../a12e_hysteresis/README.md`, tableau l. 59). La H-mode n'y tient que si le seuil de retour H → L
est au plus 0,73-0,78 fois le seuil d'accès. Cette hystérésis est-elle dans la plage mesurée ?

## Source primaire lue (accès ouvert, OSTI)
D.M. Thomas, R.J. Groebner, K.H. Burrell, T.H. Osborne, T.N. Carlstrom, *The back transition and hysteresis
effects in DIII-D*, rapport General Atomics GA-A22697, septembre 1997 (préprint de PPCF 40 (1998) 707),
https://www.osti.gov/servlets/purl/639746 (PDF scanné, lu en image).

- Résumé, p. iv : « Defining the hysteresis in terms of the ratio of sustaining to threshold power, PHL/PLH may
  need to be as small as 50% for ITER. […] Careful analysis of the power flow through the edge gives values for
  the sustaining power which are well below the corresponding threshold powers (PHL/PLH = 35%–70%), indicating
  substantial hysteresis can be achieved in this parameter. »
- Convention, éq. (1), p. 1 : « PSEP = PAUX + POH − PCORE − d(WP)/dt », où PCORE est la « radiation from inside
  the separatrix » ; éq. (2) : « η = PHL/PLH ». C'est la convention **P_net** de A-12c à A-12f (rayonnement de
  cœur retiré, dW/dt retiré).
- P. 4 (choc 92091, dérive ∇B défavorable) : « the required sustaining power being only 15%–20% of the threshold
  power » ; dérive vers le point X : « we obtain about a factor of two in the power hysteresis as opposed to a
  factor of five or six ». Légende de la fig. 2 : densité ligne « 2.35 × 10^19 m^−3 at the forward transition and
  4.48 × 10^19 m^−3 at the back transition ».
- P. 7 : « Analysis of other shots does not always reveal power hysteresis; in particular for our low density,
  low-power threshold studies we have found very little difference in the calculated values for PSEP. »
- P. 8 (conclusions) : « The observed power hysteresis is as large as required by ITER in the higher density
  regime on DIII-D. »
- Machine à paroi carbone (DIII-D, 1997).

Source secondaire DIII-D, qualitative : résumé IAEA FEC 2016, EX/5-1 (contribution 664),
https://conferences.iaea.org/event/98/contributions/12003/contribution.pdf : « The power difference
(delta_P=P_LH-P_HL) between the L-H transition and H-L back transition increases with increasing density in D
plasmas, but reduces in H plasmas, indicating stronger hysteresis in D plasmas as density is increased. » Pas de
valeur chiffrée.

Parois métalliques :
- ASDEX Upgrade (paroi W) : Plank et al. 2023, PPCF 65 014001, p. 10, déjà cité mot pour mot en A-12e
  (`../a12e_hysteresis/README.md`) : hystérésis « usually observed », non chiffrée.
- JET-ILW : actes EPS 2013 P2.168 et EPS 2014 P1.013 (lac913.epfl.ch, **bloqué**) ; seuls des extraits de moteur de
  recherche ont été vus (« no or weak hysteresis », « no indication for a hysteresis between L-H and H-L
  transitions ») : **[à vérifier]**, non cités comme source.
- MAST (sphérique) : Andrew et al., rapport UKAEA-CCFE-PR(19)67,
  https://scientific-publications.ukaea.uk/wp-content/uploads/UKAEA-CCFE-PR1967.PDF : P_HL a une dépendance en
  densité plus faible que P_LH (éq. 4-5, exposants illisibles dans l'extraction texte), « the limited amount of data
  means this indication of power threshold hysteresis at the highest densities and will be an area of planned
  future experimental investigation » (conclusions) : pas de rapport chiffré.
- Non lus (domaines refusés par le proxy) : Ryter et al. 2013 (pure.mpg.de, repositum.tuwien.at), C-Mod
  (dspace.mit.edu, core.ac.uk), MAST version MDPI (mdpi.com). Voir `docs/domaines_a_autoriser.md`.

## Calcul (`calcul.txt`)
1. Bande publiée η = 0,35-0,70 (P_net) : entièrement sous les 0,728 requis (éq. 6) et 0,782 (Hughes). Marge au haut
   de la bande : +0,028 et +0,082.
2. Les η de Thomas comparent des puissances prises à des densités différentes (choc 92091 : 2,35 → 4,48e19).
   L'hystérésis de TORAX (A-12f) est à densité fixe (seuil de retour h × P_LH(n̄e(t))). Ramené à la densité du
   retour, P_LH y vaut 1,588 × (Martin, n^0,717) ou 1,994 × (éq. 6, n^1,07) celui de l'aller : η à densité fixe
   0,094-0,126 ou 0,075-0,100 au lieu de 0,15-0,20. La correction **creuse** l'hystérésis : elle ne renverse pas
   le point 1.
3. Sans hystérésis (η = 1), le nominal à 11 MW perd la H-mode (A-12f : 17 MW perdent, 19 MW tiennent).

## Conclusion (provisoire)
- L'hystérésis qu'exige le nominal de SPARC à 11 MW en convention P_net (h ≤ 0,73) est **dans la plage mesurée sur
  DIII-D** (35-70 %, même convention), avec une faible marge au bord haut (0,03).
- Mais cette plage vient d'une machine à paroi carbone, avec des chocs sans hystérésis visible à basse densité
  (p. 7) ; sur les machines à paroi métallique lues (ASDEX Upgrade) ou entrevues (JET-ILW), l'hystérésis est
  qualitative ou faible. SPARC aura une paroi métallique **[à vérifier : matériau de la première paroi de SPARC]**.
- Donc : le maintien de la H-mode nominale de SPARC à 11 MW reste suspendu à un facteur que les mesures ouvertes
  placent entre « suffisant » (DIII-D) et « absent » (parois métalliques, non chiffré). La puissance sans hystérésis
  (17-19 MW, A-12f) reste la borne prudente. C'est la dépendance déjà annoncée en A-12d à A-12f, pas un désaccord avec
  une publication : pas de PR.
