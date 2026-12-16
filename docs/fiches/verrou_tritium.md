# Fiche verrou : le tritium (unité V-03)

> Statut : **relue le 2026-12-16** par une exécution différente (V-03 VALIDE) ; 6 corrections,
> liste en fin de fiche (§ 7).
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
   sortie `calcul_consommation_tritium.txt`. Contrôle indépendant à la relecture avec les
   masses nucléaires CODATA de `scipy.constants` : Q = 17,5892 MeV et 56,07 kg/an/GW
   (`docs/fiches/verif_consommation_tritium_codata.py`, sortie `.txt`).
2. **Stock disponible.** Le stock civil mondial est d'environ **20 kg** ([NEI Magazine,
   4/3/2026](https://www.neimagazine.com/?p=102752), relu en V-02), qui décroît avec une
   demi-vie d'« environ 12 ans » (même source, relue le 2026-12-16). Un seul réacteur de 1 GW brûle donc en 4 mois tout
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
| Abdou et al. 2021, [Nucl. Fusion 61 013001](https://iopscience.iop.org/article/10.1088/1741-4326/abbf35) (résumé) | réacteur 3 GW | η_f f_b = 2 % et traitement de 4 h (résumé) | non chiffré dans le résumé | « ∼11 kg » |
| idem | installation de 100 MW | — | — | « as small as 1 kg » |
| idem | ITER | combustible 50-50 | — | fraction de combustion « ∼0.36% » ; « 1.8–3.6% » avec injection sélective T au cœur, D au bord |
| idem, conditions d'autosuffisance | — | « AF > 50% and η_f f_b > 2% » (AF : disponibilité ; η_f f_b : efficacité d'alimentation × fraction brûlée) | — | — |
| Meschini et al. 2023, [Nucl. Fusion 63 126005](https://iopscience.iop.org/article/10.1088/1741-4326/acf3fc), introduction | EU-DEMO | η_f ≈ 25 %, fraction brûlée 0,36 % | **1,82**, « far above its maximum achievable TBR » | — |
| idem, tableau 6 | ARC (525 MW, R0 3,3 m) | disponibilité 70 % (90 % en scénario avancé), traitement 4 h (1 h avancé), doublement 1 ou 2 ans, TBE 2 % (10 % avancé), f_DIR 0,3 | 1,012-1,113 | 0,30-1,14 kg |
| idem, tableau 8 | STEP-EBB (≈ 3,2-3,4 GW, tableau 7) | disponibilité 70 ou 90 %, traitement 1 ou 4 h, doublement 1 ou 2 ans, TBE 2 % ou 10 % | 1,012-1,065 | 2,2 à 7,5 kg |
| Meschini et Moscheni 2026, [arXiv 2606.28043](https://arxiv.org/abs/2606.28043) § 6.2 (texte intégral) | ARC-class, Pfus 525 MW, doublement 2 ans, disponibilité 0,9, TBE 2 % | injection de gaz (puff) D:T 50:50, borne basse Γ_puff,T ≈ 4×10²² at/s, f_DIR = 0,3 | 1,065 → 1,2 | ∼1 kg → ∼4 kg |
| MANTA 2024, [arXiv 2405.20243](https://arxiv.org/abs/2405.20243) § neutronique (texte intégral) | MANTA (R0 4,55 m, B0 11 T) | modèle de cycle de Meschini | **1,02** (minimum absolu) ; 1,10 supposé par prudence | 440 g |

Lecture (provisoire, à relire) :
- **Le TBR requis n'est pas une constante** : il va de ≈ 1,01 à 1,82 selon la fraction de
  tritium brûlée par passage (TBE), la disponibilité et le temps de traitement. Le paramètre
  qui domine est la **fraction brûlée** : 0,36 % (ITER, combustible 50-50) mène au 1,82 de
  DEMO ; le résumé de Meschini 2023 juge l'autosuffisance « achievable if the tritium burn
  efficiency (TBE) reaches 0.5%–1% », sous réserve d'une disponibilité > 70 %, d'un
  traitement < 4 h et d'un recyclage interne direct (DIR). Dans les tableaux 6 et 8, passer
  la TBE de 2 % à 10 % divise l'inventaire de démarrage par 3,4 (ARC, 1,14 → 0,33 kg).
- **L'inventaire de démarrage croît linéairement avec la puissance de fusion** (Abdou 2021) :
  ~1 kg pour 100 MW, ~11 kg pour 3 GW. Les machines compactes de 0,5 GW en demandent
  0,3-1,1 kg (ARC, tableau 6 de Meschini 2023) : c'est l'un des arguments des petites
  machines. Une flotte de réacteurs de 3 GW à 11 kg chacun dépasserait le stock mondial (20 kg)
  dès la deuxième machine.
- **Un point neuf (2026)** : l'injection de gaz au bord pour détacher le divertor contient du
  tritium, avec un débit 4 à 16 fois l'alimentation en tritium du cœur (Γpuff,T ≈ 4×10²² à
  1,5×10²³ at/s contre Γcore,T = 9,3×10²¹ at/s ; Meschini et Moscheni 2026, § 6.2). Avec
  peu de recyclage direct (f_DIR = 0,3), même la borne basse du débit fait passer le TBR
  requis de 1,065 à 1,2 et l'inventaire de démarrage de ∼1 à ∼4 kg ; avec f_DIR = 0,9, la
  borne basse est absorbée et la borne haute donne un TBR requis de 1,14 et un inventaire
  doublé. Ce lien plasma ↔ cycle du combustible touche directement la piste A : la
  contrainte de divertor (PsepBt/qAR) que la cartographie A-05 trouve saturée se paie en
  injection de gaz, donc en tritium.

## 3. TBR atteignable : cas publiés

| Cas | Couverture | TBR publié | Code |
|---|---|---|---|
| ARC (Sorbom et al. 2015, [arXiv 1409.3540](https://arxiv.org/abs/1409.3540), tableau 1 et § 5.3) | FLiBe en immersion, Li enrichi à 90 % de ⁶Li, multiplicateur Be non structurel | **1,1** (objectif ≥ 1,1, marge pour un modèle 2D et les bibliothèques) | MCNP, modèle axisymétrique |
| MANTA (2024, [arXiv 2405.20243](https://arxiv.org/abs/2405.20243), tableau 1 et § neutronique) | FLiBe en réservoir, boucliers WC et B4C | **1,15**, Mf 1,11 | OpenMC |
| BABY (Delaporte-Mathurin et al. 2024, [arXiv 2412.02721](https://arxiv.org/abs/2412.02721), éq. 4 et fig. 3b-c) | 100 mL de sel ClLiF, deux générateurs de 14 MeV | **mesuré 3,57×10⁻⁴** (1,17×10¹⁰ T / 3,35×10¹³ n) contre **4,71×10⁻⁴ calculé** : mesure 24 % sous le calcul (rapport 1,32). Fig. 3b, calculé à 100 mL : FLiBe 4,08×10⁻⁴, FLiNaK 2,28×10⁻⁴, PbLi 8,33×10⁻⁵ | OpenMC 0.14.0, FENDL-3.1d |

Lecture :
- ARC : TBR « extrêmement sensible » à la matière entre plasma et couverture ; un premier mur
  de 1 cm de W augmente le TBR (multiplication (n,2n)), l'Inconel et le CFC le diminuent
  (fig. 30). Le double mur avec canal de FLiBe a été nécessaire pour passer 1,1.
- BABY est la **seule mesure directe** de TBR avec des neutrons de 14 MeV dans un sel fondu
  trouvée ici : le calcul dépasse la mesure de 32 % (4,71 contre 3,57×10⁻⁴), écart attribué par les auteurs à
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
   source caractérisée, OpenMC 0.14.0 + FENDL-3.1d. Cible : TBR calculé 4,71×10⁻⁴ (ClLiF,
   fig. 3c ; à ce volume le ⁷Li domine la production, § 3.1).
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

## 7. Relecture (2026-12-16, exécution différente de la rédaction)

Méthode : texte intégral des quatre articles arXiv (`pdftotext`, page 6 de BABY rendue en
image pour lire la fig. 3) ; résumés et tableaux d'Abdou 2021 et de Meschini 2023 relus sur
iopscience.iop.org avec l'outil de lecture (qui résume : les tableaux 6 et 8 sont tirés d'un
texte mal structuré, à confirmer sur le PDF si un chiffre précis devient décisif) ; NEI
Magazine relu ; calcul de consommation refait avec CODATA (scipy).

Confirmés sans changement : ARC (TBR ≥ 1,1, FLiBe 90 % ⁶Li, MCNP 2D, divertor 8 cm de W sur
17 %, premier mur 1 cm W + 1 cm Inconel 718, fig. 30) ; MANTA (R0 4,55 m, B0 11 T, TBR 1,15,
Mf 1,11, TBR minimal 1,02 avec 440 g, 1,10 supposé, OpenMC, tableau 6) ; BABY (3,57×10⁻⁴,
1,17×10¹⁰ T, 3,35×10¹³ n, OpenMC 0.14.0, FENDL-3.1d, perméation) ; Abdou 2021 (∼11 kg,
1 kg à 100 MW, 0,36 %, 1,8-3,6 %, AF > 50 %, η_f f_b > 2 %, 1-4 h) ; Meschini 2023 (1,82
pour DEMO ; plages ARC et STEP-EBB) ; Meschini et Moscheni 2026 (1,065 → 1,2, ∼1 → ∼4 kg) ;
56,07 kg/an/GW.

Corrections :
1. **BABY** : le TBR calculé pour ClLiF est 4,71×10⁻⁴ (fig. 3c), pas 8,33×10⁻⁴ ;
   8,33×10⁻⁵ est la valeur PbLi de la fig. 3b. L'écart calcul/mesure est ×1,32, pas ×2,3.
2. ARC (Meschini 2023, tableau 6) : TBE 2 % ou 10 % (et non « 0,5-3 % ») ; traitement 4 h ou
   1 h (et non « 1-12 h ») ; f_DIR 0,3 ajouté ; bornes précisées (1,012-1,113).
3. STEP-EBB : disponibilité 70 ou 90 % (pas seulement 90 %), puissance ≈ 3,2-3,4 GW
   (tableau 7) au lieu de « 3300 MW » ; TBR requis 1,012-1,065.
4. « 0,5-1 % ramène le TBR requis sous 1,2 » : non trouvé sous cette forme ; remplacé par la
   phrase du résumé et ses conditions.
5. Meschini et Moscheni 2026 : le cas « TBR 1,2, inventaire ×4 » est la **borne basse** du
   débit d'injection avec peu de recyclage direct (f_DIR 0,3), pas un « cas pessimiste » ;
   « un ordre de grandeur » précisé en « 4 à 16 fois ».
6. Les deux mentions de vérification en attente sont levées (masses : contrôle CODATA ; demi-vie : NEI Magazine,
   « approximately 12 years »).
