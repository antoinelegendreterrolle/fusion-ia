# Fiche verrou : le tritium (unité V-03)

> Statut : **A RELIRE** (écrite le 2026-12-16 ; à relire par une autre exécution, règle 7).
> Rôle : préparer A-20 (TBR calculé sur la géométrie PROCESS). Ce verrou est classé n° 3
> (★★★) dans `docs/VERROUS.md`.
> Avertissement de méthode : les chiffres tirés de Abdou 2021 et de Meschini 2023 ont été lus
> sur iopscience.iop.org par un outil de lecture qui résume la page (citations courtes
> rapportées entre guillemets) ; le PDF complet n'a pas été ouvert (iris.polito.it et
> ui.adsabs.harvard.edu bloqués, voir `docs/domaines_a_autoriser.md`). Les chiffres tirés
> d'arXiv ont été lus dans le texte intégral (`pdftotext`).

## 1. Le problème en trois nombres

1. **Consommation.** Une réaction D-T consomme un triton et libère 17,59 MeV : un réacteur
   brûle **56,1 kg de tritium par an et par GW de fusion** à pleine puissance (ARC, 525 MW :
   29,4 kg/an ; 3 GW : 168 kg/an). Calcul : `docs/fiches/calcul_consommation_tritium.py`,
   sortie `calcul_consommation_tritium.txt` (masses atomiques AME2020 recopiées de mémoire
   **[à vérifier]** ; le résultat ne dépend que de leur 4e décimale).
