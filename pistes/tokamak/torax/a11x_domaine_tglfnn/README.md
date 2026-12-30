# A-11x — TGLFNN-UKAEA « multimachine » est-il dans son domaine sur SPARC ?

**Question (DESK, A-11x)** : en A-11u, le substitut neuronal de TGLF fourni avec TORAX 2.0.0
(TGLFNN-UKAEA « multimachine », poids 3.2.1 `MultiMachineHyper_1Aug25`, paquet `tglfnn_ukaea` 0.3.0) donne
sur SPARC (géométrie publiée) Q(EPED) 5,42 (−40 % contre 9,05 publié) mais un rapport Q(1/2)/Q(EPED) 0,241.
Les entrées du réseau sur SPARC sont-elles dans son domaine d'entraînement ? Le témoin est-il utilisable ?

Résultat **provisoire** (règle 3). Tous les chiffres viennent de `analyse.txt` (produit par `analyse.py`).

## Sources des bornes
- **Zanisi et al., « STEP and multimachine TGLF neural surrogates », IAEA FEC 2025 (IAEA-CN-392, ID 13368),
  [manuscrit](https://conferences.iaea.org/event/392/papers/36059/files/13368-IAEA_FEC_2025_manuscript.pdf),
  § 2.1 p. 3** (mot pour mot) : « The same dimensions and ranges are spanned in this work with LHS. See
  Table 1 in [12] for more details. Shafranov shift (∆), triangularity (δ) and elongation (κ) […] are also
  added as dimensions, with ∆ ∈ [−0.3, 0], δ ∈ [−0.2, 0.2] and κ ∈ [1.2, 1.5]. » ; ExB shear ∈ [−0.2, 0.2] ;
  « RMAJ_LOC = Rmaj/a is set to 3 » ; « RMIN_LOC = r/a ∈ [0, 1] » ; coupe des flux à |q| < 200 GB, qui
  « mostly affects regions of the space with high gradients, higher radial locations, high ion-to-electron
  temperature ratio, low collisionality and high safety factors. Regions of low magnetic shear are
  discarded, while distributions in poloidal shaping and ExB shear are unaffected. » Limites du modèle :
  ni transport d'impuretés, ni effets électromagnétiques, ni moment (même page).
- **[12] = van de Plassche et al., Phys. Plasmas 27, 022310 (2020), [arXiv:1911.05617](https://arxiv.org/abs/1911.05617),
  tableau I p. 2** : q 0,66-15 ; ŝ −1 à 5 ; Ti/Te 0,25-2,5 ; Zeff 1-3 ; R/LT 0-14 ; R/Ln −5 à 6 ;
  ν* 1e-5 à 1 ; r/R 0,03-0,33.
- **Normalisations du réseau** (moyenne μ et écart-type σ des entrées, dans
  `tglfnn_ukaea/weights/multimachine/3.2.1.npz`) : bornes « uniformes équivalentes » μ ± √3σ.
  Elles retrouvent exactement ∆ [−0,299 ; 0,001], ExB [−0,201 ; 0,201], Zeff [1 ; 3], et donnent
  κ [0,998 ; 1,50] (le manuscrit écrit [1,2 ; 1,5] ; la borne haute, seule utile ici, est la même) et
  δ [−0,205 ; 0,295]. **Les gradients ne sont pas dans les bornes de [12] converties** : en unités a/L
  de TGLF (R/a = 3), [12] donnerait a/LT ≤ 4,7, mais μ ± √3σ donne ≤ 20,8 et les 64 points de référence
  du paquet montent à 22,5 ; la figure 1 du manuscrit montre aussi des gradients jusqu'à ≈ 20. Les
  « mêmes plages » ne sont donc pas littérales pour les gradients ; on retient pour eux l'enveloppe
  empirique (choix réversible) et on ne les compte pas dans le critère publié.

## Méthode
- `cas_x.py` : enveloppe de `../a11u_coeur_bord/cas_u.py` (aucun script existant modifié) qui renvoie, à
  chaque appel du réseau, ses 13 entrées et ses sorties [moyenne, variance] (`jax.debug.callback`) ; on
  moyenne les 25 % derniers appels (fenêtre 8-14 s) face par face → `entrees_*.npz`.
  `lancer.sh` : 4 calculs TORAX (~25 s chacun). **Tant que la PR #9 n'est pas fusionnée**, extraire
  d'abord `git checkout origin/claude/a11d-geometrie-sparc -- pistes/tokamak/torax/a11d_geometrie_sparc`
  (ne pas le commiter sur `main`).
- Faces gardées : ρ 0,16-0,92 (20 faces), la plage du modèle de transport (0,15-0,94).
- Test de l'extrapolation : `A11X_BORNER=1` plafonne κ à 1,5 et δ à 0,2 avant l'appel au réseau
  (`x14`, `x15`).

## Contrôles
- `x13` redonne Q 1.3079587063450822, **identique au bit près** à `u13` (A-11u). `x12` : 5.423495135827348
  contre 5.4234951358306835 pour `u12`, écart relatif −6,1e-13 (l'appel de rappel change la compilation
  JAX ; sans effet).

## Résultats (`analyse.txt`)
1. **Dans le domaine pour 75 % des faces** (15/20, ρ ≤ 0,72), aux deux hauteurs de piédestal. Les 5 faces
   ρ 0,76-0,92 sortent des bornes publiées **par la forme seulement** : κ 1,52-1,65 (borne 1,5) ; δ 0,228 et
   0,268 à ρ 0,88 et 0,92 (borne 0,2, mais dans l'enveloppe des normalisations, 0,295). Toutes les autres
   entrées sont dans les bornes : q 0,99-3,0 ; ŝ (définition TGLFNN) 0,02-4,96 ; Ti/Te 0,98-1,13 ;
   Zeff 1,46-1,49 ; ∆ −0,144 à −0,022 ; a/LT ≤ 3,3 et a/Ln 0,19-1,05 (bas de la plage d'entraînement) ;
   XNUE 0,016-0,28 ; ExB 0 (TORAX ne fournit pas de rotation). Écart normalisé |z| ≤ 2,8, porté par κ.
2. **L'extrapolation ne pèse pas sur Q** : κ et δ plafonnés, le flux de chaleur ionique baisse de 18-25 %
   sur les deux dernières faces seulement, et Q passe de 5,423 à **5,493 (+1,3 %)** au point EPED,
   de 1,308 à 1,325 à T_ped/2 ; **rapport Q(1/2)/Q(EPED) 0,241 dans les deux cas** (publié 0,339).
3. **Incertitude du réseau** (variance des 5 membres de l'ensemble + variance prédite) : σ/|moyenne| du
   flux ionique médian 0,68 sur les faces à |q_i| > 1 GB au point EPED, 0,39 à T_ped/2, contre 0,36 sur
   les 64 points de référence du paquet. Au point EPED, SPARC est près du seuil (flux 0,25-6,7 GB) :
   le réseau y est deux fois moins sûr de lui qu'en moyenne.

## Décision
TGLFNN-UKAEA « multimachine » est **dans son domaine documenté sur SPARC, sauf la forme au bord
(ρ ≥ 0,76), et cette extrapolation ne change Q que de 1,3 %**. Son Q(EPED) bas (−40 %) n'est donc pas un
artefact de domaine : il vient du modèle lui-même (substitut de TGLF SAT2 sans effets électromagnétiques
ni cisaillement ExB, d'après le manuscrit ; incertitude du réseau doublée au point EPED). **Le témoin
reste utilisable pour la sensibilité relative** (rapport 0,241, et la comparaison des pentes de A-11u,
1,475 → 1,979 sur ρ 0,5-0,94, n'a pas à être refaite), **pas en valeur absolue** (Q, profils absolus).
La conclusion de A-11u (publié encadré par QLKNN 0,145 et le témoin sans seuil 0,520, TGLFNN 0,241)
tient.
