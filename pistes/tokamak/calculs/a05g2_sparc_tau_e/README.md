# A-05g2 (2026-12-21) — τE et ⟨Te⟩ de SPARC : PROCESS contre Creely 2020

*Note de relecture S-03 (2026-12-25 01:20)* : texte historique. Le critère de reproduction est tranché par l'agent (S-03, `DESK.md`, VALIDE) : Pfus et Q ±15 % aux piquages publiés, W ±15 % ; SPARC VALIDE avec réserve. Les PR citées ici sont fusionnées ; plus rien n'est demandé à Antoine sur ce point (règle 10).

Calcul à la main, sans simulation : `decomposition.py` (sortie : `decomposition.txt`,
`python3 -I decomposition.py > decomposition.txt`). Données : `../../campagnes/031_sparc_rr10/resultats.jsonl`
(PROCESS v3.4.2, base `references/sparc_IN.DAT`, 8 points ; point de calage `q3_44_rr10`). Point publié :
Creely et al., J. Plasma Phys. 86, 865860502 (2020), [doi:10.1017/S0022377820001257](https://doi.org/10.1017/S0022377820001257),
tableaux 1-2 (valeurs déjà utilisées par `../../campagnes/031_sparc_rr10/verif_bilan_sparc.py` ; H98 = 1 :
`fiches/sparc_0D.md`). Formules d'IPB98(y,2) et de la pression thermique reprises de
`../a04_relecture/terme_confinement.py` et `../a04c_arc_pfus_beta/bilan.py`.

> **Provisoire** (règle 3). Coefficients d'IPB98(y,2) et de Bosch-Hale de mémoire **[à vérifier]**, contrôlés
> par l'accord avec PROCESS (points 1 et 3). Les profils de SPARC ne sont pas dans le tableau 2 : les profils
> paraboliques de la base (αn 0,53, αT 1,5) sont une hypothèse.

## Question
Dans 031, à H = 1 et P_loss presque égal, τE PROCESS vaut 0,879 s contre 0,77 s publié (+14,2 %) ; ⟨Te⟩
6,25 keV contre 7,3 (−14 %) alors que W dépasse la reconstitution publiée. Quelles entrées ou définitions
portent ces écarts ?

## Résultats (`decomposition.txt`)
1. **Le modèle à la main redonne PROCESS** sur les 8 points de 031 : W à 0,00 %, Pfus à −0,07/−0,08 %.
   Composition de la base : He 6 % (`f_nd_alpha_thermal_electron`), O 0,55 %, W 1,5e-5 de ne (Z_W 48,7
   déduit de Zeff 1,4628) : n_DT/ne 0,8353, ni 2,79e20 (publié 2,7e20). W de PROCESS est thermique.
2. **⟨Te⟩ : écart de définition, pas de physique.** `Te_keV` de PROCESS est la moyenne **volumique** (6,252 keV).
   Avec les profils de la base, ⟨nT⟩/(⟨n⟩⟨T⟩) = 1,2624 : la température **pondérée en densité** de PROCESS
   vaut **7,893 keV, soit +8,1 %** sur 7,3. Lecture la plus cohérente du 7,3 keV publié : une température
   pondérée (W = 1,5 (ne+ni) ⟨T⟩ V). Avec elle, W publié = 21,49 MJ au V de PROCESS et W/τE = 27,91 MW,
   à −3,6 % du P_sep publié (28,96 MW) ; lue comme volumique, W/τE serait 35,24 MW (+22 %).
   W PROCESS 23,610 MJ = W publié × 1,0985 = 1,0812 (température pondérée) × 1,0159 (ions) ; résidu 1,0000.
3. **IPB98(y,2) à la main redonne le τ98 de PROCESS à −0,110 %** (constant sur les 8 points) avec la densité
   moyenne ligne (n_ligne/n_vol 1,1880 pour αn 0,53), M 2,5 et κ_a = V/(2π²Ra²) = 1,7803 : même variante
   et même écart qu'ARC (A-04g, 049, 055). (La variante n ligne, M moyen 2,685, κ_a 1,75 donne −0,091 % :
   non séparable ici, masse et volume étant fixes sur les 8 points.)
