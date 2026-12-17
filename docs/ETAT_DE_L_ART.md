# État de l'art de la fusion — fin novembre 2026

> Synthèse préliminaire rédigée le 29/11/2026. Chaque chiffre renvoie à une source
> (liste complète dans [SOURCES.md](SOURCES.md)). Une mention d'incertitude signalerait un
> élément issu de connaissances générales et non recoupé ; la relecture V-01 (2026-12-04) a
> sourcé ou corrigé toutes les mentions de ce type (relecture par une autre exécution requise).
>
> **Relu le 2026-12-14 (V-02, exécution différente de l'auteur)** : chaque source de
> [SOURCES.md](SOURCES.md) ouverte quand le domaine était accessible ; corrections listées dans
> `JOURNAL.md` (entrée du 2026-12-14) et dans la section « Relecture V-02 » de SOURCES.md.
> Les mentions *(non relu : domaine bloqué)* signalent les chiffres dont la source n'a pas pu
> être ouverte depuis la session.

## 1. Le résumé en cinq phrases

1. **La physique du gain est démontrée, mais seulement en confinement inertiel** : NIF
   obtient l'ignition de façon répétée, avec un record de 8,6 MJ produits pour 2,08 MJ
   laser sur la cible (gain cible 4,13, avril 2025). Aucune machine à confinement
   magnétique n'a encore dépassé Q = 1.
2. **2027 est l'année charnière du confinement magnétique** : SPARC (CFS, ~80 % construit
   mi-novembre 2026) doit démarrer en 2027 et viser Q > 1 ; BEST (Chine) doit être achevé
   fin 2027 et vise Q = 1 à 5 en deutérium-tritium.
3. **ITER n'est plus le chemin critique** : démarrage de la recherche en 2034, énergie
   magnétique pleine en 2036, deutérium-tritium en 2039 (baseline 2024).
