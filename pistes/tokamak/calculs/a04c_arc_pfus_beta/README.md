# A-04c — Écart de Pfus par unité de β entre ARC publié et PROCESS

Calcul à la main, sans PROCESS : `bilan.py` (sortie : `bilan.txt`, `python3 -I bilan.py > bilan.txt`).
Données : `../../campagnes/049_arc_calage_h98/resultats.jsonl` (19 points PROCESS v3.4.2) ; point publié :
Sorbom et al. 2015, tableau 1 ([arXiv:1409.3540](https://arxiv.org/abs/1409.3540)) : ⟨n⟩ 1,3e20 m⁻³,
⟨T⟩ 14 keV, V 141 m³, Ip 7,8 MA, B0 9,2 T, a 1,13 m, Pfus 525 MW, βN 2,59.

## Question
En 049, Pfus/βN² vaut 78,3 MW dans l'article et 51,0-66,6 MW dans PROCESS (`relu_049.txt`). Quel terme
porte cet écart : profils, Ti/Te, composition, α rapides ou définition de βN ?

## Méthode
Profils paraboliques n = n0(1−ρ²)^0,38, T = T0(1−ρ²)^0,93 (ceux de la base `arc_IN.DAT`), Ti = Te,
dV = V·2ρdρ, réactivité D-T de Bosch & Hale (Nucl. Fusion 32 (1992) 611, constantes recopiées de
mémoire **[à vérifier]**, mais validées ci-dessous par l'accord avec PROCESS), composition de la base
(He 5 %, O 0,18 % : f_DT = n_DT/ne = 0,8856, Zeff 1,2008).

## Résultats (`bilan.txt`)
1. **Le modèle redonne PROCESS** sur les 19 points de 049 : Pfus à −0,09/−0,11 %, W à 0,00 % près
   (`a_h1_80` : 417,67 contre 418,04 MW ; 119,22 contre 119,22 MJ). Le calcul de Pfus et de la pression
   thermique de PROCESS est donc entièrement décrit par ces hypothèses.
2. **βN de PROCESS n'est pas un βN thermique.** Le βN thermique (même champ que PROCESS) vaut 14,0-17,1 %
   de moins que le `betaN` de PROCESS (`a_h1_80` : 2,287 contre 2,668 ; `he3_h2_00` : 2,620 contre 3,158).
   La différence est la pression non thermique, attribuée aux α rapides (`i_beta_fast_alpha` = 1 dans la base).
3. **Au point publié, la physique de PROCESS redonne l'article** : à ⟨n⟩ 1,3e20, ⟨T⟩ 14 keV, V 141 m³,
   He 5 % : Pfus 508,7 MW (−3,1 %), βN thermique 2,578 (publié 2,59 : −0,5 %), Pfus/βN_th² 76,6 MW
   (publié 78,3 : −2,2 %), W 137,8 MJ. Au volume PROCESS (138,06 m³) : 498,1 MW (−5,1 %).
   Sensibilités au même point : He 3 % 555,7 MW (+5,9 %) ; D-T pur 648,6 MW (+23,6 %) ; Ti/Te 1,1 574,7 MW (+9,5 %).
4. 525 MW à V 141 m³ et He 5 % demandent ⟨T⟩ 14,34 keV (W 141,1 MJ, βN thermique 2,640).

## Conclusion (provisoire, règle 3)
L'écart « Pfus/βN² » de 049 est un **artefact de définition** : la comparaison mettait le βN total de
PROCESS (α rapides compris, +14-17 %) face à un βN publié qui, d'après le point 3, est thermique. À ⟨n⟩ et
⟨T⟩ publiés, PROCESS ne fait que −3,1 % de fusion de moins que l'article (−5,1 % au volume PROCESS),
dans l'incertitude de la composition non publiée. Il n'y a pas de déficit de fusion par unité de pression.

Décomposition de l'écart de `a_h1_80` (Pfus 418,04 MW, −20,4 %) : 418,04/525 = 0,9488 × 0,8393, soit
- −5,1 % à ⟨n⟩ et ⟨T⟩ publiés (498,1/525), dont −2,1 % de volume (138,06 contre 141 m³) et −3,1 % de
  composition/profil (non publiés) ;
- −16,1 % parce que ⟨Te⟩ n'atteint que 12,37 keV au lieu de 14 avec H98 1,8 (418,04/498,1). Dans 049,
  ⟨Te⟩ 14 keV correspond à H98 ≈ 2,02 (interpolation entre `a_h2_00` 13,830 et `a_h2_05` 14,186 keV).
  C'est le terme de confinement déjà relevé en 047 : le τE publié (0,64 s) n'est cohérent ni avec H98 1,8
  ni avec W ≈ 138 MJ et Pα + Pext ≈ 144 MW.

Conséquence pour 049 : l'excès de Q à 525 MW (fBS déduit 0,74-0,86) n'est pas expliqué par ce calcul ;
il est probablement lié au β total plus grand (α rapides inclus) qui entre dans le bootstrap de PROCESS
**[hypothèse non vérifiée]**.
