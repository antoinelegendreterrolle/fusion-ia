# Sources des valeurs publiées utilisées par la campagne 095 (A-06b2)

Lues le 2027-01-02 (exécution de 03:15 UTC). Citations mot pour mot, extraites par `pdftotext -layout`.

## Solénoïde central (contrainte 72, Tresca ; base 750 MPa)
Auclair, Boudes, Duchateau, Nardon, Pittaluga, Sarazin, Sutcliffe, Torre (CEA IRFM),
« Impact of mechanical constraints on tokamak design and implications for high field power plants »,
arXiv:2606.07201v1 (5 juin 2026), https://arxiv.org/pdf/2606.07201
- p. 13, « Table 3: CS benchmark », ligne « σlim (MPa) » : ITER **667** (acier JK2LB), EU-DEMO **600** (316L),
  JT60-SA 547, EAST 547, ARC V1 1000 (CHSN01), SPARC 1000 (CHSN01).
- p. 10 : « This cyclic loading induces fatigue, whose actual impact depends on the steel microstructure and the
  number of cycles over the plant lifetime [51, 52, 53]. As a first approximation, σlim is divided by a factor of 2
  in the Tresca criterion, consistent with standard practice in preliminary design studies. »
- p. 11 : « austenitic steel with a fatigue-reduced allowable stress σeff = 300 MPa » (cas de comparaison MADE).
- p. 3 : « a typical value of 660 MPa, if one considers 316L steel, or 1000 MPa, if one considers CHSN01 steel ».

Valeurs retenues : 667, 600, 375 (= 750 / 2, règle de fatigue appliquée à la base), 1000 (acier CHSN01).
Ce ne sont pas des incertitudes mais l'éventail des choix publiés ; la base (750 MPa) est au-dessus des deux
machines Nb3Sn publiées.

## Divertor (contrainte 68, PsepBt/(q95 A R) ; base 10 MW T/m)
Asakura, Hoshino, Kakudate, Subba, You, Wiesen, Rognlien, Ding, Kwon, « Recent Progress of Plasma Exhaust
Concepts and Divertor Designs for Tokamak DEMO Reactors », LLNL-CONF-855676 (PSI-25, 2022 ; version du
9 octobre 2023), https://www.osti.gov/servlets/purl/2019554
- p. 6 (numérotation imprimée ; p. 7 du PDF) : « (i) maximum tolerable heat load condition of PsepBT/q95RpA ~9 MWTm-1 »
  et « Appropriate design points for the divertor operation (PsepBt/q95RpA £ 9 MWTm-1) » [£ = ≤ mal extrait],
  pour EU DEMO1.

Valeur retenue : 9 (durcissement de 10 %). Non lus : Siccinio et al. (pure.mpg.de : HTTP 403 ;
scipub.euro-fusion.org : 503), qui donneraient 9,2 pour la base EU-DEMO 2017 [à vérifier].

## Densité (contrainte 5, n/n_G ; base 1,0)
Même source, p. 6 : « recent experiments (JET-ILW and AUG) reported the restriction at high-fGW (0.9-1) to obtain
H-mode plasmas only by external gas fueling [36] ». Auclair et al., p. 13, « Table 4: Key D0FUS vs PROCESS outputs
for the EU-DEMO1 adapted to maintain the target Greenwald fraction fG = 1.1. »

Valeurs retenues : 0,9 (durcissement) ; 1,1 = relâchement de 10 % déjà mesuré en 089 (`r_c05_densite`).
Pas de dispersion statistique lue (voir DESK A-06b : Giacomin 2022, Maris 2024).

## Cendres d'hélium (contrainte 62, τα/τE ; base 5)
ITER FDR 2000 ch. 4 p. 20 (citée dans `../093_cendres_he_puissance/sources_helium.md`) : ignition stationnaire à
τHe*/τE = 4. Valeur retenue : 4. Le côté défavorable (7, 10) est déjà mesuré en 093-094.

## Sans écart publié lu
- q95 minimal : Auclair et al. p. 13 utilisent « safety factor limit (q95 ≥ 3) » comme la base ; aucune source lue
  ne donne une incertitude. Pas de configuration (prix pour 10 % : 089).
- Durée de palier : 2 h est un choix de mission (Auclair et al., résumé : « tplateau = 2 h »), pas une limite
  physique. Pas de configuration.

## Domaines refusés pendant cette lecture
infoscience.epfl.ch (résolution DNS), mediatum.ub.tum.de, publikationen.bibliothek.kit.edu, core.ac.uk (403 du
proxy), pure.mpg.de (403 du serveur), scipub.euro-fusion.org (503).
