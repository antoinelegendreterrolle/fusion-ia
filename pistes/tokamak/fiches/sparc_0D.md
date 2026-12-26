# SPARC en 0D avec PROCESS v3.4.2 (mode évaluation) — unité A-02

> Statut : **comparaison validée dans la tolérance du DESK (≤ 15 %)** pour Pfus et Q, sous réserve des limites ci-dessous. Les conclusions tirées de la chaîne sur le grand tokamak (A-01, A-05) restent **provisoires** tant que le cas ITER (A-03) n'est pas reproduit : SPARC (R0 = 1,85 m, 12,2 T) est une machine très différente de la référence (R0 = 8 m).
> Sources : entrées de `references/sparc_IN.DAT` (Creely et al., J. Plasma Phys. 86, 865860502, 2020, tableaux 1 et 2, lus le 03/12/2026) ; résultats de `campagnes/004_sparc_eval/resultats.csv`.

## Valeurs publiées (Creely 2020, tableaux 1 et 2)
Pfus = 140 MW ; Q = 11 ; Ip = 8,7 MA ; H98y2 = 1 ; ⟨ne⟩ = 3,1·10²⁰ m⁻³ ; P_RF = 11,1 MW ; P_ohm = 1,7 MW ; τE = 0,77 s. Le Q publié se retrouve comme Pfus/(P_RF + P_ohm) = 140/12,8 = 10,9. C'est la définition de `big_q_plasma` de PROCESS : dans `resultats.csv`, Pfus/Q vaut 12,4 à 12,7 MW pour toutes les configurations, soit la puissance injectée + ohmique.

## Comparaison
| Config (campagne 004) | q95 | Ip (MA) | Pfus (MW) | écart vs 140 | Q | écart vs 11 |
|---|---|---|---|---|---|---|
| q95_3_44 (**point de calage**) | 3,44 | 8,705 (campagne 006) | 147,8 | **+5,6 %** | 11,88 | **+8,0 %** |
| q95_3_4 | 3,4 | 8,81 (essai local, non versionné) | 154,7 | +10,5 % | 12,43 | +13,0 % |
| q95_3_6 | 3,6 | — | 122,5 | −12,5 % | 9,86 | −10,4 % |
| q95_3_2 | 3,2 | — | 192,7 | +37,6 % | 15,37 | +39,7 % |
| q95_3_0 | 3,0 | — | 236,0 | +68,6 % | 18,54 | +68,5 % |

Critère du DESK : écart ≤ 15 % sur Pfus et sur Q → **satisfait** (+5,6 % et +8,0 % au point de calage ; les deux restent sous 15 % pour q95 de 3,4 à 3,6).

## Sensibilités (q95 = 3,4 ; référence Pfus = 154,7 MW, Q = 12,43)
| Variation | Pfus (MW) | Q |
|---|---|---|
| ref (αn = 0,53, αT = 1,5, H = 1) | 154,7 | 12,43 |
| αn = 0,33 (profil de densité plus plat) | 131,6 (−14,9 %) | 9,78 |
| αn = 0,8 | échec `code_1` (6,6 s), cause non capturée | — |
| αT = 1,2 | 130,9 (−15,4 %) | 10,32 |
| αT = 1,8 | 175,2 (+13,3 %) | 14,25 |
| H = 0,7 | 42,6 (−72 %) | 2,37 |
| q95 = 3,8 | échec `code_1` (6,4 s), cause non capturée | — |

