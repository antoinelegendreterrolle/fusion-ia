# Veille — équilibres MHD 3D après la conjecture de Grad (V-10)

> **Statut : VALIDE** (écrite le 2026-12-31 par l'exécution de 03:55 ; relue le 2026-12-31 par l'exécution de 04:15, différente : voir § 7).
> Sources lues en texte intégral (PDF arXiv, non versionnés) : les trois articles ci-dessous. Toute
> citation est recopiée du PDF ; les pages sont celles du PDF.

## 1. Pourquoi c'est important pour le projet
Un stellarateur (piste B, ConStellaration) n'a pas de symétrie de révolution. Les codes d'équilibre
(VMEC, DESC) **supposent** que des surfaces magnétiques emboîtées existent, puis minimisent un résidu
de force. Grad (1967, 1985) avait conjecturé qu'en dehors des cas symétriques, aucun équilibre lisse à
pression non constante n'existe en famille continue. Si c'était vrai, un « équilibre » de stellarateur
calculé ne serait qu'une approximation d'un objet qui n'existe pas. Trois articles de l'automne 2026
réfutent la formulation mathématique de cette conjecture.

## 2. Les trois articles

| Article | Ce qui est montré | Limites pour la fusion |
|---|---|---|
| Gómez-Serrano, Liehr, Taylor, « Counterexamples to Grad's conjecture », [arXiv:2609.24739](https://arxiv.org/abs/2609.24739) v1, 21 sept. 2026, 147 p. | Preuve d'existence (méthode de Nash-Moser), certifiée en Lean 4 : pour tout N assez grand, une famille lisse à un paramètre λ d'équilibres sur des tores pleins, surfaces de pression emboîtées, groupe de symétrie **exactement** le groupe cyclique C_N (ni réflexion, ni symétrie axiale ou hélicoïdale). Théorème 1.1, p. 6 : « The field vanishes exactly on the axis » ; « Theorem 1.1 refutes Grad's conjecture ». | Le champ **s'annule sur l'axe magnétique** (éq. 1.6) ; à l'ordre dominant, les lignes de champ non constantes sont des cercles fermés dans les sections (p. 7) : pas de champ toroïdal sur l'axe, transformée rotationnelle infinie (lecture de Issan et al. p. 1 : « infinite rotational transform (ι = ∞) »). Solution non explicite, N grand. Ce n'est pas une configuration de confinement. |
| Landreman, « Analytic toroidal 3D MHD equilibria and steady Euler flows with invariant surfaces », [arXiv:2609.26742](https://arxiv.org/abs/2609.26742) v3, 20 déc. 2026, 19 p. (soumis à J. Plasma Phys.) | **Formules explicites** (fonctions élémentaires, coordonnées cartésiennes) de deux familles : ι = 2 uniforme (éq. 2.1-2.4, p. 3), et ι cisaillé (section 3). Lisses, surfaces emboîtées exactes, « The pressure gradient vanishes only on the magnetic axis » (résumé), B non nul dans tout le plasma, deux périodes de champ, symétrie de stellarateur, rapport d'aspect fini, écart à l'axisymétrie d'ordre 1 ; continûment reliées à un équilibre axisymétrique (ε → 0, éq. 2.6). | « not fully optimized stellarator designs » (p. 12). Famille ι = 2 : lignes de champ fermées, et instable aux modes d'échange idéaux selon Issan et al. (voir ligne suivante). Découvertes avec un modèle d'IA (remerciements, p. 13). |
| Issan, Citrin, Landreman, Tracey (Google DeepMind / UCSD / UMD), « Analytic non-axisymmetric 3D MHD equilibria without stellarator symmetry », [arXiv:2610.07304](https://arxiv.org/abs/2610.07304) v3, 11 déc. 2026, 16 p. | Généralise les deux familles de Landreman par un paramètre qui **brise la symétrie de stellarateur** (retour aux solutions de Landreman quand il vaut 0). Extension à la pression anisotrope (annexe A), test du code DESC sur tout l'espace de Fourier non symétrique (annexe B). Conclusion, p. 12 : « the constant-rotational-transform family of Section 2 is unconditionally unstable to ideal-MHD interchange modes, the sheared-rotational-transform family of Section 3 admits both Mercier-unstable and Mercier-stable equilibria depending on the parameter regimes ». | Mêmes limites : des cas tests, pas des réacteurs. Solutions trouvées par des agents Gemini 4 en quelques heures (section 5, p. 12). |

Contexte cité par Issan et al. (p. 2) et Landreman (p. 2) : d'autres solutions exactes ont suivi (vide, sans force,
pression anisotrope, nombre quelconque de périodes, axes noués) ; non lues ici.

## 3. Ce qui change, et ce qui ne change pas
- **Change** : l'existence d'équilibres 3D lisses à surfaces emboîtées et pression non nulle n'est plus en
  doute en principe. Landreman, p. 12 : « it is reassuring to know with certainty that strongly asymmetric
  equilibria with perfect flux surfaces do in principle exist » ; les courants singuliers aux surfaces
  rationnelles peuvent s'annuler même avec un gradient de pression.
- **Ne change pas** : rien ne garantit qu'une forme de bord **quelconque** avec des profils quelconques
  (le cas d'un stellarateur optimisé, ou d'une frontière de ConStellaration) admette une solution lisse.
  Landreman, p. 12-13 : « While Grad's conjecture may be technically false, the concerns he raised remain
  legitimate and serious. If a generic 3D boundary surface shape is specified along with pressure and current
  profiles, and no adjustment of these inputs is made to tune out resonances, it seems likely that a smooth
  solution of (1.1) may not exist to match the input data. »
- **Utilité pratique immédiate** : des cas tests exacts pour les codes d'équilibre (VMEC, DESC). Sans solution
  exacte, « a finite force residual could reflect a fundamental obstruction rather than merely numerical
  error » (Landreman, p. 2).

## 4. Questions ouvertes (relevées dans les sources)
1. Une version **faible** de la conjecture de Grad, qui serait vraie, pour des données de bord et de profils
   génériques (Landreman, p. 13).
2. Une procédure qui ajuste légèrement bord et profils pour annuler les courants singuliers et obtenir une
   solution lisse, avec preuve de convergence (Landreman, p. 13, en s'appuyant sur Weitzner 2014, 2016).
3. L'existence d'équilibres non axisymétriques **exactement omnigènes** (Landreman, p. 12) : c'est la propriété
   que cherche l'optimisation des stellarateurs.
4. D'autres solutions à frontière libre (champ du vide raccordé à l'extérieur) pour tester les codes à
   frontière libre (Landreman, p. 12).
5. Des familles plus larges de solutions exactes (Issan et al., p. 12 ; Landreman, p. 12).

## 5. Vérification reproductible (règle 7, théorie)
`verif_landreman_iota2.py` (sympy) recopie les éq. 2.1-2.4 de Landreman (p. 3) et vérifie
div B = 0, (∇×B)×B − ∇p = 0 et B·∇ψ = 0, symboliquement puis en 200 points du domaine ;
sortie dans `verif_landreman_iota2.txt` : **les cinq restes symboliques sont nuls** (numérateurs réduits modulo
F² = 1 − (1−s)² − 4z² et b² = 2 − a²), et le résidu numérique maximal est 4,7e-30 en 200 points (ε 0,25 / 0,5 / 0,7,
30 chiffres). Les formules recopiées sont donc un équilibre exact. C'est le premier pas de T-01 (qui ajoutera la section de Poincaré
et la famille à ι cisaillé).

