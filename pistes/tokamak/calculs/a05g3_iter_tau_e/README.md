# A-05g3 — ITER : décomposition de τE (−7 %) et conventions de ⟨Te⟩ et de densité

Calcul à la main du 2026-12-23, **provisoire** (règle 3). Script `decomposition.py`, sortie
`decomposition.txt` (`python3 -I decomposition.py > decomposition.txt`). Aucune simulation : données
PROCESS v3.4.2 lues dans `../../campagnes/028_iter_rr10_robustesse/resultats.jsonl` (16 points ;
`rr10` = `027/ped_rr10`, point de A-03). Point publié : tableau 1 d'arXiv
[2408.14404](https://arxiv.org/pdf/2408.14404) (ITER Technical Basis, IAEA 2002, scénario 2), relu le
2026-12-23. Formules des profils à piédestal : PROCESS v3.4.2, `process/models/physics/profiles.py` et
`plasma_profiles.py` (densité ligne = ∫₀¹ n dρ), lus sur raw.githubusercontent.com.

## Question
Pourquoi τE PROCESS (IPB98(y,2), H = 1) vaut-il 3,437 s contre 3,7 s publiés, et la convention de
densité du point publié est-elle celle de PROCESS (densité ligne dans IPB98) ? Même démarche que
A-05g2 pour SPARC (`../a05g2_sparc_tau_e/`).

## Résultats (valeurs de `decomposition.txt`)
1. **Modèle à la main = PROCESS** (profils à piédestal reconstruits) : W thermique 328,16 MJ contre
   `W_J` 328,17 MJ (rapport 1,0000) ; Pfus 415,31 contre 415,69 MW (−0,09 %) ; τ98 à −0,109 % sur
   les 16 points avec la densité **ligne** (−0,51 à −0,86 % avec la densité volumique). Même résidu
   constant que pour ARC et SPARC (−0,11 %) : PROCESS utilise bien n ligne, M 2,5 et
   κ_a = V/(2π²Ra²).
2. **Convention de densité** : le tableau 1 donne ⟨ne⟩ 10,1e19 m⁻³ en moyenne **volumique**
   (« Volume-averaged electron density ») ; il ne donne ni H98 ni W. Avec le profil de 027,
   n ligne/⟨n⟩ = **1,0149** : le choix ligne/volumique ne change τ98 que de 0,6 %
   (H98 implicite 1,0185 en n ligne, 1,0247 en n volumique, à P_loss = W/τE). Contrairement à
   SPARC (αn 0,53 dans la base, n ligne/vol 1,061 en A-02d), la question est sans enjeu pour ITER.
   La convention de densité d'IPB98(y,2) elle-même (n ligne, ITER Physics Basis 1999) est
   **[à vérifier]** (de mémoire, non relue).
3. **Décomposition** τE PROCESS / τE publié = 0,9290 :

   | Facteur | Valeur |
   |---|---|
   | Ip (14,982/15)^0,93 | × 0,9989 |
   | κ_a (V 843,1 contre 831 m³)^0,78 | × 1,0114 |
   | **P_loss (95,48/86,69 MW)^−0,69** | **× 0,9356** |
   | 1/H98 implicite (1,0185) | × 0,9818 |
   | produit (résidu 1,0011 = écart main/PROCESS) | 0,9280 |

   L'écart de −7 % est surtout un écart de **puissance de perte** (+8,8 MW) : PROCESS chauffe plus
   (Palpha 83,60 contre 80,05 MW, Pinj 40,90 contre 40, Pohm 0,97) et retire moins
   (26,11 MW de rayonnement de cœur + ≈ 3,9 MW d'alphas perdus, déduits par différence, contre
   33,35 MW implicites dans le tableau). P_loss qui redonnerait 3,7 s à H 1 : 85,81 MW.
4. **⟨Te⟩** : le tableau donne 8,8 keV en moyenne **volumique** ; PROCESS 8,702 keV volumique
   (−1,11 %), 8,874 keV pondérée en densité (+0,84 %). Pas de problème de convention (au contraire de
   SPARC, où la moyenne pondérée était en jeu). À ⟨Te⟩ 8,8 keV volumique, profils de 027 :
   Pfus 426,39 MW (V PROCESS) ou 420,26 MW (V 831 m³), +5 à +7 %.
5. **W « 321 MJ » n'est pas dans le tableau 1** : il est retrouvé par 1,5(⟨ne⟩⟨Te⟩ + ⟨ni⟩⟨Ti⟩)V
   = 320,8 MJ, sans pondération des profils. Avec la pondération des profils de 027 (×1,0197) :
   327,1 MJ, P_loss 88,40 MW, H98 implicite 1,0323. Le rayonnement retiré implicite passe de
   33,35 MW (71,0 % de Prad) à 31,64 MW (67,3 %) : la justification de rr 1,0 (027, § 2 : ≈ 73 %)
   tient (PROCESS retire 26,11 + 3,9 ≈ 30,0 MW). Les mentions « W 321 MJ publié » des fiches et
   analyses sont corrigées en conséquence (note ajoutée, rien effacé).

## Conclusion (provisoire)
Pour ITER, PROCESS et le point publié partagent les mêmes conventions à < 1 % près (⟨Te⟩ et ⟨ne⟩
volumiques, n ligne/vol 1,015). Le τE −7 % n'est ni un écart de convention ni un écart de loi :
c'est la conséquence de P_loss +10 % (Pfus +3,9 % et un peu moins de rayonnement retiré), avec un
point publié à H98 implicite ≈ 1,02-1,03 (non tabulé). Contraste avec SPARC (A-05g2, A-02d) : là,
l'écart venait des conventions du POPCON. Rien de surprenant : pas de PR.