4. **Le τE publié correspond à H98 0,913 dans la convention de PROCESS** (n ligne, M 2,5, κ_a 1,75,
   P = W/τE 27,91 MW). Décomposition de τE PROCESS / τE publié = 1,1416 :
   Ip ×1,0006 × κ_a (1,7803/1,75) ×1,0135 × P_loss (26,86/27,91 MW) ×1,0269 × 1/H98 implicite ×1,0950 ;
   produit 1,1403, **résidu 1,0011** (= l'écart −0,11 % main/PROCESS).
   Le facteur 1,0950 se sépare en (n_ligne/n_vol)^0,41 = 1,0732 et 1,0204 : avec la densité **volumique**
   dans la loi, le point publié donne H98 0,980 (P = W/τE) à **1,005** (P = P_sep publié). Le τE publié est
   donc cohérent avec le H98 = 1 publié **si la densité moyenne volumique est entrée dans la loi**, alors que
   la définition d'IPB98(y,2) (et PROCESS) prend la densité moyenne ligne **[hypothèse, non vérifiée dans
   le texte de l'article]**.
5. **Conséquence : la reproduction A-02 tient par compensation.** À la température pondérée publiée
   (7,3 keV, soit ⟨Te⟩ volumique 5,783 keV) avec les profils et le volume de PROCESS, le modèle donne
   Pfus 108,31 MW (−22,6 %) avec la composition de la base, 117,77 MW (−15,9 %) si tous les ions publiés
   étaient D-T. PROCESS atteint 129,16 MW (−7,7 %) parce qu'il est plus chaud (+8,1 % en température
   pondérée), grâce à un τ98 9,5 % plus long que celui de la publication à H98 = 1.

## Conclusion (provisoire)
- **⟨Te⟩ −14 %** : définition (volumique dans PROCESS, pondérée en densité selon la lecture la plus cohérente
  du tableau 2) ; à définition égale PROCESS est à **+8,1 %**.
- **τE +14,2 %** : 1,4 % de κ_a, 2,7 % de P_loss, et **9,5 % parce que le τE publié équivaut à H98 0,91 en
  convention IPB98 (densité ligne)** ; il équivaut à H98 0,98-1,005 avec la densité volumique.
- L'accord de Pfus à −7,7 % (A-02, 031) combine donc +9,5 % de confinement et ~−16 à −23 % de fusion à
  température pondérée égale (profils et dilution non publiés). Ce désaccord avec la publication à
  hypothèses égales est soumis à Antoine (PR `[À VÉRIFIER PAR ANTOINE]`). Il ne change pas le verdict de
  tolérance de A-02 (Pfus −7,7 %, Q −10,8 %).
- ITER (τE −7 %, 027) n'est pas traité ici.

## Relecture (2026-12-21, PR #2) — ce que dit le texte de Creely 2020
Texte de l'article (accès libre, [Cambridge](https://doi.org/10.1017/S0022377820001257)), § 4 et tableau 2 ;
calcul `relecture_creely.py` (sortie `relecture_creely.txt`).
- **Densité dans IPB98** : l'éq. (4.1) précise « n_e,19 is the **line-averaged** electron density », P_loss
  « does not include radiated power », κ_a = surface/(πa²). L'article annonce donc la même convention que PROCESS.
- **Température** : la légende de la fig. 4 (POPCON) dit « Temperature and density are the **volume-averaged**
  values ». Le 7,3 keV du tableau 2 est donc, d'après le texte, une moyenne **volumique**, pas pondérée en densité :
  la lecture « pondérée » du point 2 ci-dessus est contredite par l'article.
- **Profils publiés** (tableau 2) : ν_Te = 2,5 (pic/moyenne volumique, comme αT 1,5 de la base) mais
  **ν_ni = 1,33**, alors que la base a αn 0,53 (ν 1,53). Formes non publiées : profils paraboliques supposés.
- Avec ν_ni 1,33 : n_ligne/n_vol = 1,1206 (base : 1,1880). H98 implicite du point publié, densité ligne :
  **0,959 à P = P_sep publié** (28,96 MW) ; H98 = 1 exactement pour P_loss = 30,75 MW. L'écart au H98 = 1 publié
  tombe de −8,7 % à −4,1 %, dont l'essentiel venait du piquage de densité de la base, pas d'une convention.
- Lue comme volumique, ⟨T⟩ 7,3 keV donne W = 25,25 MJ (ν_ni 1,33, V de PROCESS) et W/τE = 32,79 MW, contre
  28,96 MW de P_sep : écart de +13 %, à mettre sur le compte des formes de profils non publiées **[hypothèse]**.
- **Conséquence pour A-02** : PROCESS est bien 14 % plus froid en moyenne volumique (6,25 contre 7,3 keV) et
  retrouve Pfus −7,7 % avec une densité plus piquée (ν 1,53 contre 1,33). La compensation existe toujours, mais
  ses termes sont le piquage de densité et la température, pas une convention de densité. Test direct : A-05g4
  avec ν_ni 1,33 et ν_Te 2,5 publiés.
