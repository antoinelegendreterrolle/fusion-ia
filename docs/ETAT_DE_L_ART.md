# État de l'art de la fusion — fin novembre 2026

> Synthèse préliminaire rédigée le 29/11/2026. Chaque chiffre renvoie à une source
> (liste complète dans [SOURCES.md](SOURCES.md)). Une mention d'incertitude signalerait un
> élément issu de connaissances générales et non recoupé ; la relecture V-01 (2026-12-04) a
> sourcé ou corrigé toutes les mentions de ce type (relecture par une autre exécution requise).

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
   (record), 14,24 Md$ depuis 2021, 56 entreprises recensées.
5. **Les verrous restants sont surtout technologiques, pas plasma** : les entreprises
   citent comme préoccupations de long terme les matériaux résistants aux neutrons (57 %),
   le rendement énergétique global (52 %) et l'autosuffisance en tritium (52 %).

## 2. Où en sont les grandes filières

### 2.1 Confinement inertiel (lasers)

- **NIF (LLNL, États-Unis)** : record de 8,6 MJ pour 2,08 MJ laser, gain cible 4,13
  (7 avril 2025) ; 10 ignitions atteintes au 1er octobre 2025. Le gain record vient d'un
  dopage tungstène à profil progressif de la coquille (PRL acceptée en octobre 2026).
