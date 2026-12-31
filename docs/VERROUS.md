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
| 3 | **Cycle du tritium** : taux de régénération (TBR) > 1, inventaire de démarrage | ★★★ | Stock civil mondial ~20 kg, décroissance ~12 ans ; modèles de cycle encore peu prédictifs | OpenMC (neutronique), FESTIM (transport d'isotopes de l'hydrogène dans les matériaux, code ouvert, Apache-2.0 ([LICENSE du dépôt](https://raw.githubusercontent.com/festim-dev/FESTIM/main/LICENSE), relu le 2026-12-08) : [OSTI](https://www.osti.gov/pages/biblio/2333073-festim-open-source-code-hydrogen-transport-simulations) ; v2.0 : [arXiv 2509.24760](https://arxiv.org/pdf/2509.24760)) | **4** | TBR calculé par OpenMC, reproduction de valeurs publiées |
| 4 | **Prédiction des disruptions et événements plasma** | ★★★ (protection des machines) | Benchmark ouvert TokaMark sur les données FAIR-MAST (11 573 tirs) | TokaMark, FAIR-MAST | **4** | Métriques du benchmark |
| 5 | **Scénarios et transport tokamak** (montée en Q, marge L–H de SPARC) | ★★ | TORAX utilisé par CFS ; marge L–H de SPARC jugée faible (26 MW prédits pour 25 MW) | TORAX (JAX) | **3** | Reproduction de cas publiés, contraintes physiques ; le modèle reste un modèle |
| 6 | **Modèles système et économie de centrale** (gain à la prise, coût) | ★★ | Codes système publics : PROCESS de l'UKAEA est ouvert, licence MIT ([LICENSE.txt de la v3.4.2](https://raw.githubusercontent.com/ukaea/PROCESS/v3.4.2/LICENSE.txt) et `license = "MIT"` dans [pyproject.toml](https://raw.githubusercontent.com/ukaea/PROCESS/v3.4.2/pyproject.toml), relus le 2026-12-08) ([dépôt](https://github.com/ukaea/PROCESS)) | PROCESS | **3** | Reproduction de points de conception publiés |
| 7 | **Évacuation de puissance (divertor)** | ★★★ | WEST et EAST valident le tungstène sur des impulsions longues | BOUT++/Hermes-3 (code ouvert, GPL-3, simulations 1D de divertor : [Dudson et al., CPC 2023](https://arxiv.org/abs/2303.12131) ; [dépôt](https://github.com/bendudson/hermes-3)) | **2** | Calcul lourd, validation contre l'expérience |
| 8 | **Matériaux sous neutrons de 14 MeV** | ★★★ (préoccupation n°1 des industriels, 57 %) | Aucune source de neutrons représentative avant IFMIF-DONES (2034) | Bases de données, potentiels interatomiques | **2** | Peu de juges objectifs hors expérience |
| 9 | **Aimants HTS** (fabrication, quench, approvisionnement en ruban) | ★★ | SPARC installe ses 18 bobines TF ; Proxima construit une usine d'aimants | Codes de quench isolés | **1-2** | — |
| 10 | **Drivers et cibles pour l'inertiel** | ★★ | Codes de conception non publics ; agents IA déjà utilisés en interne au LLNL | — | **1** | — |

## Lecture

- Ce tableau est **qualitatif** et rédigé à la main. La piste A (tokamak numérique) doit le
  remplacer progressivement par une carte **issue de la simulation** : les contraintes qui
  saturent dans les campagnes PROCESS, puis leur « prix » (unité A-06 : combien on gagne si on
  relâche chaque limite de 10 %). Les désaccords entre les deux tableaux sont intéressants en soi.
- Premier signal (campagne 001, provisoire) : dans un grand tokamak de 400 à 700 MWe, les
  limites des **aimants TF**, la **limite de densité** et les **hypothèses de confinement et de
  stabilité** (H = 1,2 et q95 = 3 en butée) dimensionnent la machine. Cela recoupe les verrous
  « aimants HTS » (9) et « scénarios et transport » (5).
- **Prix chiffré (A-06, campagne 089, 2026-12-31 ; valeurs provisoires)** : sur la machine de 400 MWe,
  relâcher de 10 % le confinement, la densité ou q95 réduit R0 de 3,8 %, 2,4 % et 1,5 % (coût −5,3 %, −4,5 %,
  −4,0 %) ; le divertor −1,2 % ; chaque limite de la bobine TF au plus −0,6 %, toutes ensemble −1,2 %. Le verrou 5
  domine donc ; les aimants (9) saturent mais chacun pèse peu (plusieurs limites se relaient). Tableau, accords et
  désaccords : [`pistes/tokamak/fiches/prix_des_verrous.md`](../pistes/tokamak/fiches/prix_des_verrous.md).
- **Piste B (secondaire) : ConStellaration (verrou 1).** Le juge est déjà branché.
- **À ne pas viser directement** : matériaux, aimants (fabrication), inertiel. La simulation
  permet de mesurer *combien ils coûtent* à la conception d'une machine, pas de les résoudre.
