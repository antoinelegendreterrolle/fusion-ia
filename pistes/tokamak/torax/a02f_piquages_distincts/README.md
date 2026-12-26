# A-02f — SPARC : le H98 ≈ 1,10 avec ne et ni piqués différemment tient-il hors du modèle à la main ?

Unité A-02f (DESK), 2026-12-26. Second outil : **TORAX 2.0.0** (`bash scripts/setup.sh torax`), utilisé comme
calculateur 0D/1D à profils prescrits (aucune équation de transport résolue). 3 calculs (un par jeu de piquages),
chacun balayant ⟨T⟩ de 5 à 9 keV par pas de 0,125 keV dans le temps (un pas de temps = un point).

## Question
Le modèle à la main de A-02d (`../../calculs/a02d_convention_popcon/conventions_q.txt`, fin du fichier) dit qu'en
convention cohérente (W intégré sur les profils, densité ligne dans IPB98, P_loss = P_in − P_rad), le point publié de
SPARC (Pfus 140 MW à P_RF 11,1 + P_ohm 1,7 MW) demande **H98 1,100** avec les piquages publiés distincts (ν_ne 1,43,
ν_ni 1,33), contre 1,082 / 1,057 avec un seul piquage (1,33 / 1,43). PROCESS (061, A-02e) n'a qu'un profil de densité
et trouve 1,0657 / 1,0416 pour un seul piquage ; l'analyse de 061 estimait ≈ 1,08 pour les piquages distincts.

