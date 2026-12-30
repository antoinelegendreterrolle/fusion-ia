# A-11d — Géométrie de SPARC dans la passerelle TORAX (provisoire)

**Question (DESK, A-11d)** : jusqu'ici, la passerelle donnait à TORAX la forme d'ITER hybride remise à
l'échelle de SPARC (A-11c) ; q95 en sortait à 4,0-4,1 (≈ 3,4 publié) et f_bootstrap à 0,18-0,20 (≈ 0,12).
Avec un équilibre de SPARC publié, que devient Q au point nominal (EPED) et à T_ped/2 (fig. 6c de
Rodriguez-Fernandez et al. 2020, doi:10.1017/S0022377820001075) ?

**Statut : provisoire** (règle 3 ; transport QLKNN contre TGLF-SAT1 dans l'article ; modèle de dents de
scie « simple », pas Porcelli). Résultat en désaccord avec la publication à T_ped/2 : PR
`[À VÉRIFIER PAR ANTOINE]`, contre-expertise à faire par une autre exécution.

> **Relecture (A-11v, contre-expertise par une autre exécution, 2026-12-30) : résultat CONFIRMÉ.**
> Scripts et sorties dans `relecture/` (`sources.sh` → `sources.txt`, `chiffres.py` → `chiffres.txt`,
> `volume_piedestal.py` → `volume_piedestal.txt`, `passerelle_effet.py` → `passerelle_effet.txt`, `lancer.sh` → 4 séries `serie_r*.json`).
>
> 1. **Sources mot pour mot.** (a) Fichiers retéléchargés au commit `5b913b8216d05346b22e2e1e87c2ff100761613f` :
>    sha256 identiques à `geo/` (équilibre `6299e73a…85c6`, POPCON `a9962084…b36e`) ; README du dépôt, ligne 64 :
>    « Initial file list released consistent with figures and data used in the Journal of Plasma Physics 2020
>    publications. » (`sources.txt`). (b) Rodriguez-Fernandez et al. 2020, J. Plasma Phys. 86, 865860503
>    (PDF OSTI 1705066), p. 2, tableau 1 : « R0 1.85 m, a 0.57 m, BT 12.2 T, Ip 8.7 MA, κsep 1.97, δsep 0.54,
>    PICRF 11 MW, fG 0.37 » ; p. 13 : « Figure 6(c) shows that, provided H-mode operation can be sustained at the
>    same auxiliary input power, Q > 2 can still be achieved […] at 50 % from the peeling-ballooning stability
>    pressure limit (which results in H98,y2 […] = 0.75 […]) ». Q 9,047 / 3,063 : relecture de la fig. 6(c) dans
>    A-11e (`../a11e_piedestal/README.md`, encadré). (c) Frontière du fichier κ 1,955 (−0,8 % de 1,97), δ moyen
>    (0,561 + 0,491)/2 = 0,526 (−2,6 % de 0,54) : compatible ; le POPCON du dépôt redonne 1,97 / 0,54 (`sources.txt`).
> 2. **Chiffres refaits.** `d2` relancé (`r2_sparc_ttop12_refait`) : Q 1,28994081441337, **identique au bit près**.
>    Q moyens par trapèzes (code indépendant de `tableau.py`) : `d1` 8,8823, `d2` 1,2894 (écarts −0,03 / −0,04 %
>    à la somme pondérée de `cas_n.py`) ; rapport 0,1452 (`chiffres.txt`). Convention du flux refaite **sans contour**,
>    par Grad-Shafranov : Δ*ψ / (−μ0R²p′ − FF′) = 0,995 (médiane sur 709 points, 10-90 % : 0,976-1,000) — 1 attendu
>    pour un flux par radian, 2π pour des Wb ; ∫ jφ dA = 8,81 MA (8,70 dans le fichier) : la conclusion de
>    `verif_eqdsk.py` (flux par radian) tient.
> 3. **Hypothèses qui pourraient renverser, chiffrées** (`chiffres.txt`, `volume_piedestal.txt`, `passerelle_effet.txt`) :
>    (a) courant non stationnaire : fenêtre 24-30 s → Q 8,857 (EPED, −2,1 %) et 1,299 (T_ped/2, −57,6 %),
>    rapport **0,147** ; (b) position du piédestal : T_top 4,287 / 2,143 keV et n_top 2,869e20 m⁻³ appliqués à
>    ρ 0,94 dans les deux géométries ; fraction du volume sous ρ 0,94 : 0,897 (SPARC) contre 0,903 (ITER remise à
>    l'échelle), r/a au plan médian 0,964 contre 0,961 : le piédestal n'est pas déplacé ; (c) surface de bord :
>    `d2` à lsf 0,998 → Q 1,478 (−51,8 %), rapport avec `d9` **0,149** ; (d) PR dépassée ? Aucun fichier de
>    `pistes/tokamak/torax/` n'a changé sur `main` depuis la base de la branche ; la configuration construite est
>    identique pour un lissage 0,75, 0,575 (A-11s) ou nul (`cas_rf2020` remplace la densité), et `cas_n.py`
>    appelle `lancer(..., diffusion_physique=False)` avec son propre calendrier (A-11q sans effet) ;
>    (e) convention de Q : Pfus / P_ICRF seul (P_ohm monte de 1,14 à 3,59 MW à T_ped/2) → 9,80 / 1,71,
>    rapport **0,175**. Aucune de ces variantes ne remonte le rapport au-dessus de 0,18 (publié 0,339).
> 4. **Conclusion.** Le constat de la PR tient : Q nominal retrouvé à −2,1 / +9,4 % (fenêtre, surface de bord),
>    rapport Q(1/2)/Q(EPED) 0,145-0,175 selon la variante, contre 0,339 publié. Reste **provisoire** (règle 3 :
>    QLKNN au lieu de TGLF, une seule source d'équilibre). Condition de fusion du DESK (A-11v, point 5) remplie.

## Source de l'équilibre
Dépôt public de Commonwealth Fusion Systems **SPARCPublic** (https://github.com/cfs-energy/SPARCPublic,
licence MIT, copie dans `geo/LICENSE_SPARCPublic`), commit `5b913b8216d05346b22e2e1e87c2ff100761613f`
(3 oct. 2024), dossier `PrimaryReferenceDischarge` :
- `geo/SPARC_DN_PRD_freegs_20221013.geqdsk` = fichier « 2 - SPARC_DN_PRD_freegs_20221013 » (équilibre
  double nul de la décharge de référence, calculé par FreeGS) ;
- `geo/PRD_POPCON_20221013.csv` = fichier « 1 - » (paramètres 0D : R 1,85 m, a 0,57 m, Ip 8,7 MA,
  κ_sep 1,97, δ_sep 0,54, Pfus 141 MW, P_RF 11,1 MW).
Le README du dépôt dit ces fichiers « consistent with figures and data used in the Journal of Plasma
Physics 2020 publications » (version 0.1.0, 13 oct. 2022).

Mention demandée par le dépôt : « The information, data, or work presented herein builds on the SPARC
primary reference discharge and X-point target discharge data provided by Commonwealth Fusion Systems. »

## Contrôles du fichier (`verif_eqdsk.py` → `verif_eqdsk.txt`)
- Frontière écrite : R0 1,8508 m, a 0,5699 m, κ 1,955, δ haut 0,561, δ bas 0,491 ; B0 à 1,85 m 12,157 T ;
  Ip 8,700 MA.
- Flux **par radian** (COCOS 1-8) : la loi d'Ampère sur la surface ψN 0,95 donne 8,694 MA avec ψ par
  radian, 1,384 MA avec ψ/2π. La bibliothèque `eqdsk` (dépendance de TORAX) l'identifie comme COCOS 7
  ou 8 : `cas_d.py` prend 7 ; avec 8 (`d3`) le calcul est identique au bit près.
- La grille ψ (129 × 129, pas 2,7 cm) est trop grossière pour TORAX : sa recherche de surfaces est limitée
  à la boîte de la frontière ± 1 cm, et au-delà de ψN ≈ 0,97 les contours coupés au bord de la boîte ne se
  referment plus (erreur « No closed contour »). Raffinement ×4 (`target_psi_grid_resolution` 516).
- `last_surface_factor` (surface de TORAX prise pour bord du plasma, en fraction du flux de frontière) :
  0,99 par défaut ; 0,995 et 0,998 en sensibilité. Plus il est proche de 1, plus le bord est allongé et
  triangulaire (κ 1,83 / 1,87 / 1,92 aux surfaces ψN 0,99 / 0,995 / 0,999, `verif_eqdsk.txt`).

## Calculs (`cas_d.py`, 10 calculs TORAX 2.0.0, `tableau.py` → `tableau.txt`)
Calcul de A-11n (`../a11n_scie/cas_n.py` : entrées de l'article par `../a11c_sparc_rf2020/cas_rf2020.py`,
dents de scie « simple », facteur de diffusion du courant 200 jusqu'à 4 s puis 1, fenêtre 8-14 s),
seule la géométrie change.

| calcul | géométrie | T_ped | Q moyen | écart au publié | H98 | q95 | f_bs | V (m³) |
|---|---|---|---|---|---|---|---|---|
| `d0` (= A-11n `n4`, bit près) | ITER remise à l'échelle | EPED | 12,140 | +34,2 % | 1,099 | 4,09 | 0,191 | 22,42 |
| `d1` | **SPARC**, lsf 0,99 | EPED | **8,885** | **−1,8 %** | 1,070 | 3,25 | 0,155 | 19,25 |
| `d4` | SPARC, lsf 0,995 | EPED | 9,496 | +5,0 % | 1,082 | 3,35 | 0,163 | 19,51 |
| `d9` | SPARC, lsf 0,998 | EPED | 9,895 | +9,4 % | 1,088 | 3,41 | 0,170 | 19,67 |
| `d5` | SPARC, s_critical 0,1 | EPED | 8,741 | −3,4 % | 1,072 | 3,24 | 0,153 | 19,25 |
| `d6` (= A-11n `n5`, bit près) | ITER remise à l'échelle | 1/2 | 2,222 | −27,5 % | 0,709 | 4,00 | 0,091 | 22,42 |
| `d2` | **SPARC**, lsf 0,99 | 1/2 | **1,290** | **−57,9 %** | 0,649 | 3,20 | 0,073 | 19,25 |
| `d7` | SPARC, lsf 0,995 | 1/2 | 1,370 | −55,3 % | 0,659 | 3,29 | 0,076 | 19,51 |
| `d8` | SPARC, s_critical 0,1 | 1/2 | 1,240 | −59,5 % | 0,651 | 3,17 | 0,071 | 19,25 |

Publié (fig. 6c, relu dans A-11e) : Q 9,047 (EPED), 3,063 (T_ped/2) ; H98 1,047 / 0,754 ; q95 ≈ 3,4.

## Ce qui a été trouvé
1. **Au point nominal, la géométrie de SPARC referme l'écart** : Q 8,88-9,90 selon la surface de bord
   (−1,8 % à +9,4 %), contre +34,2 % avec la forme d'ITER remise à l'échelle. q95 passe de 4,09 à
   3,25-3,41 (≈ 3,4 publié) et f_bootstrap de 0,19 à 0,155-0,170 (≈ 0,12 publié). La forme d'ITER
   remise à l'échelle donnait 16 % de volume en trop (22,42 contre 19,25 m³).
2. **À T_ped/2, l'écart se creuse** : Q 1,24-1,37, soit **−55 à −60 %** du publié (3,063), contre
   −27,5 % avec l'ancienne forme. Le rapport Q(1/2)/Q(EPED) tombe à **0,142-0,145**, contre 0,183
   (ancienne forme) et **0,339 publié** : avec la bonne géométrie, TORAX + QLKNN est 2,3 fois plus
   sensible au piédestal que TRANSP + TGLF dans l'article. H98 à T_ped/2 : 0,65-0,66 contre 0,754.
3. La conclusion d'A-11n (« à T_ped/2 l'écart repasse sous le seuil de 30 % ») ne tenait qu'avec la
   forme d'ITER remise à l'échelle, dont l'excès de volume et de q95 compensait en partie : elle tombe.
   Ce qui reste robuste, et s'aggrave, c'est le rapport Q(1/2)/Q(EPED) trop bas.
4. Dents de scie : période 0,29-0,32 s au point EPED avec s_critical 0,05 (0,67 s avec 0,1), contre
   ≈ 1 s cité par le DESK ; rayon d'inversion ρ 0,19-0,22, inchangé par la géométrie (r/a ≈ 0,5 cité) :
   la géométrie n'explique pas le petit rayon d'inversion (A-11n, point 5).

## Limites
- Une seule source d'équilibre (FreeGS, frontière fixe) ; la surface de bord retenue (lsf) et s_critical changent Q
  de −1,6 % à +11,4 % autour de `d1` au point EPED, et de −3,9 % à +6,2 % autour de `d2` à T_ped/2 ; le rapport 0,14 n'en dépend pas (0,145 / 0,144).
- Les profils de pression et de courant du fichier ne sont pas utilisés (TORAX ne prend que les
  surfaces) ; q95 de TORAX est à ρ toroïdal 0,95 (q du fichier à ψN 0,95 : 3,01).
- Fenêtre 8-14 s : le courant n'est pas stationnaire (temps résistif ≫ 10 s, A-11n).
- Toujours QLKNN (pas TGLF) et le modèle de dents de scie « simple » ; un seul couple de points de la
  fig. 6c.

## Suite proposée
- Contre-expertise de la PR (autre exécution).
- A-11u : pourquoi TORAX + QLKNN est-il 2,3 fois trop sensible au piédestal ? Comparer les profils de
  `d2` aux profils dégradés de la fig. 6(d) (déjà lus en vecteurs dans A-11e), séparer cœur (sous ρ 0,5)
  et bord, et tester un modèle de transport sans seuil (ex. Bohm-gyroBohm de TORAX) comme témoin.
- Utiliser cette géométrie par défaut pour les cas SPARC de la passerelle (A-11c, A-12*) ; les
  conclusions qui citent Q de SPARC avec la forme d'ITER sont à annoter.
