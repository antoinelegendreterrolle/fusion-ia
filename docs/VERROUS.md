# Cartographie des verrous

> Version préliminaire du 29/11/2026. Elle sera affinée par les unités `V-*` du DESK.

## Comment lire ce tableau

- **Criticité** : à quel point ce verrou bloque une centrale (★ à ★★★).
- **Attaquabilité** (1 à 5) : peut-on avancer avec des abonnements IA, un VPS et des
  outils ouverts ? 5 = benchmark public avec juge automatique, 1 = il faut une machine ou
  une installation expérimentale.
- **Juge** : ce qui dit objectivement si un résultat est bon, sans faire confiance au modèle.

## Tableau

| # | Verrou | Criticité | Où on en est | Outils ouverts | Attaquabilité | Juge automatique possible |
|---|---|---|---|---|---|---|
| 1 | **Optimisation de stellarators** (forme du plasma, bobines simples, QI, stabilité MHD) | ★★ | Domaine très actif ; benchmark public ConStellaration avec leaderboard | constellaration, VMEC++, SIMSOPT, DESC | **5** | Score officiel `constellaration==0.2.6` |
| 2 | **Équilibres MHD 3D analytiques** (après les contre-exemples à Grad de 2026) | ★ (fondamental, utile pour valider les codes) | Nouveaux résultats en sept. et oct. 2026, dont un avec Google DeepMind | sympy, numpy | **4** | Résidu symbolique de (∇×B)×B − ∇p = 0 et ∇·B = 0, surfaces emboîtées vérifiées numériquement |
| 3 | **Cycle du tritium** : taux de régénération (TBR) > 1, inventaire de démarrage | ★★★ | Stock civil mondial ~20 kg, décroissance ~12 ans ; modèles de cycle encore peu prédictifs | OpenMC (neutronique), modèles 0D de cycle **[à vérifier : FESTIM]** | **4** | TBR calculé par OpenMC, reproduction de valeurs publiées |
| 4 | **Prédiction des disruptions et événements plasma** | ★★★ (protection des machines) | Benchmark ouvert TokaMark sur les données FAIR-MAST (11 573 tirs) | TokaMark, FAIR-MAST | **4** | Métriques du benchmark |
| 5 | **Scénarios et transport tokamak** (montée en Q, marge L–H de SPARC) | ★★ | TORAX utilisé par CFS ; marge L–H de SPARC jugée faible (26 MW prédits pour 25 MW) | TORAX (JAX) | **3** | Reproduction de cas publiés, contraintes physiques ; le modèle reste un modèle |
| 6 | **Modèles système et économie de centrale** (gain à la prise, coût) | ★★ | Codes système publics **[à vérifier : PROCESS de l'UKAEA est open source]** | PROCESS | **3** | Reproduction de points de conception publiés |
| 7 | **Évacuation de puissance (divertor)** | ★★★ | WEST et EAST valident le tungstène sur des impulsions longues | BOUT++/Hermes-3 **[à vérifier]** | **2** | Calcul lourd, validation contre l'expérience |
| 8 | **Matériaux sous neutrons de 14 MeV** | ★★★ (préoccupation n°1 des industriels, 57 %) | Aucune source de neutrons représentative avant IFMIF-DONES (2034) | Bases de données, potentiels interatomiques | **2** | Peu de juges objectifs hors expérience |
| 9 | **Aimants HTS** (fabrication, quench, approvisionnement en ruban) | ★★ | SPARC installe ses 18 bobines TF ; Proxima construit une usine d'aimants | Codes de quench isolés | **1-2** | — |
| 10 | **Drivers et cibles pour l'inertiel** | ★★ | Codes de conception non publics ; agents IA déjà utilisés en interne au LLNL | — | **1** | — |

## Lecture

- **Piste n°1 retenue : ConStellaration (verrou 1).** C'est le seul cas où le juge est le
  même que celui des chercheurs, et où l'on peut se comparer à un classement public.
  Le juge est déjà branché : `pistes/constellaration/evaluate.py` (environ 2 min par
  évaluation haute fidélité sur le serveur de travail).
- **Pistes candidates n°2** (à trancher après la phase 1) :
  - *Équilibres analytiques (verrou 2)* : c'est ce qui ressemble le plus à pequalnp,
    puisque le résultat est vérifiable par calcul formel. Le champ vient de s'ouvrir.
  - *TBR et inventaire de démarrage (verrou 3)* : le verrou le plus critique parmi
    ceux qui restent attaquables.
  - *TokaMark (verrou 4)* : un benchmark ML classique, très bien outillé.
- **À ne pas viser** : matériaux, aimants, inertiel. On peut les *comprendre* (veille),
  pas les faire avancer depuis un abonnement.