2. **Stock disponible.** Le stock civil mondial est d'environ **20 kg** ([NEI Magazine,
   4/3/2026](https://www.neimagazine.com/?p=102752), relu en V-02), avec une décroissance de
   12,3 ans de demi-vie **[à vérifier]**. Un seul réacteur de 1 GW brûle donc en 4 mois tout
   le stock mondial : il doit produire son propre tritium.
3. **Régénération.** Le tritium est produit dans une couverture lithiée
   (⁶Li(n,t)⁴He exothermique, ⁷Li(n,t+n)⁴He endothermique ; un multiplicateur Be ou Pb
   compense les fuites de neutrons). Le **TBR** (tritium breeding ratio) est le nombre de
   tritons produits par triton brûlé. Il doit dépasser 1 d'une marge qui couvre les pertes,
   la décroissance, le stock immobilisé dans l'usine et le doublement du stock pour démarrer
   la machine suivante : c'est le **TBR requis** (TBR_r), à comparer au **TBR atteignable**
   calculé par neutronique.

## 2. TBR requis et inventaire de démarrage : ce que disent les modèles de cycle

| Source | Machine | Hypothèses principales | TBR requis | Inventaire de démarrage |
|---|---|---|---|---|
| Abdou et al. 2021, [Nucl. Fusion 61 013001](https://iopscience.iop.org/article/10.1088/1741-4326/abbf35) (résumé) | réacteur 3 GW | hypothèses de traitement non relues (le résumé exige « 1–4 h » de traitement pour l'autosuffisance) | non chiffré dans le résumé | « ∼11 kg » |
| idem | installation de 100 MW | — | — | « as small as 1 kg » |
| idem | ITER | combustible 50-50 | — | fraction de combustion « ∼0.36% » ; « 1.8–3.6% » avec injection sélective T au cœur, D au bord |
| idem, conditions d'autosuffisance | — | « AF > 50% and η_f f_b > 2% » (AF : disponibilité ; η_f f_b : efficacité d'alimentation × fraction brûlée) | — | — |
| Meschini et al. 2023, [Nucl. Fusion 63 126005](https://iopscience.iop.org/article/10.1088/1741-4326/acf3fc), introduction | EU-DEMO | η_f ≈ 25 %, fraction brûlée 0,36 % | **1,82**, « far above its maximum achievable TBR » | — |
| idem, tableau 6 | ARC (525 MW, R0 3,3 m) | disponibilité 70 % (90 % en scénario avancé), traitement 4 h (1-12 h), doublement 2 ans (1 an ambitieux), TBE 0,5-3 % | ≈ 1,01-1,11 | ≈ 0,30-1,14 kg |
| idem, tableau 8 | STEP-EBB (3300 MW) | disponibilité 90 %, traitement 1-4 h, TBE 2 % ou 10 % | ≈ 1,01-1,07 | 2,2 à 7,5 kg |
| Meschini et Moscheni 2026, [arXiv 2606.28043](https://arxiv.org/abs/2606.28043) § 6 (texte intégral) | ARC-class, Pfus 525 MW, doublement 2 ans | injection de gaz (puff) contenant du tritium, Γ_puff,T ≈ 4×10²² at/s, f_DIR = 0,3 | 1,065 → 1,2 | ∼1 kg → ∼4 kg |
| MANTA 2024, [arXiv 2405.20243](https://arxiv.org/abs/2405.20243) § neutronique (texte intégral) | MANTA (R0 4,55 m, B0 11 T) | modèle de cycle de Meschini | **1,02** (minimum absolu) ; 1,10 supposé par prudence | 440 g |

Lecture (provisoire, à relire) :
- **Le TBR requis n'est pas une constante** : il va de ≈ 1,01 à 1,82 selon la fraction de
  tritium brûlée par passage (TBE), la disponibilité et le temps de traitement. Le paramètre
  qui domine est la **fraction brûlée** : 0,36 % (ITER, combustible 50-50) mène au 1,82 de
  DEMO ; 0,5-1 % ramène le TBR requis sous 1,2 pour ARC et STEP (résumé de Meschini 2023).
- **L'inventaire de démarrage croît linéairement avec la puissance de fusion** (Abdou 2021) :
  ~1 kg pour 100 MW, ~11 kg pour 3 GW. Les machines compactes de 0,5 GW en demandent
  0,3-1,1 kg (ARC, tableau 6 de Meschini 2023) : c'est l'un des arguments des petites
  machines. Une flotte de réacteurs de 3 GW à 11 kg chacun dépasserait le stock mondial (20 kg)
  dès la deuxième machine.
- **Un point neuf (2026)** : l'injection de gaz au bord pour détacher le divertor contient du
  tritium et serait d'un ordre de grandeur supérieure à l'alimentation du cœur (Meschini et
  Moscheni 2026) ; dans le cas pessimiste, TBR requis jusqu'à 1,2 et inventaire de démarrage
  quadruplé. Ce lien plasma ↔ cycle du combustible touche directement la piste A : la
  contrainte de divertor (PsepBt/qAR) que la cartographie A-05 trouve saturée se paie en
  injection de gaz, donc en tritium.

## 3. TBR atteignable : cas publiés

| Cas | Couverture | TBR publié | Code |
|---|---|---|---|
| ARC (Sorbom et al. 2015, [arXiv 1409.3540](https://arxiv.org/abs/1409.3540), tableau 1 et § 5.3) | FLiBe en immersion, Li enrichi à 90 % de ⁶Li, multiplicateur Be non structurel | **1,1** (objectif ≥ 1,1, marge pour un modèle 2D et les bibliothèques) | MCNP, modèle axisymétrique |
| MANTA (2024, [arXiv 2405.20243](https://arxiv.org/abs/2405.20243), tableau 1 et § neutronique) | FLiBe en réservoir, boucliers WC et B4C | **1,15**, Mf 1,11 | OpenMC |
| BABY (Delaporte-Mathurin et al. 2024, [arXiv 2412.02721](https://arxiv.org/abs/2412.02721), éq. 4 et fig. 3c) | 100 mL de sel ClLiF, deux générateurs de 14 MeV | **mesuré 3,57×10⁻⁴** (1,17×10¹⁰ T / 3,35×10¹³ n) contre **8,33×10⁻⁴ calculé** : écart ×2,3 | OpenMC 0.14.0, FENDL-3.1d |

Lecture :
- ARC : TBR « extrêmement sensible » à la matière entre plasma et couverture ; un premier mur
  de 1 cm de W augmente le TBR (multiplication (n,2n)), l'Inconel et le CFC le diminuent
  (fig. 30). Le double mur avec canal de FLiBe a été nécessaire pour passer 1,1.
- BABY est la **seule mesure directe** de TBR avec des neutrons de 14 MeV dans un sel fondu
  trouvée ici : le calcul surestime la mesure d'un facteur 2,3, attribué par les auteurs à
  des pertes par perméation à travers le creuset (hypothèse à tester dans la suite LIBRA).
  Ce n'est pas un désaccord sur la neutronique établi, mais un rappel que le tritium produit
  n'est pas forcément du tritium récupéré.

## 4. Modèles et codes ouverts

| Outil | Rôle | Statut d'accès depuis ce dépôt |
|---|---|---|
| OpenMC | transport des neutrons, TBR | **pas de paquet `openmc` sur PyPI** (`https://pypi.org/pypi/openmc/json` → 404 le 2026-12-16, alors que `requests` → 200) ; distribué par conda-forge (`environment.yml` de BABY), domaine api.anaconda.org refusé par le proxy. A-20 devra trouver une autre installation (conda, binaire, construction depuis les sources) ou passer BLOQUE |
| FESTIM | transport des isotopes de l'hydrogène dans les matériaux (Apache-2.0) | voir `docs/VERROUS.md` ; application récente : « Multiphysics tritium transport modelling of the ARC breeding blanket with FESTIM », [arXiv 2608.05398](https://arxiv.org/abs/2608.05398) |
| Modèles de cycle du combustible (Abdou ; Meschini en MATLAB Simulink) | TBR requis, inventaires, doublement | Simulink n'est pas ouvert ; un modèle à compartiments équivalent serait à réécrire en Python (théorie vérifiable) |
| Données et scripts de BABY | reproduction du TBR calculé | [README](https://raw.githubusercontent.com/LIBRA-project/BABY-paper/main/README.md) lisible ; github.com (pages web) refusé par le proxy pour ce dépôt tiers |
| PROCESS v3.4.2 | ne calcule pas le TBR dans nos bases : aucune variable `tbr` dans `resultats.jsonl` (vérifié sur la campagne 035) ; couverture de 0,7 m (intérieur) et 1,0 m (extérieur) dans `references/large_tokamak_rr10_IN.DAT` | — |

## 5. Cas de référence reproductibles (pour A-20)

1. **BABY** (le plus reproductible) : géométrie et matériaux en données supplémentaires,
   source caractérisée, OpenMC 0.14.0 + FENDL-3.1d. Cible : TBR calculé 8,33×10⁻⁴ (ClLiF).
   C'est un test d'installation d'OpenMC et des bibliothèques plutôt qu'un test de
   couverture.
2. **ARC** : TBR 1,1 avec FLiBe à 90 % de ⁶Li, premier mur 1 cm W + 1 cm Inconel 718, divertor
   modélisé par 8 cm de W sur 17 % de la surface inférieure (§ 5.1), géométrie de la fig. 27.
   Moins complet (dimensions à lire sur les figures), mais même famille de machine que SPARC.
3. **MANTA** : TBR 1,15 ; tableau 6 de l'article (matériaux, densités, épaisseurs radiales,
   volumes) : cas OpenMC le plus proche d'un modèle de centrale entièrement décrit.

## 6. Ce que cela change pour le projet

- La cartographie 0D (A-05) ne contraint pas le tritium : PROCESS y fixe l'épaisseur de
  couverture sans calculer de TBR. Une centrale « faisable » au sens de PROCESS peut donc
  ne pas l'être au sens du tritium. A-20 mesurera l'écart sur un point.
- Les verrous plasma de la piste A (divertor, densité, piédestal) se traduisent en tritium
  par la fraction brûlée et l'injection de gaz ; c'est le lien quantitatif à établir.

## Questions ouvertes (nouvelles unités proposées)
- Écrire un modèle de cycle à compartiments en Python et reproduire un résultat publié
  (tableau 6 de Meschini 2023 pour ARC) : unité théorie.
- Installer OpenMC sans PyPI (A-20, première étape).