- **Pfus ∝ q95^−3,6** entre q95 = 3,0 et 3,6 (236,0 → 122,5 MW, calcul sur `resultats.csv`) : à champ, densité, H et chauffage fixés, Pfus croît comme Ip^≈3,6. Le critère de 15 % sur Pfus équivaut donc à connaître Ip à ≈ ±4 %. Le test est aussi bon que le calage d'Ip.
- Les profils comptent autant : changer αT de 1,5 à 1,2 ou 1,8 déplace Pfus de −15 % / +13 % (profils non publiés au point près : la publication donne νT = 2,5 et νn ; la correspondance avec αT/αn de PROCESS n'est pas démontrée ici).
- H = 0,7 donne Q = 2,37. La publication annonce Q > 2 à H = 0,7 (énoncé repris de la description de la campagne 004, écrite après lecture de l'article ; la phrase exacte n'a pas été recopiée : à confirmer en relisant l'article).

## Limites (à lire avant d'utiliser ce résultat)
1. **Ip, τE, Pohm, Pinj versionnés (campagne 006, A-02b)** : à q95 = 3,44, `resultats.csv` de `campagnes/006_sparc_calage/` donne Ip = 8,705 MA (publié 8,7), τE = 0,764 s (0,77), Pinj = 11,12 MW (11,1), Pohm = 1,32 MW (1,7 : −22 %, seul écart notable, 3 % du bilan de puissance), Te moyen = 6,66 keV (valeur publiée non vérifiée). Détail : `campagnes/006_sparc_calage/analyse.md`. À q95 = 3,4 : Ip = 8,808 MA, Pfus = 154,68 MW (identique à 004 et à l'essai local).
2. **Le calage de q95 (3,44) est un réglage**, pas une prédiction : Ip est imposé par la publication. Le test porte sur la chaîne « loi de confinement IPB98(y,2) (H = 1) + profils + bilan de puissance + réactivité », avec B0, R0, a, κ, δ, ⟨ne⟩, H et puissance de chauffage imposés.
3. **Contournement artificiel du courant piloté** : SPARC n'a pas de courant piloté, mais PROCESS fait passer l'ajout de chauffage par son bloc de courant piloté, qui divise par zéro si la fraction auxiliaire est nulle. `sparc_IN.DAT` fixe donc `f_c_plasma_non_inductive = 0,2`, `eta_cd_norm_ecrh = 1,0` (borne haute) et `i_bootstrap_current = 3` (Wilson ; Sauter donne `inf`) ; la puissance de CD résultante (≈ 0,25 MW, essai local) est retranchée du chauffage (`p_hcd_primary_extra_heat_mw = 10,85` MW). La puissance injectée totale (≈ 11,14 MW en local) est proche des 11,1 MW publiés ; Pfus/Q du csv donne 12,44 MW (injection + ohmique) contre 12,8 MW publiés (−2,8 %).
4. **Construction radiale et aimants non publiés** : choix de `sparc_IN.DAT` (TF 0,35 m en Nb3Sn, couverture sortante 0,1 m), sans effet attendu sur Pfus et Q en mode évaluation, mais ces modèles d'ingénierie ne sont pas validés ; contraintes d'ingénierie non lues.
5. Le divertor (`i_div_heat_load = 0`) et la contrainte 81 sont désactivés (sans piédestal, densité à la séparatrice nulle) : `q_div` vaut 0 dans le csv, sans signification.
6. Deux configurations en échec (αn = 0,8 ; q95 = 3,8), cause inconnue (la console n'était pas conservée à cette campagne ; `campagne.py` l'enregistre maintenant) : à ne pas interpréter comme une limite physique.

## Conclusion (provisoire)
Avec les paramètres publiés de SPARC, PROCESS v3.4.2 retrouve Pfus et Q à moins de 10 % au point de calage Ip ≈ 8,7 MA. La chaîne 0D reproduit donc correctement ce cas d'évaluation ; la sensibilité forte à Ip (Pfus ∝ Ip^≈3,6) et aux profils rappelle que l'accord dépend du calage. ITER (A-03) reste nécessaire pour valider le régime de la référence.

## Bilan de puissance publié et fraction de rayonnement retirée (A-05g, 2026-12-11)
Creely 2020 (§ 4, définition de τE) : « P_loss is the power lost through the separatrix via plasma transport (this term does not include radiated power) » : tout le rayonnement est retiré, ce qui correspond à `f_p_plasma_core_rad_reduction` = 1,0 ; `sparc_IN.DAT` a 0,6 (hérité de l'exemple PROCESS). Reconstitution (`campagnes/031_sparc_rr10/verif_bilan_sparc.py`, tableau 2 de [Creely 2020](https://doi.org/10.1017/S0022377820001257)) : Palpha 28,02 + P_RF 11,1 + P_ohm 1,7 = 40,82 MW ; W_th 21,13 MJ (volume elliptique 20,76 m³, non publié) ; W/τE 27,44 MW ; 13,4 MW retirés (12,0-14,8 MW pour V ±5 %) ; P_sep publié 191 × R0/B0 = 28,96 MW. La reproduction de A-02 est refaite avec rr 1,0 dans la campagne 031 (en calcul).

**Résultat de 031 (2026-12-11, `campagnes/031_sparc_rr10/analyse.md`)** : avec rr 1,0 au point de calage (Ip 8,705 MA), Pfus 129,16 MW (−7,7 % vs 140) et Q 9,815 (−10,8 % vs 11) : la reproduction reste dans la tolérance de 15 %, avec un écart de signe inversé. Ploss PROCESS 26,86 MW (W/τE reconstitué 27,44), rayonnement retiré 11,07 MW. Écarts restants : τE 0,879 s (+14,2 %) et ⟨Te⟩ 6,25 keV (publié 7,3) → A-05g2. À q95 3,5 (Ip 8,556 MA), Q sort de la tolérance (−18,0 %).

## τE et ⟨Te⟩ : décomposition à la main (A-05g2, 2026-12-21, provisoire ; relue et fusionnée, PR #2)
> **Relecture du 2026-12-21 (texte de Creely 2020)** : l'article écrit la loi IPB98 avec la densité **moyenne
> ligne** (éq. 4.1) et donne T et n en **moyennes volumiques** (légende de la fig. 4) ; le tableau 2 publie
> ν_ni = 1,33 (base : 1,53) et ν_Te = 2,5. Avec ces valeurs, H98 implicite = **0,959** (P_sep publié) au lieu de
> 0,913, et la lecture « 7,3 keV pondérés » ci-dessous est contredite par le texte. Détails : section « Relecture »
> de `calculs/a05g2_sparc_tau_e/README.md`, `relecture_creely.py`. Les puces suivantes restent comme trace.
Calcul `calculs/a05g2_sparc_tau_e/decomposition.py` (sortie `decomposition.txt`, README) sur les 8 points de 031 ; point publié :
[Creely 2020](https://doi.org/10.1017/S0022377820001257), tableaux 1-2.
- **⟨Te⟩** : `Te_keV` de PROCESS (6,252 keV) est une moyenne volumique. Avec les profils de la base (αn 0,53, αT 1,5),
  la température pondérée en densité vaut 7,893 keV, **+8,1 %** sur 7,3. Le 7,3 keV publié se lit le mieux comme
  pondéré : W publié 21,49 MJ (V de PROCESS), W/τE 27,91 MW, à −3,6 % du P_sep publié 28,96 MW (lu comme volumique :
  35,24 MW, +22 %). W PROCESS 23,610 MJ = 21,49 × 1,0812 (température) × 1,0159 (ions).
- **τE** : IPB98(y,2) à la main = τ98 de PROCESS à −0,110 % (densité moyenne ligne, M 2,5, κ_a = V/(2π²Ra²)).
  τE PROCESS / publié = 1,1416 = Ip 1,0006 × κ_a 1,0135 × P_loss 1,0269 × **1/H98 implicite 1,0950** (résidu 1,0011).
  Le τE publié équivaut à **H98 0,913** en densité ligne (convention d'IPB98), **0,980-1,005** en densité volumique :
  il est cohérent avec le H98 = 1 publié si la densité volumique a été entrée dans la loi **[hypothèse]**.
- **Conséquence** : à 7,3 keV pondérés, les profils et le volume de PROCESS donnent Pfus 108,31 MW (−22,6 %) ;
  117,77 MW (−15,9 %) si tous les ions publiés étaient D-T. L'accord de A-02 (Pfus −7,7 %) vient de ce que PROCESS
  tourne 8,1 % plus chaud grâce à un τ98 9,5 % plus long : **deux écarts qui se compensent**. Suites : A-05g4 (profils),
  A-05g3 (ITER).

## Piquages de densité publiés : A-02 hors tolérance sur Q (A-02c, 2026-12-22, provisoire ; relue et fusionnée, PR #3)
> **Relecture du 2026-12-22** : la page Cambridge contient les deux formules en texte LaTeX (pas en image) :
> « ν_ne = ν_ne^Angioni − 0.1 » et « ν_ni = ν_ne^Angioni − 0.2 » (§ 4, après l'éq. 4.4) : **ν_ne = ν_ni + 0,1 = 1,43 confirmé**.
> Contrôle : l'éq. (4.2) avec ν_eff 0,16 et β 0,012 du tableau 2 donne ν_ne^Angioni = 1,513, soit ν_ne 1,41 et ν_ni 1,31
> (publié 1,33 : arrondi de ν_eff). PROCESS n'a qu'un αn pour les électrons et les ions : 0,33 (fusion, ions) et
> 0,43 (densité ligne, électrons) encadrent le point publié, aucune valeur ne reproduit les deux à la fois.
- **Source** : Creely 2020, § 4 ([doi:10.1017/S0022377820001257](https://doi.org/10.1017/S0022377820001257)) :
  ν_ne = ν_ne^Angioni − 0,1 et ν_ni = ν_ne^Angioni − 0,2 ; tableau 2 : ν_ni 1,33, donc **ν_ne 1,43**. Les deux formules
  sont des images dans la page web : lecture **[à vérifier]** sur le PDF. L'en-tête de `references/sparc_IN.DAT`
  (« nu_ne = nu_ni + 0,2 = 1,53 ») lit un écart de 0,2 : αn 0,53 ne correspond à aucune des deux espèces (CIMETIÈRE 2026-12-22).
- **Campagne 057** (`campagnes/057_sparc_piquage_publie/analyse.md`, rr 1,0, Ip 8,705 MA) :
  | αn | lecture | Pfus (MW) | vs 140 | Q | vs 11 |
  |---|---|---|---|---|---|
  | 0,33 | ν_ni publié (fusion) | 112,99 | −19,3 % | 8,083 | **−26,5 %** |
  | 0,43 | ν_ne publié (densité ligne) | 120,82 | −13,7 % | 8,900 | **−19,1 %** |
  | 0,53 | base (= 031) | 129,16 | −7,7 % | 9,815 | −10,8 % |
  La tolérance de ±15 % n'est retrouvée qu'à Ip +4,3 % (q95 3,3 : −4,8 % / −13,8 % pour αn 0,33).
- **Pourquoi** (`calculs/a02c_sparc_portee/fusion_piquage.py`, qui redonne les rapports de Pfus de PROCESS à < 0,01 %) :
  à ⟨n⟩ et ⟨T⟩ fixés, αn 0,33 donne ×0,811 de fusion ; PROCESS réchauffe le plasma (⟨Te⟩ 6,475 contre 6,252 keV),
  ce qui ne rend que ×1,079.
- **Questions tranchées** (règle 10 ; S-03, 2026-12-25) : (1) lecture ν_ne = ν_ni + 0,1 confirmée dans le texte de la
  page Cambridge (encadré ci-dessus, relecture du 2026-12-22) ; (2) A-02 reste VALIDE avec αn 0,53, **avec réserve**
  (décision de la fusion de la PR #2, puis critère de S-03 : écart aux piquages publiés expliqué par A-02d et retrouvé
  par PROCESS à hfact 1,042-1,068, `campagnes/061_sparc_hfact_convention/analyse.md`) ; (3) critère de reproduction
  tranché dans S-03 (`DESK.md`) : Pfus et Q ±15 % aux piquages publiés, W ±15 % dans la convention de la publication,
  ni ⟨T⟩ ni τE.

## Rayonnement et énergie stockée : l'écart de ⟨T⟩ serait une convention de W (A-02c, question 2b, 2026-12-22, provisoire ; relue et fusionnée, PR #4)
> **Relecture du 2026-12-22** : le texte de Creely 2020 ne définit pas W (aucune occurrence de « stored energy »).
> En revanche, le code POPCON ouvert de CFS, **cfspopcon 9.0.2** (PyPI, licence MIT, auteur Commonwealth Fusion
> Systems), calcule `plasma_stored_energy` = 3/2 (⟨ne⟩⟨Te⟩ + (⟨ni⟩ + ⟨nz⟩)⟨Ti⟩) V avec des moyennes **volumiques**
> (`formulas/energy_confinement/plasma_stored_energy.py`), soit exactement l'hypothèse ci-dessous. Il évalue aussi
> IPB98(y,2) avec la densité **volumique** (`average_electron_density`, constante 0,0562 non corrigée ;
> `energy_confinement_scalings.yaml`), alors que l'éq. (4.1) de l'article parle de densité ligne. Dans ces conventions,
> le point publié donne H98 0,968-1,005 (`calculs/a02c_sparc_portee/convention_cfspopcon.py`). Réserve : cfspopcon est
> postérieur à 2020 ; rien ne prouve que l'article a utilisé ce code. Les 7,35-7,55 keV « plats » ci-dessous utilisent
> le ⟨ni⟩ de PROCESS ; avec le ⟨ni⟩ publié (2,7e20) : 7,47-7,67 keV.
Calcul à la main `calculs/a02c_sparc_portee/rayonnement_coeur.py` (sortie `.txt`), détail dans `calculs/a02c_sparc_portee/README.md`.
Source : [Creely 2020](https://doi.org/10.1017/S0022377820001257), § 4 (page Cambridge relue le 2026-12-22) : rayonnement =
bremsstrahlung + impuretés (ion moyen), ≈ 2,25 × bremsstrahlung, sans synchrotron, retiré en entier de P_loss.
- Le modèle publié donne 11,48-12,25 MW aux conditions publiées (αn 0,33-0,43) ; PROCESS rayonne autant (tables ADAS :
  11,34 MW aux mêmes profils ; 11,52 MW + 2,34 MW de synchrotron à sa solution) mais n'en retire que 9,91 MW.
- P_heat − Prad = 28,57-29,34 MW, au P_sep publié (28,96 MW) près de ±1,3 % : le budget publié est cohérent.
- **W concorde** : τE 0,77 s × P_loss publié = 22,00-22,59 MJ ; PROCESS 22,755 MJ (+0,7 % à +3,5 %).
- Ces 22,0-22,6 MJ correspondent à W / (1,5 (⟨ne⟩ + ⟨ni⟩) V) = 7,35-7,55 keV, c'est-à-dire au ⟨T⟩ 7,3 keV publié
  **sans corrélation des profils**. PROCESS intègre W sur ses profils (⟨Te⟩ pondéré en densité = 1,175 × ⟨Te⟩ volumique) :
  pour la même W, il trouve ⟨Te⟩ volumique 6,47 keV, d'où moins de fusion.
- **Hypothèse** : le tableau 2 est cohérent si l'article calcule W avec les moyennes volumiques (W ≈ 3⟨n⟩⟨T⟩V) et la
  fusion avec des profils piqués. La définition de W n'est pas dans le texte lu **[à vérifier sur le PDF]**. Si elle se
  confirme, l'écart de A-02 avec les piquages publiés (PR #3) relève d'une convention de l'article, pas d'une physique
  manquante de PROCESS ; le critère de reproduction devrait alors comparer W et τE·P_loss plutôt que ⟨T⟩ volumique.
- Ce calcul corrige l'attribution « rayonnement de cœur » de `campagnes/060_sparc_piedestal/analyse.md` (note en tête).

## Convention du POPCON publié : le Q ≈ 11 demande ≈ 13 % de confinement de plus en calcul 0D cohérent (H98 0,99-1,10 selon la convention de rayonnement) (A-02d, 2026-12-23, provisoire, relu le 2026-12-24)
> **Relecture du 2026-12-24 (contre-expertise)** :
> 1. **Citation vérifiée** dans le PDF d'[arXiv:2311.05016](https://arxiv.org/abs/2311.05016) : p. 1 « a precursor to
>    the cfsPOPCON scoping tool » ; p. 6 « plasma stored energy W_p ∼ ⟨n_e⟩⟨T_e⟩ » ; tableau p. 4 : P_rad 2,25 × brems,
>    décalages ν −0,1 / −0,2, « P in τ_E calc. » P_SOL (ancienne) puis P_in (actuelle). **Limite** : « ∼ » ne tranche
>    pas, car à piquage fixé W intégré sur les profils est aussi proportionnel à ⟨n⟩⟨T⟩. La preuve que W est calculé
>    sans corrélation des profils reste le code cfspopcon 9.0.2 (PR #4), pas le mémo.
> 2. **Le chiffre H98 1,10 dépend d'une troisième convention, celle de la puissance dans τE.** La convention
>    « cohérente » de `conventions_q.py` retire tout le rayonnement (P_loss = P_in − P_rad, comme l'article). Si l'on
>    garde P_in, comme la version actuelle de cfsPOPCON et, semble-t-il, la base de données d'IPB98 **[à vérifier]**,
>    le même calcul (`variante_p_in.py`, sortie `.txt`, seul changement : un interrupteur) donne **H98 0,985** pour
>    Pfus 140 MW aux piquages publiés (0,977 / 0,950 / 0,926 pour αn 0,33 / 0,43 / 0,53), et Q 11,52 à H98 1.
>    Ce qui est robuste, c'est le **rapport** : en convention cohérente, il faut ≈ 13 % de confinement de plus que
>    dans la convention de l'article (H/H_calé 1,130 dans les deux variantes). La valeur absolue de H98 dépend de la
>    convention de rayonnement : de 0,99 à 1,10.
> 3. Conséquence pour A-02e (campagne 061, hfact 1,042-1,068) : PROCESS y retire le rayonnement de cœur (rr 1,0) ;
>    le hfact trouvé dépend donc lui aussi de ce choix. Suite : A-02g (convention de P_loss dans IPB98).
Détail et chiffres : `calculs/a02d_convention_popcon/README.md`, script `conventions_q.py` (sortie `conventions_q.txt`).
- **Source de la convention** : Body, Hasse & Creely, « The SPARC Primary Reference Discharge defined by cfsPOPCON »
  (mémo du 2023-10-23, [arXiv:2311.05016](https://arxiv.org/abs/2311.05016)). Le point de Creely 2020 a été défini avec
  « a precursor to the cfsPOPCON scoping tool » (p. 1) ; l'algorithme part de (⟨ne⟩, ⟨Te⟩) et calcule la puissance
  nécessaire avec τE = W_p/P et « W_p ∼ ⟨n_e⟩⟨T_e⟩ » (p. 6) ; profils paraboliques, Prad 2,25 × bremsstrahlung,
  P_SOL = P_in − P_rad dans τE (tableau p. 4). L'hypothèse de la PR #4 (W en moyennes volumiques) est donc écrite par
  les auteurs ; la densité utilisée dans IPB98 n'est pas dite (volumique dans cfspopcon 9.0.2).
- **Effet sur Q** (modèle 0D à la main, contrôlé contre PROCESS à −5,6/−6,4/−7,2 % sur Q de 057) : à P_RF 11,1 MW,
  piquages publiés, passer de la convention POPCON à la convention cohérente (W intégré sur les profils, densité ligne,
  comme l'ITER Physics Basis et PROCESS) fait passer Q de 12,24 à 6,94 (−43,3 %) à H98 1, de 10,94 à 6,00 (−45,1 %)
  au H98 0,973 qui recale le point publié dans sa propre convention. W seul : −58,7 % ; densité ligne seule : +24,2 %.
- **H98 équivalent** : en convention cohérente, Pfus 140 MW et Q 10,94 demandent **H98 1,100** aux piquages publiés
  (1,082 / 1,057 / 1,036 avec un seul αn 0,33 / 0,43 / 0,53). L'écart de A-02 aux piquages publiés (057 : Q −26,5 %)
  est donc expliqué au premier ordre par cette convention.
  *Second outil (A-02f, 2026-12-26)* : TORAX 2.0.0 à profils prescrits redonne **H98 1,067** aux piquages publiés
  distincts (1,043 / 1,017 avec un seul piquage 1,33 / 1,43), à 3 % du 1,100 à la main ; l'écart vient du volume de la
  géométrie circulaire et de la densité ligne, chiffrés terme par terme ; en convention P_in : 0,957
  (`../torax/a02f_piquages_distincts/README.md`).
- **Portée** : ce n'est pas une remise en cause de SPARC. Les prédictions physiques à profils (Rodriguez-Fernandez 2020,
  TRANSP/TGLF ; TORAX en A-11c, Q 11,10) n'utilisent pas cette convention, et le mémo montre que la version actuelle de
  cfsPOPCON (profils TRANSP, P_in dans τE) redonne Pfus 136 MW, Q 14,35. Ce qui change, c'est la marge de confinement
  empirique : « H98 = 1 » dans le tableau 2 vaut ≈ 1,04-1,10 dans la convention de la base de données d'IPB98.
- **Questions tranchées** (contre-expertise de la PR #5 du 2026-12-24, fusionnée ; S-03) : (1) « W_p ∼ ⟨n_e⟩⟨T_e⟩ »
  ne tranche pas seul (la proportionnalité vaut aussi avec des profils) ; la lecture « convention des moyennes » repose
  sur cfspopcon 9.0.2 et sur le calage chiffré ; (2) « Q 11 ≈ H98 1,10 en convention cohérente » vaut si IPB98 prend
  P_in − P_rad ; avec P_in, H98 0,985 (`calculs/a02d_convention_popcon/variante_p_in.txt`) : la convention est
  tranchée par l'agent dans A-02g ; (3) A-02e (061) a vérifié la prédiction : hfact 1,042-1,068 à un seul piquage.
## Convention de puissance dans IPB98 : choix du projet (A-02g, 2026-12-25)
- **Définition de la base** (lève le **[à vérifier]** de la relecture du 2026-12-24, point 2) : la base d'IPB98 ne
  retire pas le rayonnement du cœur. ITER Physics Basis 1999 ch. 2, cité par
  [arXiv:2311.05016](https://arxiv.org/abs/2311.05016) p. 6, et Sips et al. 2018
  ([doi:10.1088/1741-4326/aade57](https://doi.org/10.1088/1741-4326/aade57), p. 2 : « Ploss = Pin − dWth/dt […] not
  subtracting the plasma core radiation ») ; citations complètes sous A-02g dans `DESK.md`.
- **Campagne 063** (`campagnes/063_sparc_hfact_p_in/analyse.md`) : avec rr 0, le point publié (140 MW, Q 11) revient à
  hfact 0,9927 (αn 0,33) et 0,9639 (αn 0,43), contre 1,0657 / 1,0416 à rr 1,0 (061). Le rapport (0,93) est exactement
  (P_loss rr0 / P_loss rr1)^−0,31, comme le veut la loi d'échelle ; PROCESS retire encore le synchrotron à rr 0.
- **H98 en convention de la base (P_in strict)** : H98 = hfact × (P_in/P_loss)^−0,31, avec P_in = `Ploss_MW` +
  `Prad_coeur_soustrait_MW` (conversion exacte au même état du plasma, vérifiée dans `verif_063.txt`). Point publié de
  SPARC : **H98 0,943-0,969** ; reproductions à hfact nominal : ITER 0,928 (`028/rr10`), SPARC 0,901-0,904 (`057`),
  ARC 1,712 au lieu de 1,80 (`047/q95_5_6`).
- **Choix (décision de l'agent, réversible)** :
  1. les bases PROCESS **gardent rr 1,0** : les reproductions (A-02 à A-04) ont été calées sur des bilans publiés qui
     retirent le rayonnement (ITER : 73 % de P_rad retirés dans le bilan publié, `fiches/iter_0D.md` ; SPARC : Creely 2020
     retire tout le rayonnement) ; les changer casserait des références validées sans rien apprendre, puisque la
     conversion est exacte ;
  2. toute valeur de **confinement requis** citée par le projet (« il faut H98 = … ») est donnée **dans la convention
     de la base d'IPB98 (P_in)**, par la formule ci-dessus, en plus du hfact de PROCESS : c'est la seule qui se compare
     aux mesures de la base de données (Sips 2018, résumé : « to allow a fair comparison with experimental data ») ;
  3. conséquence : à hfact 1 et rr 1,0, les machines du projet supposent H98 ≈ 0,90-0,95 en convention de la base :
     ces bases sont **prudentes** de 5 à 10 % sur le confinement, pas optimistes. Le cas (a) des conclusions provisoires
     de S-03 (valeur absolue dépendant de la convention de P_loss) est levé, à condition de citer la convention.
