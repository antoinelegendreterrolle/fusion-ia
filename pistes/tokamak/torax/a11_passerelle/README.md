# A-11 — Passerelle PROCESS (0D) → TORAX 2.0.0 (1,5D)

**Statut : provisoire** (la chaîne 0D n'est validée que sur SPARC et ITER ; la couche 1,5D
seulement sur le cas à transport constant de A-10, pas avec QLKNN).

## Ce que fait la passerelle
`passerelle.py` lit un point PROCESS dans le `resultats.jsonl` d'une campagne et le fichier
d'entrée de base, construit une configuration TORAX 2.0.0, la fait tourner et écrit un JSON
(entrées traduites, configuration complète, sorties TORAX, comparaison). `tableau.py` produit
`tableau.md` (tous les chiffres ci-dessous en viennent).

```
python -I pistes/tokamak/torax/a11_passerelle/passerelle.py --campagne 035_base_rr10_grand_tokamak \
    --nom ref --base large_tokamak_rr10_IN.DAT --t_final 100 --sortie grand_tokamak_ref.json
python -I pistes/tokamak/torax/a11_passerelle/passerelle.py --campagne 036_base_rr10_sparc \
    --nom q3_44 --base sparc_rr10_IN.DAT --t_final 8 [--T_top 5] --sortie sparc_q3_44.json
python -I pistes/tokamak/torax/a11_passerelle/tableau.py > pistes/tokamak/torax/a11_passerelle/tableau.md
```
(avec l'interpréteur de `.venv-torax`). Calcul : 15 à 50 s par cas sur la machine de session.

Traduction (détail en tête de `passerelle.py`) : géométrie CHEASE `iterhybrid.mat2cols` remise
à l'échelle (R0, a, B0 de PROCESS ; forme d'ITER hybride) ; densité **prescrite** (profil
PROCESS remis à l'échelle sur ⟨ne⟩) ; Te, Ti **évoluées par QLKNN** entre ρ 0,15 et le haut du
piédestal ; T au haut du piédestal tirée du profil PROCESS ; Ip, chauffage Pinj (gaussienne
centrale, 50 % électrons), bootstrap Sauter, ohmique, fusion, rayonnement (Mavrin, Wesson,
Albajar-Artaud) ; impuretés en rapports n/ne de PROCESS.

## Résultats (point de référence et point de calage SPARC)
Valeurs TORAX : moyenne pondérée en temps sur la seconde moitié du calcul (`tableau.md`).

| | Grand tokamak `ref` (035) PROCESS | TORAX | SPARC `q3_44` (036) PROCESS | TORAX, T_top PROCESS 1,29 keV | TORAX, T_top 5 keV |
|---|---|---|---|---|---|
| Pfus (MW) | 1625 | 1034 (800 – 1253), −36,4 % | 129,2 | 1,781, −98,6 % | 30,08, −76,7 % |
| Q | 21,39 | 13,6, −36,4 % | 9,815 | 0,085 | 2,18 |
| H98 | 1,2 (hypothèse) | 0,879 (0,773 – 0,964) | 1,0 (hypothèse) | 0,285 | 0,797 |
| ⟨Te⟩ (keV) | 13,79 | 10,52, −23,7 % | 6,252 | 1,818 | 5,323 |
| Volume (m³) | 2145 | 2059, −4,0 % | 21,12 | 22,41, +6,1 % | 22,41 |

Sensibilité SPARC au haut du piédestal (ρ 0,9) : T_top 3 / 4 / 5 keV → Pfus 6,90 / 15,09 /
30,08 MW, H98 0,517 / 0,663 / 0,797 (`sparc_q3_44_Ttop*.json`).

## Analyse des écarts (provisoire)
1. **Le piédestal est l'hypothèse 0D la plus fragile.** PROCESS décrit SPARC sans piédestal
   (`i_plasma_pedestal = 0`, profil parabolique αT = 1,5) : à ρ 0,9 ce profil ne vaut que
   1,29 keV. Avec cette condition au bord, le transport raide de QLKNN ne peut pas fournir le
   cœur à 15,6 keV que suppose PROCESS : Te0 4,67 keV, H98 0,285, Pfus divisé par 70. Même
   avec 5 keV au haut du piédestal, H98 reste à 0,80 et Pfus à 30 MW. Cela ne contredit pas
   la publication : Rodriguez-Fernandez et al. 2020 (J. Plasma Phys. 86, doi:10.1017/S0022377820001075,
   [version OSTI](https://www.osti.gov/pages/servlets/purl/1705066), § 3.1.4 et tableau 3)
   obtiennent Q = 9,0 et H98 = 1,0 avec TGLF, un piédestal **EPED** et une densité de
   piédestal ~3e20 m⁻³ (fig. 6b), au lieu de 1,97e20 ici. La passerelle ne reproduit donc pas
   encore leurs entrées (A-11c). **Suite (A-11c, 2026-12-15)** : avec les entrées de l'article (densité et piédestal de la fig. 3b, ICRF 11 MW, composition, dents de scie), Q 11,10 contre 9,0 (+22,7 %) : voir `../a11c_sparc_rf2020/`.
2. **Grand tokamak : H = 1,2 n'est pas retrouvé.** Avec le piédestal PROCESS (5,5 keV à
   ρ 0,94), QLKNN donne H98 0,88 en moyenne (0,77 – 0,96) ; Pfus −36 %, Q −36 %. L'hypothèse
   de confinement de toute la cartographie A-05 (`hfact` 1,2) est au-dessus de ce que prédit
   QLKNN avec ce piédestal ; A-05i a montré ce que coûte un H plus bas (provisoire).
3. **Le cœur ne se stabilise pas dans le grand tokamak** : oscillation de Pfus de 800 à
   1253 MW, période ~15 s, avec q_min ≈ 0,37 (aucun modèle de dents de scie). PROCESS suppose
   q0 = 1. Sans modèle de dents de scie, le profil de courant se creuse sous q = 1 ; le cœur
   est aussi plus piqué que chez PROCESS (Te0 33,2 contre 29,4 keV à l'instant final). À
   traiter avant toute conclusion chiffrée (A-11b). **Suite (A-11b, 2026-12-15)** : l'oscillation vient du xénon à fraction fixe (sans Xe : stationnaire) ; avec dents de scie, Pfus ÷2,4 à composition égale, et effondrement radiatif avec le xénon de PROCESS : voir `../a11b_grand_tokamak_scie/`.
4. Géométrie : volumes à −4,0 % (grand tokamak) et +6,1 % (SPARC) de PROCESS, du fait de la
   forme d'ITER hybride ; écart secondaire face aux points 1 à 3.
5. Rayonnement : TORAX 244,6 MW contre 231,5 MW (PROCESS) pour le grand tokamak, 13,95 contre
   13,96 MW pour SPARC à 3 keV ; cohérent.

## Limites connues
- SPARC : les calculs s'arrêtent au plafond de 20 000 pas (`DID_NOT_REACH_T_FINAL`, pas de
  0,21 ms imposé par χ sur un petit rayon) ; état stationnaire atteint bien avant (Pfus
  constant dès ~1,5 s, ΔW/W < 2e-5 sur les 10 % finaux).
- `current_diffusion_time_reduction_factor` = 200 (comme l'exemple ITER hybride de TORAX)
  pour atteindre l'équilibre du courant en quelques secondes.
- τE et H98 de TORAX sont calculés avec la définition de TORAX (puissance de chauffage nette
  des puits) ; elle peut différer de celle de PROCESS (Ploss) : comparer surtout Pfus, W, ⟨Te⟩.
- Défaut PROCESS `f_nd_plasma_pedestal_greenwald` = 0,85 utilisé pour la densité de piédestal
  du grand tokamak : vérifié dans le source de PROCESS v3.4.2 (A-11b,
  [physics_variables.py](https://github.com/ukaea/PROCESS/blob/v3.4.2/process/data_structure/physics_variables.py), l. 754).
- QLKNN n'a pas été validé seul sur un cas publié dans ce projet (A-10 : transport constant).

## Profil de densité à piédestal avec αn < 1 : lissage par défaut (A-11m, 2026-12-26)
Pour un piédestal (`i_plasma_pedestal = 1`) et `alphan` < 1, la forme PROCESS a une pente infinie en ρ_ped⁻ ;
transmise telle quelle, elle fait basculer QLKNN dans un état TEM qui divise la fusion par 2 (A-11j, artefact :
A-11k, A-11l). `construire()` lisse donc maintenant la densité sur [ρ_a = 0,75, ρ_ped] (`LISSAGE_RHO_A`,
`../a11k_lissage/lissage.profil_lisse` : cubique d'Hermite, même moyenne volumique). Rien ne change pour αn ≥ 1
ni sans piédestal (SPARC, ITER, ARC). Ancienne forme : `construire(..., lissage_rho_a=None)` ou `--forme_brute`.
Les scripts historiques qui prescrivent un αn (`a11i`, `a11j`, `a11k`, `a11l`) appellent explicitement l'ancienne
forme pour rester reproductibles. Contrôles (`../a11m_lissage_defaut/compare.txt`) : `m_c077` à αn 0,5 = A-11k
lissé ρ_a 0,75 au bit près (1634,615051309657 MW) ; à αn 1,0 = A-11h relancé dans la même session au bit près
(1700,9109716921537 MW ; 2,7e-14 du fichier commité de A-11h, bruit entre sessions). Seuil exact entre 0,75 et 0,80
(A-11l) : 0,75 garde une marge.

## Diffusion du courant physique par défaut avec dents de scie (A-11q, 2026-12-28)

`lancer(cfg)` applique maintenant `diffusion_physique_si_scie(cfg)` : quand `cfg['mhd']` contient `sawtooth`, le
facteur `current_diffusion_time_reduction_factor` (200 dans `construire`) vaut 200 jusqu'à 50 s puis 1 (A-11n, A-11p :
le facteur 200 permanent faisait crasher le cœur à chaque pas et sous-estimait la fusion de 11 à 21 %). Sans dents de
scie, rien ne change. `lancer(cfg, diffusion_physique=False)` redonne l'ancien comportement ; les scripts historiques
l'utilisent. Contrôles au bit près : `../a11q_diffusion_defaut/README.md`.