## 6. Conséquences pour les unités
- **T-01** : la cible est fixée : famille ι = 2 (éq. 2.1-2.4, déjà vérifiée ici) puis famille à ι cisaillé
  (section 3 de Landreman), section de Poincaré.
- **Piste B** : un cas test exact pourrait servir à mesurer l'erreur d'équilibre du code utilisé par
  constellaration (VMEC++), **[à vérifier : faisabilité, non étudiée ici]**.

## 7. Relecture (exécution différente, 2026-12-31 04:15)
- **Sources** : les trois PDF retéléchargés (dernières versions sur arXiv au 2026-12-31 : 2609.24739 v1, 2609.26742 v3,
  2610.07304 v3, identiques à celles lues) ; chaque citation de la fiche retrouvée mot pour mot à la page indiquée
  (Gómez-Serrano p. 6 ; Landreman p. 1, 2, 12, 13 ; Issan et al. p. 1, 12). Éq. 2.1-2.4 de Landreman relues p. 3 :
  « B = ((2zx − (a/b)Fy)/s, (2zy + (b/a)Fx)/s, 1 − s) », « F = √(1 − (1 − s)² − 4z²) > 0 »,
  « ψ = (x² + y² + 4z² + B² − 2 + ϵ²)/4, p = pa − 2ψ » : conformes au script.
- **Calcul indépendant** (`relecture_v10/verif_independante.py`, sortie `verif_independante.txt` ; formules recopiées à
  nouveau, dérivées par différences finies mpmath à 40 chiffres, sans sympy) : en 50 points, |div B| = 0,
  |(∇×B)×B − ∇p| ≤ 2,0e-40, |B·∇ψ| ≤ 4,6e-41. **ι = 2 refait par tracé de lignes de champ** (RK4, 4 tours, autour de
  l'axe magnétique réel trouvé comme minimum de ψ) : |ι| = 1,9998 à 2,0000 pour ε 0,3 et 0,6 et trois surfaces
  (le signe dépend de l'orientation des angles). Sur l'axe : ψ ≤ 1,5e-16 (ψ s'annule bien sur l'axe, comme dit p. 3)
  et |B| entre 0,80 et 1,00 : **B ne s'annule pas sur l'axe**, à la différence de Gómez-Serrano. L'axe n'est pas plan
  (z de −0,15 à +0,15 pour ε 0,3 ; −0,30 à +0,30 pour ε 0,6).
- **Hypothèse qui pourrait renverser la conclusion** : Grad excluait lui-même certains cas (symétries ; Issan et al. p. 2 :
  « mirror-reflection symmetry with zero rotational transform »). La famille ι = 2 a des lignes de champ fermées partout,
  comme celle de Gómez-Serrano (« poloidally closed field lines everywhere », Landreman p. 2) : on pourrait objecter que
  ces cas sont dégénérés. L'objection ne renverse pas la conclusion : la seconde famille de Landreman a un ι cisaillé
  « taking on both rational and irrational values » (p. 12), et Landreman précise la portée exacte : contre-exemples
  à « Conjecture 1 in Constantin et al. (2021) or Conjecture 2.5 in Cardona et al. (2025) » (p. 12). **Précision apportée
  à la fiche** : « réfutent la formulation mathématique » s'entend de ces énoncés précis ; la famille ι = 2 seule, à lignes
  fermées, serait un contre-exemple plus faible.
- **Dépassement** : aucune unité plus récente ne contredit la fiche ; T-01 en dépend et peut partir.
- **Verdict** : fiche confirmée, une précision (ci-dessus), aucune correction de chiffre.