4. **L'argent privé domine** : 4,48 Md$ levés sur les 12 mois jusqu'à juillet 2026
   (record), 14,24 Md$ depuis 2021, 56 entreprises recensées
   ([World Nuclear News, 14/7/2026](https://world-nuclear-news.org/articles/fusion-industry-raised-usd45-billion-over-past-year-report-says)).
5. **Les verrous restants sont surtout technologiques, pas plasma** : les entreprises
   citent comme préoccupations de long terme les matériaux résistants aux neutrons (57 %),
   le rendement énergétique global (52 %) et l'autosuffisance en tritium (52 %) (rapport FIA 2026 ;
   les trois préoccupations sont confirmées par World Nuclear News, les pourcentages seulement
   par un extrait de recherche de power-eng.com, *non relu : domaine bloqué*).

## 2. Où en sont les grandes filières

### 2.1 Confinement inertiel (lasers)

- **NIF (LLNL, États-Unis)** : record de 8,6 MJ pour 2,08 MJ laser, gain cible 4,13
  (7 avril 2025, [rapport annuel LLNL 2025](https://annual.llnl.gov/sites/annual/files/2026-02/llnlannual25-3-national-ignition-facility.pdf)) ;
  **12 ignitions** au 18 octobre 2026 (10e le 1/10/2025 : 3,5 MJ ; 11e le 20/6/2026 : 7,9 MJ ;
  12e le 18/10/2026 : 2,2 MJ ; [LLNL, Achieving Fusion Ignition](https://lmf.llnl.gov/science/pursuit-of-ignition)).
  Le gain record vient d'un
  dopage tungstène à profil progressif de la coquille (PRL acceptée en octobre 2026 ;
  *non relu : journals.aps.org renvoie 403*).
- Prochaine étape : l'*Enhanced/Extended Yield Capability* porte l'énergie laser de 2,2 à
  2,6 MJ, ce qui rendrait possibles des rendements de plus de 30 MJ. LLNL signale aussi
  l'usure de modules optiques : par précaution, l'énergie maximale des tirs a été abaissée de
  2,2 à 1,9 MJ pendant leur remise en état (exercice 2026) ([rapport annuel LLNL 2025](https://annual.llnl.gov/sites/annual/files/2026-02/llnlannual25-3-national-ignition-facility.pdf)).
- **Limite fondamentale** : le gain mesuré est un gain *cible*. Le gain « à la prise » reste
  très inférieur à 1, car les lasers de NIF ont un rendement de l'ordre du pourcent : pour le tir d'ignition, NIF a
  « tiré environ 300 à 400 mégajoules du réseau électrique »
  ([LLNL, J.-M. Di Nicola](https://lmf.llnl.gov/news/iaea-webinar-explores-nifs-ignition-energy-gain-breakthroughs)),
  et, avec des lampes flash, l'installation exige 100 fois plus d'énergie du réseau que
  d'énergie laser livrée à la cible ([LLNL, S&TR mars 2026](https://str.llnl.gov/str-march-2026/pursuit-higher-power)). Une centrale inertielle demanderait des
  lasers efficaces, des tirs à plusieurs Hz et des cibles bon marché.

### 2.2 Tokamaks

| Machine | Statut fin 2026 | Ce qu'elle doit démontrer |
|---|---|---|
| **ITER** (France) | Assemblage ; 6e des 9 modules de secteur posé le 28/7/2026 ([ITER](https://www.iter.org/sites/default/files/media/2026-07/2026-07_pr_two-thirds-of-tokamak-core-in-place_0.pdf)), 7e posé depuis ([NEI, 1/12/2026](https://www.neimagazine.com/news/iter-installs-seventh-tokamak-module/)) | Q = 10 (500 MW, 400 s). Recherche en 2034, DD en 2035, énergie magnétique pleine en 2036, DT en 2039 ([ITER, baseline 2024](https://iter.org/sites/default/files/media/2024-07/baseline_press_conference_summary_july-2024_b.pdf)) |
| **SPARC** (CFS, États-Unis) | « presque 80 % » construit (5/8/2026, [blog CFS](https://blog.cfs.energy/sparc-progress-doe-milestone-approvals-reflect-cfs-power-plant-maturity/)), mise en service attendue « l'an prochain » (2/11/2026, [blog CFS](https://blog.cfs.energy/how-cfs-will-rev-up-our-sparc-tokamak-for-its-q1-fusion-moment/)) | Première machine magnétique à Q > 1, aimants HTS |
| **BEST** (Chine, Hefei) | Travaux « à plus de la moitié », achèvement fin 2027, démonstrations DT vers 2030 ([NEI, 6/10/2026](https://www.neimagazine.com/?p=107919)) | Plasma DT en combustion, Q = 1 à 5, 20 à 200 MW de fusion (IAEA, *non relu : 403*) |
| **EAST** (Chine) | Opérationnel | Mode H stationnaire de 1066 s (20/1/2025, [Physics World](https://www.physicsworld.com/a/chinas-experimental-advanced-superconducting-tokamak-smashes-fusion-confinement-record/)) |
| **WEST** (CEA, France) | Opérationnel | Plasma de 1337 s (12/2/2025), aidé par du tungstène dans des composants clés ([ANS](https://ans.org/news/article-6811/west-claims-latest-plasma-confinement-record)) |
| **JET** (UK) | Arrêté fin 2023 | Record d'énergie de fusion : 69 MJ sur 5 s (expériences DT d'août à octobre 2023, annoncé le 9/2/2024 ; record précédent 59 MJ en 2021) ([World Nuclear News](https://world-nuclear-news.org/Articles/New-world-record-set-in-JET-s-final-fusion-experim)) |

Points scientifiques récents :
- **Transition L–H** : des simulations EPFL du premier principe (2026) reproduisent la
  transition vers le confinement amélioré (mode H) et en tirent des lois d'échelle. Pour
  SPARC, la puissance minimale prédite (26 MW) est très proche de la puissance de chauffage
  prévue (25 MW), ce qui laisse peu de marge ([phys.org, 20/11/2026](https://phys.org/news/2026-11-theory-fusion-plasmas-state-energy.html) ;
  le résumé d'[arXiv 2605.00624](https://arxiv.org/abs/2605.00624) ne cite pas SPARC).
- **Simulation et IA** : Google DeepMind et CFS collaborent sur TORAX, un simulateur de
  transport open source et différentiable (JAX), pour explorer des millions de scénarios de
  décharge SPARC avant le démarrage (*non relu : deepmind.google bloqué*).

### 2.3 Stellarators

- **Wendelstein 7-X** (IPP, Allemagne) : record mondial du triple produit pour les plasmas
  longs, sur 43 s (22 mai 2025, [IPP](https://www.ipp.mpg.de/5532945/w7x)). Objectif suivant :
  des impulsions de 30 minutes ([IPP, 1/12/2025](https://www.ipp.mpg.de/5585948/10jahre_w7x)).
- **Proxima Fusion** (Allemagne) : 411 M€ levés (annonce du 7/7/2026) pour construire **Alpha**,
  un démonstrateur à gain net près de Munich (exploitation visée « au début des années 2030 »),
  puis la première centrale stellarator, avec RWE à Gundremmingen, « plus tard dans la décennie »
  ([Proxima](https://proximafusion.com/press-news/proxima-fusion-raises-eu411-million-to-build-europes-commercial-fusion-champion)).
  La date de 2031 et le site de Garching viennent d'une source secondaire non relue (neutronbytes.com bloqué).
- **Type One Energy** (États-Unis) : Infinity One à Bull Run (Tennessee), licence de l'État
  en septembre 2026, mise en service prévue en 2029 ; puis la centrale Infinity Two (350 à
  400 MWe selon les sources, démarrage visé vers 2034) ([ANS, 2/9/2026](https://www.ans.org/news/2026-09-02/article-8360/) ;
  [World Nuclear News](https://world-nuclear-news.org/articles/type-one-energy-initiates-licensing-of-fusion-power-plant)).
- **Théorie** : en septembre 2026, M. Landreman a publié des solutions analytiques exactes
  d'équilibres MHD 3D sans symétrie continue, contre-exemples à la conjecture de Grad
  (1967). Google DeepMind les a généralisées en octobre 2026 avec des solutions sans
  symétrie stellarator. Ce sont des résultats **vérifiables par calcul formel**.

### 2.4 Concepts alternatifs

- **Helion** (FRC pulsé, conversion directe en électricité) : Polaris a mesuré de la
  fusion D-T et atteint 150 M°C (annonce du 13/2/2026, [Helion](https://helionenergy.com/newsroom/helion-achieves-new-fusion-energy-milestones)).
  Orion, en construction depuis juillet 2025 à Malaga (Washington), doit fournir de
  l'électricité de fusion au réseau pour Microsoft (même source, sans date). L'échéance de fin
  2028 et le retrait par Helion de la prédiction d'électricité en 2028 viennent d'Axios
  (*non relu : axios.com bloqué*).
- **Autres acteurs privés majeurs** : General Fusion (cotée au Nasdaq sous « GFUZ » depuis
  juillet 2026, [General Fusion](https://generalfusion.com/post/general-fusion-becomes-first-publicly-listed-fusion-company/)) ;
  TAE Technologies (fusion avec Trump Media & Technology Group, déjà cotée au Nasdaq, annoncée
  le 18/12/2025 ; finalisation non confirmée à la relecture, [ANS](https://www.ans.org/news/2025-12-19/article-7632/)) ;
  Tokamak Energy (partenaire aimants du programme britannique STEP), First Light Fusion,
  Inertia Enterprises (450 M$ en février 2026, [ANS](https://www.ans.org/news/article-7765/fusion-roundup-helion-sets-temperature-record-inertia-raises-450m)).

### Veille de décembre 2026 (V-07, écrite le 2026-12-01, relue le 2026-12-17)

Faits issus d'une recherche web, puis relus le 2026-12-04 par lecture directe des pages ANS (Nuclear Newswire) :
- IAEA : quatrième édition du *World Fusion Outlook* (128 pages), disponible lors de la 3e réunion du
  World Fusion Energy Group à Vienne le 12 novembre 2026 (article ANS du 13 novembre : correction de la
  date « 13 novembre » de la première version, qui était celle de l'article). Chiffres : installations
  (en service, en construction ou prévues) 134 en 2022 → 174 en 2026 ; 4,5 Md$ de financement nouveau
  de juillet 2025 à juillet 2026 ; environ 22 Md$ de capital privé engagé
  ([ANS](https://www.ans.org/news/article-8577/iaea-publishes-2026-world-fusion-outlook/)).
- DOE : 8,5 M$ pour 28 projets INFUSE (exercice 2026 ; 17 menés par des laboratoires nationaux, 11 par des universités ; annonce du 2/11/2026) ([DOE](https://www.energy.gov/node/4861034)).
- Thea Energy et le MIT : *annonce* (6 novembre 2026) d'une collaboration pour tester au PSFC, à champ et
  force nominaux, une bobine encerclante du stellarator Eos (Eos visé en fonctionnement d'ici 2030) ;
  aucun résultat de test publié à cette date (*corrigé à la relecture du 2026-12-17 : la première version
  disait « test » et citait l'article STEP, qui n'en parle pas* ;
  [ANS](https://www.ans.org/news/article-8563/thea-energy-mit-collaborate-on-testing-stellarator-magnet-technology/)).
- UK : STEP lance ses
  premiers grands achats (jusqu'à 115 M£ de contrats de deux ans sur cinq domaines : couverture
  fertile, cycle du combustible, contrôle-commande, installations d'essai, ingénierie système) ; First Light
  Fusion collabore avec le Central Laser Facility sur la physique de l'allumage rapide (article ANS du
  12 novembre : [ANS](https://www.ans.org/news/article-8575/step-begins-major-procurements-first-light-collaborates-with-uk-laser-facility/)).
- Allemagne : programme « Milestone » de l'agence SPRIND pour le compte du BMFTR, 500 M€ jusqu'en 2029
  (jusqu'à 2,5 Md€ ensuite), paiements par jalons, dernier jalon = rapport de conception technique
  d'une centrale de démonstration (14 octobre 2026 : [ANS](https://www.ans.org/news/2026-10-14/article-8485/germany-launches-its-own-fusion-milestone-program/)).
- General Fusion : résultats du T3 2026 publiés le 16/11/2026 ([MENAFN](https://menafn.com/1111971799/General-Fusion-Reports-Third-Quarter-2026-Results)) ; *non relu : menafn.com, sec.gov et financialcontent.com bloqués depuis la session*. Selon les seuls résultats de recherche, LM26 aurait atteint 1 keV d'électrons par compression lente **[à vérifier]** ; ne pas citer avant relecture de la source primaire (dépôt 6-K sur sec.gov).
- Rien trouvé de nouveau ce mois-ci sur SPARC, ITER, NIF, Helion *(corrigé par V-02 le 2026-12-14 : la 12e ignition de NIF
  date du 18/10/2026 et le 7e module d'ITER a été annoncé le 1/12/2026 ; voir plus haut)*.
- *(Ajout V-02, 2026-12-14)* UE : la Commission a présenté la première stratégie fusion de l'UE, « European Union
  strategy for fusion energy leadership », visant une commercialisation d'ici 2034 et deux installations pilotes
  d'essai (magnétique et inertielle) ([World Nuclear News, 4/12/2026](https://www.world-nuclear-news.org/articles/eu-launches-fusion-energy-strategy)).

## 3. Politiques publiques

- **États-Unis** : feuille de route Fusion S&T du DOE (octobre 2025, version finale juin
  2026), stratégie « Build–Innovate–Grow » visant des centrales pilotes au milieu des
  années 2030 ([DOE, 16/10/2025](https://www.energy.gov/articles/energy-department-announces-fusion-science-and-technology-roadmap-accelerate-commercial) ;
  [DOE, 9/6/2026](https://www.energy.gov/articles/energy-department-releases-finalized-fusion-science-and-technology-roadmap-accelerate)).
  Elle met l'accent sur l'infrastructure (matériaux, technologies), le calcul haute
  performance et l'IA. Création d'un Office of Fusion lors de la réorganisation du DOE de
  novembre 2025 ([ANS](https://www.ans.org/news/2025-11-26/article-7582/the-doe-reorganizations-impact-on-nuclear/)).
- **Union européenne** : première stratégie fusion de l'UE présentée en décembre 2026
  (commercialisation visée d'ici 2034, deux installations pilotes d'essai ;
  [World Nuclear News, 4/12/2026](https://www.world-nuclear-news.org/articles/eu-launches-fusion-energy-strategy)).
  Programme de travail Euratom 2026-2027 de 330 M€, dont 222 M€ pour la fusion et 108 M€ pour
  la fission ([Commission européenne, 19/3/2026](https://cyprus.representation.ec.europa.eu/news/eu-invest-eu330-million-accelerate-fusion-energy-and-support-nuclear-technologies-and-skills-2026-03-19_en)).
  Le recentrage d'EUROfusion sur les technologies de faible maturité n'est pas dans cette
  source (*non relu : europa.eu bloqué*).
- **Matériaux** : IFMIF-DONES (Grenade, Espagne), seule installation prévue pour
  produire un flux de neutrons représentatif de la fusion, « pourrait être opérationnelle d'ici
  2034 » ([Fusion for Energy](https://fusionforenergy.europa.eu/news/dones-programme-collaboration-takes-shape/)).

## 4. Calendrier des prochains jalons

| Date | Jalon | Pourquoi c'est important |
|---|---|---|
| 2027 | Démarrage de SPARC, puis campagne Q > 1 (mode L à 12,2 T, ou mode H à 8-9 T) | Premier Q > 1 magnétique, validation des aimants HTS |
| fin 2027 | Achèvement de BEST, puis opérations DT | Combustion DT, Q jusqu'à 5, cycle tritium en réel |
| 2025-2027 | NIF à 2,6 MJ | Gains cibles plus élevés |
| fin 2028 | Helion Orion raccordé (contrat Microsoft) | Premier test commercial (échéance incertaine) |
| début des années 2030 | Proxima Alpha | Q > 1 en stellarator, fonctionnement continu |
| 2034 | ITER (début de la recherche) ; IFMIF-DONES | Grandes machines publiques ; premières données matériaux |
| 2039 | ITER deutérium-tritium | Q = 10 à grande échelle |

## 5. Ce que ça implique pour ce projet

Les jalons plasma de 2027-2031 se jouent dans des machines auxquelles on n'a pas accès.
Un projet personnel avec des IA peut contribuer là où **trois conditions** sont réunies :
le problème est **calculable**, il existe un **juge automatique** (benchmark, calcul
formel, reproduction d'un résultat publié), et les **outils sont ouverts**.
Voir [VERROUS.md](VERROUS.md) pour la cartographie. Démarche retenue : un **tokamak
numérique** par couches (codes ouverts PROCESS, TORAX, puis OpenMC…), validé d'abord sur des
machines publiées, puis exploré automatiquement pour voir quelles limites saturent.