## Méthode (`calcul.py`, en-tête détaillé)
- Entrées du mémo Body, Hasse & Creely 2023 ([arXiv:2311.05016](https://arxiv.org/abs/2311.05016), tableau p. 4),
  comme le modèle à la main : R0 1,85 m, ε 0,3081, κ 1,75, B0 12,2 T, Ip 8,7 MA, ⟨ne⟩ 3,1e20, n_DT/ne 0,85, ν_T 2,5,
  profils paraboliques, P_rad = 2,25 × bremsstrahlung (ici celui de TORAX).
- Géométrie circulaire de TORAX avec correction d'élongation (V 20,762 m³ contre 21,123 m³ de PROCESS dans le modèle
  à la main) ; ions D-T + béryllium par quasi-neutralité (Zeff ≈ 1,45) ; n_DT/ne imposé par un profil de Zeff,
  plafonné à 0,99 au bord (ρ > 0,95) quand ν_ne ≠ ν_ni.
- Deux façons de prescrire les profils : `--poids main` (formes (1 − ρ²)^(ν−1) du modèle à la main, qui supposent
  dV ∝ ρ dρ) et `--poids torax` (exposants résolus pour que pic / moyenne volumique de TORAX = ν). **La seconde est
  le résultat retenu** : elle respecte les piquages et ⟨ne⟩ publiés dans la géométrie de TORAX (contrôle : pics/moyennes
  1,4306 / 1,3337 / 2,4994, ⟨ne⟩ 3,11e20, n_DT/ne 0,848 ; la première donne ⟨ne⟩ 2,97e20 et ν_ne 1,498).
- H98 requis = (W / P_loss) / τ98(P_loss), avec la loi IPB98(y,2) de TORAX (`torax/_src/physics/scaling_laws.py`)
  réévaluée à P_loss par τ98 ∝ P^−0,69 (τ98 et P_loss de TORAX lus dans ses sorties : tau_E / H98, W / tau_E).
  Contrôle : cette loi redonne la formule écrite à la main à 0,11 % (`decomposition.txt`, l. 1).
- Fusion calée comme dans A-02d (×1,0077 pour que le point publié, ⟨T⟩ 7,3 keV, donne 140 MW), et sans calage.

## Résultats (`calcul_torax.txt`, résumé en fin de fichier ; détail `calcul_torax.json`)
| Piquages (ne / ni) | TORAX, P_in − P_rad, calé | sans calage | TORAX, P_in, calé | main (A-02d) | PROCESS (061) |
|---|---|---|---|---|---|
| **1,43 / 1,33 (publiés)** | **1,0668** | 1,0711 | 0,9568 | 1,100 | — |
| 1,33 / 1,33 | 1,0434 | 1,0476 | 0,9484 | 1,082 | 1,0657 |
| 1,43 / 1,43 | 1,0165 | 1,0204 | 0,9203 | 1,057 | 1,0416 |

- **L'effet des piquages distincts est confirmé** : distincts / unique 1,33 = 1,0224 (main 1,0166), distincts /
  unique 1,43 = 1,0496 (main 1,0407). L'ordre des trois cas est le même dans les deux outils.
- **Le niveau absolu est plus bas de 0,035 à 0,040** dans TORAX pour les trois cas. Décomposition au point publié
  (`decomposition.py` → `decomposition.txt`) : W −1,75 % (le volume de la géométrie circulaire, −1,71 % ; densité
  d'énergie identique à 0,04 % près), densité ligne +2,5 % (n̄/⟨ne⟩ 1,180 contre 1,155 : même pic/moyenne, mais profil
  plus large dans la géométrie de TORAX), soit −1,0 % sur H, P_loss −0,2 %. Produit 0,9710 : 1,100 × 0,9710 = 1,0681,
  contre 1,0668 calculé. Ramené au volume de PROCESS (21,123 m³), le H98 requis serait ≈ 1,085.
- Avec la convention retenue par le projet (P_in, A-02g) : **0,957** (modèle à la main 0,985,
  `../../calculs/a02d_convention_popcon/variante_p_in.txt`).
- Appliquer les rapports de TORAX aux valeurs de PROCESS (061) donne pour les piquages distincts 1,0657 × 1,0224 =
  1,090 et 1,0416 × 1,0496 = 1,093 : entre l'estimation corrigée ≈ 1,08 de 061 et le 1,100 à la main.

## Conclusion
Le « H98 ≈ 1,10 » du modèle à la main tient à **3 % près** dans un second outil : **1,067** dans la géométrie de
TORAX (1,085 au volume de PROCESS ; 1,09 en transposant les rapports de TORAX aux valeurs de PROCESS). Les piquages
distincts publiés demandent bien 2 à 5 % de confinement de plus qu'un piquage unique. Dans la convention de la base
d'IPB98 (P_in), le point publié de SPARC demande H98 ≈ 0,96 (0,957 TORAX, 0,985 main, 0,943-0,969 PROCESS à un seul
piquage d'après A-02g) : un H-mode moyen. Pas de désaccord avec une publication : pas de PR.

## Limites
- Profils paraboliques et 2,25 × bremsstrahlung (hypothèses du mémo, pas d'une prédiction physique).
- Géométrie circulaire (pas la forme de SPARC, κ 1,97 et δ 0,54 à la séparatrice d'après le README de A-11c) ; la loi
  IPB98 de TORAX prend κ_a = surface / (π a²), qui vaut ici 1,7525 (contrôle de la loi).
- n_DT/ne plafonné à 0,99 au bord pour les piquages distincts (part du volume au-delà de ρ 0,95 ≈ 10 %, où T < 3 % du
  pic) : effet sur W des ions négligeable, non chiffré séparément.

## Reproduire
```
bash scripts/setup.sh torax
.venv-torax/bin/python -I pistes/tokamak/torax/a02f_piquages_distincts/calcul.py --poids torax > pistes/tokamak/torax/a02f_piquages_distincts/calcul_torax.txt
.venv-torax/bin/python -I pistes/tokamak/torax/a02f_piquages_distincts/calcul.py --poids main  > pistes/tokamak/torax/a02f_piquages_distincts/calcul_main.txt
cd pistes/tokamak/torax/a02f_piquages_distincts && python3 -I decomposition.py > decomposition.txt
```
Durée : ≈ 11 s pour le premier calcul (compilation), 0,2 s pour les suivants.
