# A-11u — SPARC : d'où vient l'excès de sensibilité de Q au piédestal ?

**Question (DESK, A-11u)** : avec la géométrie publiée de SPARC (A-11d, PR #9), TORAX + QLKNN donne
Q(1/2)/Q(EPED) = 0,145 contre 0,339 pour TRANSP + TGLF (fig. 6(c) de Rodriguez-Fernandez et al. 2020,
doi:10.1017/S0022377820001075). Quelle part de l'écart vient du cœur (ρ < 0,5), quelle part du bord du
cœur (0,5-0,94) ? Un modèle de transport sans seuil, avec et sans dents de scie, est-il moins sensible ?
L'ETG y est-il pour quelque chose ?

Résultat **provisoire** (règle 3 : chaîne TORAX validée sur ITER L-mode, A-10, pas sur un SPARC H-mode).
Tous les chiffres ci-dessous viennent de `analyse.txt` (produit par `analyse.py`).

## Fichiers
- `cas_u.py` : enveloppe de `../a11w_sensibilite_piedestal/cas_w.py` (aucun script existant modifié) ;
  `--transport qlknn|sans_etg|bgb|tglfnn`, `--mult_bgb`, et garde les profils moyennés sur 8-14 s
  (T_e, T_i, n_e, q, chi turbulents, dV/dρ). **Tant que la PR #9 n'est pas fusionnée**, extraire d'abord
  `git checkout origin/claude/a11d-geometrie-sparc -- pistes/tokamak/torax/a11d_geometrie_sparc`
  (ne pas le commiter sur `main`).
- `lancer.sh` : 13 calculs TORAX 2.0.0 (réglages de `d1`/`d2` de A-11d), ~20-50 s chacun.
- `serie_u*.json` : sorties ; `analyse.py` → `analyse.txt`.

## Contrôles
- `u2_qlknn_f050` redonne Q 1.28994081441337 et `u1_qlknn_f100` Q 8.88486833575608, **identiques au bit
  près** à `d2` et `d1` de A-11d (`../a11d_geometrie_sparc/serie_d*.json`, branche de la PR #9).
- Substitut de fusion (∫ n_e² ⟨σv⟩(T_i) dV, Bosch-Hale comme TORAX) : rapports Pfus 0,3788 / 0,1743
  contre 0,3790 / 0,1745 pour TORAX (`analyse.txt` § 4) : il suffit pour partager l'écart.

## Choix de construction (réversibles)
- **Témoin sans seuil** : Bohm-gyroBohm de TORAX 2.0.0 sur la même plage que QLKNN (ρ 0,15-0,94, même
  patch central), les quatre coefficients multipliés par 1,2 pour retrouver Q(EPED) de QLKNN (8,914
  contre 8,885). Étalonnage : ×1,0 donne Q 10,98, ×1,3 donne 8,12 (`MB=1.0` ou `MB=1.3 bash lancer.sh
  u6_bgb_f100` ; sorties non gardées, seule la valeur 1,2 sert).
- **Second témoin** : TGLFNN-UKAEA « multimachine » (substitut neuronal de TGLF, le modèle de l'article),
  poids fournis avec TORAX 2.0.0 (paquet `tglfnn_ukaea` 0.3.0), réglages par défaut, sans étalonnage.
- **Partage cœur / bord** : T(ρ) = T(0,94)·exp(∫ρ^0,94 L), L = −d ln T/dρ ; profils T_i hybrides (L de
  TORAX ou de TRANSP dans chaque zone, même haut de piédestal), partage de ln(Pfus TORAX/Pfus publié)
  par la moyenne des deux ordres de substitution.

## Résultats

**1. Rapport Q(1/2)/Q(EPED)** (`analyse.txt` § 2 ; publié 0,3386)

| transport | Q(EPED) | Q(1/2) | rapport |
|---|---|---|---|
| QLKNN (référence) | 8,885 | 1,290 | 0,145 |
| QLKNN sans ETG | 8,889 | 1,291 | 0,145 |
| QLKNN sans dents de scie | 11,915 | 2,553 | 0,214 |
| TGLFNN-UKAEA | 5,423 | 1,308 | 0,241 |
| **Bohm-gyroBohm ×1,2 (sans seuil)** | 8,914 | 4,632 | **0,520** |
| Bohm-gyroBohm ×1,2 sans dents de scie | 11,465 | 8,556 | 0,746 |

- **L'ETG ne joue aucun rôle** (rapport 0,1453 contre 0,1452).
- **Le témoin sans seuil est moins sensible que l'article** (0,520 > 0,339), QLKNN beaucoup plus
  (0,145) : la valeur publiée est encadrée par un modèle raide à seuil et un modèle sans seuil.
  L'excès de sensibilité vient donc bien de la raideur du transport (seuil de QLKNN), pas de la passerelle
  (géométrie, densité, sources : identiques dans tous les calculs).
- TGLFNN-UKAEA, plus proche de la physique de l'article, est moins raide que QLKNN (0,241) mais reste
  sous le publié, et donne un Q(EPED) bas (5,42, −40 % ; domaine d'entraînement non vérifié pour SPARC :
  voir A-11x).

**2. Où se creuse l'écart ?** (`analyse.txt` § 3, T_i ; −d ln T/dρ moyen)

| | 0,15-0,5 EPED → 1/2 | 0,5-0,94 EPED → 1/2 |
|---|---|---|
| TRANSP + TGLF (publié) | 1,706 → 2,111 | 1,829 → 2,471 (+35 %) |
| TORAX + QLKNN | 1,123 → 1,173 | 1,987 → 2,078 (+5 %) |
| TORAX + TGLFNN-UKAEA | 1,367 → 1,426 | 1,475 → 1,979 (+34 %) |
| TORAX + Bohm-gyroBohm | 1,736 → 1,878 | 1,799 → 2,714 (+51 %) |

Dans l'article, quand le piédestal baisse, la pente logarithmique de T augmente dans 0,5-0,94 : le cœur
compense en partie. QLKNN la garde presque constante (comportement d'un gradient critique), d'où une
température centrale proportionnelle au piédestal. TGLFNN et le témoin sans seuil reproduisent la hausse.

**3. Partage chiffré** (`analyse.txt` § 4) : à T_ped/2, Pfus TORAX/publié = 0,418 à haut de piédestal
égal (ln −0,873 = cœur −0,413 + bord du cœur −0,460) ; au point EPED, 1,043 (cœur −0,123, bord du cœur
+0,165 : les deux se compensent). Sur le rapport (1/2)/(EPED) : ln −0,915 (Pfus ×0,400) =
**bord du cœur 0,5-0,94 : 68 %** + **cœur ρ < 0,5 : 32 %**. À 2/3 : 0,656 (cœur 70 % de l'écart). Le partage dépend de ce que l'on
mesure : sur l'écart absolu à 1/2, c'est moitié-moitié (47 % cœur, 53 % bord du cœur) ; sur la
**sensibilité** (le rapport), le bord du cœur domine, parce qu'au point EPED TORAX compense déjà un cœur
trop plat par un bord du cœur plus raide.

**4. Dents de scie** (`analyse.txt` § 5) : le rayon de q = 1 bouge peu quand le piédestal baisse
(QLKNN 0,232 → 0,248, inversion 0,190 → 0,191) mais la période raccourcit (0,293 → 0,074 s) ; sans
dents de scie, q0 tombe à 0,41-0,46 et q = 1 à ρ 0,47-0,50. Le cœur de TORAX est plus plat que celui de
TRANSP dans **tous** les modèles avec dents de scie (pente 0,15-0,5 : 1,12-1,74 contre 1,71-2,11) :
la part « cœur » (32 %) est cohérente avec l'effet des dents de scie mesuré en A-11w (un tiers).

## Conclusion (provisoire)
L'excès de sensibilité de TORAX au piédestal de SPARC (le rapport) vient pour deux tiers de la raideur de
QLKNN dans la zone 0,5-0,94 (gradient logarithmique figé au seuil quand le piédestal baisse) et pour un tiers du
cœur aplati par le modèle de dents de scie. Un modèle sans seuil est moins sensible que l'article,
TGLFNN-UKAEA un peu plus que lui ; ni l'ETG ni la passerelle ne sont en cause. Conséquence pour le
projet : les prédictions TORAX + QLKNN à piédestal dégradé (perte de Q) sont pessimistes d'un facteur
≈ 2,3 sur le rapport par rapport à TGLF ; à piédestal nominal, l'écart est faible (−2 %).