- Prochaine étape : l'*Enhanced/Extended Yield Capability* porte l'énergie laser de 2,2 à
  2,6 MJ. LLNL signale aussi une gestion de l'endommagement optique qui limite
  temporairement l'énergie laser.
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
| **ITER** (France) | Assemblage ; 6 des 9 modules de secteur installés (août 2026) | Q = 10 (500 MW, 400 s). Recherche en 2034, DT en 2039 |
| **SPARC** (CFS, États-Unis) | ~80 % construit (13/11/2026), démarrage en 2027 | Première machine magnétique à Q > 1, aimants HTS |
| **BEST** (Chine, Hefei) | Assemblage à plus de la moitié, achèvement fin 2027 | Plasma DT en combustion, Q = 1 à 5, 20 à 200 MW de fusion |
| **EAST** (Chine) | Opérationnel | Mode H stationnaire de 1066 s (2025) |
| **WEST** (CEA, France) | Opérationnel | Plasma de 1337 s avec divertor tungstène de grade ITER (2025) |
| **JET** (UK) | Arrêté fin 2023 | Record d'énergie de fusion : 69 MJ sur 5 s (expériences DT d'août à octobre 2023, annoncé le 9/2/2024 ; record précédent 59 MJ en 2021) ([World Nuclear News](https://world-nuclear-news.org/Articles/New-world-record-set-in-JET-s-final-fusion-experim)) |

Points scientifiques récents :
- **Transition L–H** : des simulations EPFL du premier principe (2026) reproduisent la
  transition vers le confinement amélioré (mode H) et en tirent des lois d'échelle. Pour
  SPARC, la puissance minimale prédite (26 MW) est très proche de la puissance de chauffage
  prévue (25 MW), ce qui laisse peu de marge.
- **Simulation et IA** : Google DeepMind et CFS collaborent sur TORAX, un simulateur de
  transport open source et différentiable (JAX), pour explorer des millions de scénarios de
  décharge SPARC avant le démarrage.

### 2.3 Stellarators

- **Wendelstein 7-X** (IPP, Allemagne) : record mondial du triple produit pour les plasmas
  longs, sur 43 s (mai 2025). Objectif suivant : des impulsions de 30 minutes.
- **Proxima Fusion** (Allemagne) : 411 M€ levés en juillet 2026 pour construire **Alpha**,
  un démonstrateur Q > 1 à Garching (exploitation prévue vers 2031), puis la centrale
  **Stellaris** à Gundremmingen (fin des années 2030).
- **Type One Energy** (États-Unis) : plateforme Infinity One (construction 2026,
  exploitation 2029), puis Infinity Two.
- **Théorie** : en septembre 2026, M. Landreman a publié des solutions analytiques exactes
  d'équilibres MHD 3D sans symétrie continue, contre-exemples à la conjecture de Grad
  (1967). Google DeepMind les a généralisées en octobre 2026 avec des solutions sans
  symétrie stellarator. Ce sont des résultats **vérifiables par calcul formel**.

### 2.4 Concepts alternatifs

- **Helion** (FRC pulsé, conversion directe en électricité) : Polaris a mesuré de la
  fusion D-T et atteint 150 M°C (février 2026). Contrat avec Microsoft : Orion doit être
  « raccordé au réseau et démarrer » fin 2028. Helion a retiré de son site la prédiction
  d'électricité en 2028 et ramené l'objectif de Polaris de « électricité nette » à
  « démontrer de l'électricité issue de la fusion ».
- **Autres acteurs privés majeurs** : TAE Technologies et General Fusion (introduits au
  Nasdaq en 2026), Tokamak Energy (partenaire aimants du programme britannique STEP),
  First Light Fusion, Inertia Enterprises (450 M$ en février 2026).

### Veille de décembre 2026 (V-07, 2026-12-01 ; sources secondaires, relecture requise)

Faits issus d'une recherche web, puis relus le 2026-12-04 par lecture directe des pages ANS (Nuclear Newswire) :
- IAEA : quatrième édition du *World Fusion Outlook* (128 pages), disponible lors de la 3e réunion du
  World Fusion Energy Group à Vienne le 12 novembre 2026 (article ANS du 13 novembre : correction de la
  date « 13 novembre » de la première version, qui était celle de l'article). Chiffres : installations
  (en service, en construction ou prévues) 134 en 2022 → 174 en 2026 ; 4,5 Md$ de financement nouveau
  de juillet 2025 à juillet 2026 ; environ 22 Md$ de capital privé engagé
  ([ANS](https://www.ans.org/news/article-8577/iaea-publishes-2026-world-fusion-outlook/)).
- DOE : 8,5 M$ pour 28 projets INFUSE (exercice 2026) ([DOE](https://www.energy.gov/node/4861034)).
- Thea Energy et le MIT : test d'aimants de stellarator au PSFC (6 novembre) ; UK : STEP lance ses
  premiers grands achats (jusqu'à 115 M£ de contrats de deux ans sur cinq domaines : couverture
  fertile, cycle du combustible, contrôle-commande, installations d'essai, ingénierie système) ; First Light
  Fusion collabore avec le Central Laser Facility sur la physique de l'allumage rapide (article ANS du
  12 novembre : [ANS](https://www.ans.org/news/article-8575/step-begins-major-procurements-first-light-collaborates-with-uk-laser-facility/)).
- Allemagne : programme « Milestone » de l'agence SPRIND pour le compte du BMFTR, 500 M€ jusqu'en 2029
  (jusqu'à 2,5 Md€ ensuite), paiements par jalons, dernier jalon = rapport de conception technique
  d'une centrale de démonstration (14 octobre 2026 : [ANS](https://www.ans.org/news/2026-10-14/article-8485/germany-launches-its-own-fusion-milestone-program/)).
- General Fusion : résultats du T3 2026 publiés ([MENAFN](https://menafn.com/1111971799/General-Fusion-Reports-Third-Quarter-2026-Results)).
- Rien trouvé de nouveau ce mois-ci sur SPARC, ITER, NIF, Helion : les chiffres du tableau ci-dessus restent ceux de fin novembre.

## 3. Politiques publiques

- **États-Unis** : feuille de route Fusion S&T du DOE (octobre 2025, version finale juin
  2026), stratégie « Build–Innovate–Grow » visant des centrales pilotes au milieu des
  années 2030. Elle met l'accent sur l'infrastructure (matériaux, technologies),
  le calcul haute performance et l'IA. Création d'un Office of Fusion en novembre 2025.
- **Union européenne** : première stratégie fusion de l'UE attendue en 2026.
  Programme Euratom 2026-2027 de 330 M€ (fusion et nucléaire). EUROfusion est
  recentré sur les technologies de faible maturité.
- **Matériaux** : IFMIF-DONES (Grenade, Espagne), seule installation prévue pour
  produire un flux de neutrons représentatif de la fusion, doit être opérationnelle en 2034.

## 4. Calendrier des prochains jalons

| Date | Jalon | Pourquoi c'est important |
|---|---|---|
| 2027 | Démarrage de SPARC, puis campagne Q > 1 | Premier Q > 1 magnétique, validation des aimants HTS |
| fin 2027 | Achèvement de BEST, puis opérations DT | Combustion DT, Q jusqu'à 5, cycle tritium en réel |
| 2025-2027 | NIF à 2,6 MJ | Gains cibles plus élevés |
| fin 2028 | Helion Orion raccordé (contrat Microsoft) | Premier test commercial (échéance incertaine) |
| ~2031 | Proxima Alpha | Q > 1 en stellarator, fonctionnement continu |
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
